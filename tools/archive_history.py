#!/usr/bin/env python3
"""
Archive the complete history of Tuxepedia (wiki.tuxemon.org), for safekeeping
and for CC BY-SA attribution.

export_wiki.py --archive keeps only the *current* wikitext of each page. This
keeps everything the public API will hand out:

  revisions.jsonl     every visible revision of every page in every namespace,
                      with author, timestamp, edit summary and full text
                      (one JSON object per line, oldest first)
  pages.json          every page: id, namespace, title, redirect target, latest revision
  tuxepedia-history.xml.xz
                      the same revisions as a MediaWiki XML dump (export-0.11),
                      importable into a fresh wiki with importDump.php
  files.json          every version of every uploaded file: uploader,
                      timestamp, upload comment, size, sha1, original URL,
                      and where the bytes were saved
  files/<File name>/<timestamp>_<sha1>.<ext>
                      the bytes of every file version, old ones included
  logs.jsonl          every public log entry (uploads, moves, deletions,
                      protections, user creation, imports, merges, ...)
  users.json          every registered account with edit count and groups
  siteinfo.json       wiki configuration, namespaces, statistics

What the public API cannot give, and so is not here: deleted revisions and
deleted files (need the 'deletedhistory' right), and anything revision-deleted
(marked hidden in the output).

The pack stage xz-compresses the JSON outputs to *.xz; those, the XML dump,
siteinfo.json and README.md are what is committed. The raw JSON and files/
(about 330 MB) are .gitignored: keep files/ somewhere safe outside git.

The run is resumable: revisions are fetched in API batches and the
continuation token is saved after each, and files already downloaded with the
right sha1 are skipped. Re-run the same command to carry on after a failure;
pass --refresh to fetch revisions made since the last run as well.

Usage
  python tools/archive_history.py                      # everything -> archive/history
  python tools/archive_history.py --out /some/dir
  python tools/archive_history.py --no-files           # text, logs and metadata only
  python tools/archive_history.py --reuse old/files    # copy files already held
                                                       # (default: public/files)
  python tools/archive_history.py --only revisions     # one stage: revisions, pages,
                                                       # files, logs, users, siteinfo, xml, pack
Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import lzma
import os
import re
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://wiki.tuxemon.org/api.php"
USER_AGENT = "TuxepediaArchiver/0.1 (history backup for attribution)"
ROOT = Path(__file__).resolve().parent.parent
STAGES = ["siteinfo", "pages", "revisions", "logs", "users", "files", "xml", "pack"]
PACKED = ["pages.json", "revisions.jsonl", "logs.jsonl", "users.json", "files.json"]


class Api:
    def __init__(self, api: str, delay: float):
        self.api = api
        self.delay = delay

    def get(self, params: dict) -> dict:
        params = {**params, "format": "json", "formatversion": "2"}
        url = self.api + "?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        for attempt in range(6):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    data = json.load(r)
                time.sleep(self.delay)
                if "error" in data:
                    raise RuntimeError(f"{data['error']} for {url}")
                return data
            except (OSError, json.JSONDecodeError) as e:
                if attempt == 5:
                    raise
                wait = 3 * 2 ** attempt
                print(f"  retry in {wait}s after error: {e}", file=sys.stderr)
                time.sleep(wait)
        raise AssertionError

    def query_all(self, params: dict, key: str, cont: dict | None = None):
        """Yield (items, continue-token) batch by batch."""
        cont = dict(cont or {})
        while True:
            data = self.get({"action": "query", **params, **cont})
            yield data.get("query", {}).get(key, []), data.get("continue")
            if "continue" not in data:
                return
            cont = data["continue"]

    def download(self, url: str, dest: Path) -> str:
        """Download to dest, return its sha1 hex."""
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        tmp = dest.with_name(dest.name + ".part")
        for attempt in range(6):
            try:
                h = hashlib.sha1()
                with urllib.request.urlopen(req, timeout=300) as r, open(tmp, "wb") as f:
                    while chunk := r.read(1 << 16):
                        h.update(chunk)
                        f.write(chunk)
                tmp.replace(dest)
                time.sleep(self.delay)
                return h.hexdigest()
            except urllib.error.HTTPError as e:
                if e.code in (403, 404, 410):
                    raise
                err = e
            except OSError as e:
                err = e
            if attempt == 5:
                raise err
            wait = 3 * 2 ** attempt
            print(f"  retry in {wait}s after error: {err}", file=sys.stderr)
            time.sleep(wait)
        raise AssertionError


def write_json(path: Path, data) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tmp.replace(path)


# ---------------------------------------------------------------------------
# Stages
# ---------------------------------------------------------------------------


def stage_siteinfo(api: Api, out: Path) -> None:
    data = api.get({
        "action": "query", "meta": "siteinfo",
        "siprop": "general|namespaces|namespacealiases|statistics|rightsinfo|"
                  "extensions|usergroups|fileextensions|interwikimap",
    })
    write_json(out / "siteinfo.json", data["query"])
    print(f"siteinfo: {data['query']['statistics']}")


def namespaces(out: Path) -> list[int]:
    info = json.loads((out / "siteinfo.json").read_text(encoding="utf-8"))
    return sorted(int(k) for k in info["namespaces"] if int(k) >= 0)


def stage_pages(api: Api, out: Path) -> None:
    pages = []
    for ns in namespaces(out):
        for batch, _ in api.query_all({
            "generator": "allpages", "gapnamespace": ns, "gaplimit": "max",
            "prop": "info",
        }, "pages"):
            pages.extend(batch)
    # Redirect targets (prop=info only says that a page is one).
    redirs = [p["pageid"] for p in pages if p.get("redirect")]
    targets: dict[int, str] = {}
    for i in range(0, len(redirs), 50):
        ids = "|".join(str(x) for x in redirs[i:i + 50])
        for batch, _ in api.query_all({"pageids": ids, "redirects": ""}, "redirects"):
            for r in batch:
                targets[r["from"]] = r["to"] + (f"#{r['tofragment']}" if r.get("tofragment") else "")
    by_title = {p["title"]: p for p in pages}
    for p in pages:
        if p.get("redirect"):
            p["redirect_target"] = targets.get(p["title"])
    pages = sorted(by_title.values(), key=lambda p: p["pageid"])
    write_json(out / "pages.json", pages)
    print(f"pages: {len(pages)} ({len(redirs)} redirects)")


def stage_revisions(api: Api, out: Path, refresh: bool) -> None:
    path = out / "revisions.jsonl"
    state_path = out / "revisions.state.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    if state.get("done") and not refresh:
        print(f"revisions: already complete ({state.get('count')} revisions); --refresh to update")
        return
    seen: set[int] = set()
    if path.exists():
        with open(path, encoding="utf-8") as f:
            good = 0
            for line in f:
                try:
                    seen.add(json.loads(line)["revid"])
                    good += len(line.encode("utf-8"))
                except (json.JSONDecodeError, KeyError):
                    break
        with open(path, "r+b") as f:  # drop a half-written last line
            f.truncate(good)
    params = {
        "list": "allrevisions", "arvdir": "newer", "arvlimit": "max", "arvslots": "*",
        "arvprop": "ids|flags|timestamp|user|userid|size|slotsize|sha1|slotsha1|"
                   "contentmodel|comment|content|tags",
    }
    cont = None
    if state.get("continue") and not state.get("done"):
        cont = state["continue"]
    elif state.get("done") and state.get("last_timestamp"):
        params["arvstart"] = state["last_timestamp"]  # --refresh: from where we left off
    count = len(seen)
    last_ts = state.get("last_timestamp")
    with open(path, "a", encoding="utf-8") as f:
        for batch, nxt in api.query_all(params, "allrevisions", cont):
            for page in batch:
                for rev in page["revisions"]:
                    if rev["revid"] in seen:
                        continue
                    seen.add(rev["revid"])
                    rev = {"pageid": page["pageid"], "ns": page["ns"], "title": page["title"], **rev}
                    f.write(json.dumps(rev, ensure_ascii=False) + "\n")
                    count += 1
                    last_ts = max(last_ts or "", rev["timestamp"])
            f.flush()
            os.fsync(f.fileno())
            write_json(state_path, {"continue": nxt, "done": nxt is None,
                                    "count": count, "last_timestamp": last_ts})
            print(f"\rrevisions: {count} (up to {last_ts})", end="", flush=True)
    print()


def stage_logs(api: Api, out: Path) -> None:
    n = 0
    with open(out / "logs.jsonl.tmp", "w", encoding="utf-8") as f:
        for batch, _ in api.query_all({
            "list": "logevents", "ledir": "newer", "lelimit": "max",
            "leprop": "ids|title|type|user|userid|timestamp|comment|details|tags",
        }, "logevents"):
            for e in batch:
                f.write(json.dumps(e, ensure_ascii=False) + "\n")
                n += 1
    (out / "logs.jsonl.tmp").replace(out / "logs.jsonl")
    print(f"logs: {n} entries")


def stage_users(api: Api, out: Path) -> None:
    users = []
    for batch, _ in api.query_all({
        "list": "allusers", "aulimit": "max",
        "auprop": "editcount|groups|registration|blockinfo",
    }, "allusers"):
        users.extend(batch)
    write_json(out / "users.json", users)
    print(f"users: {len(users)}")


SAFE = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


def stage_files(api: Api, out: Path, download: bool, reuse: list[Path]) -> None:
    local: dict[str, Path] = {}  # sha1 -> a copy we already have (e.g. public/files)
    for d in reuse:
        for f in (d.rglob("*") if d.is_dir() else []):
            if f.is_file():
                local.setdefault(file_sha1(f), f)
    files = []
    for batch, _ in api.query_all({
        "generator": "allimages", "gailimit": "50",
        "prop": "imageinfo", "iilimit": "max",
        "iiprop": "timestamp|user|userid|comment|url|size|sha1|mime|mediatype|"
                  "metadata|archivename",
    }, "pages"):
        files.extend(batch)
    # imageinfo with iilimit=max on a generator can be cut short by continuation;
    # fetch the full history for any file whose list looks truncated.
    merged: dict[str, dict] = {}
    for p in files:
        m = merged.setdefault(p["title"], {**p, "imageinfo": []})
        m["imageinfo"].extend(p.get("imageinfo", []))
    for title, p in merged.items():
        infos, seen = [], set()
        for ii in p["imageinfo"]:
            key = (ii.get("timestamp"), ii.get("sha1"))
            if key not in seen:
                seen.add(key)
                infos.append(ii)
        p["imageinfo"] = sorted(infos, key=lambda ii: ii.get("timestamp", ""))
    print(f"files: {len(merged)} files, {sum(len(p['imageinfo']) for p in merged.values())} versions")

    filedir = out / "files"
    failed = []
    done = 0
    total = sum(len(p["imageinfo"]) for p in merged.values())
    for title, p in sorted(merged.items()):
        name = title.split(":", 1)[1]
        folder = filedir / SAFE.sub("_", name)
        ext = Path(name).suffix
        for ii in p["imageinfo"]:
            done += 1
            if "url" not in ii or "sha1" not in ii:  # revision-deleted file version
                ii["saved_as"] = None
                continue
            ts = ii["timestamp"].replace(":", "").replace("-", "")
            dest = folder / f"{ts}_{ii['sha1'][:12]}{ext}"
            ii["saved_as"] = dest.relative_to(out).as_posix()
            if not download:
                continue
            if dest.exists() and file_sha1(dest) == ii["sha1"]:
                continue
            folder.mkdir(parents=True, exist_ok=True)
            if ii["sha1"] in local:
                shutil.copyfile(local[ii["sha1"]], dest)
                continue
            try:
                got = api.download(ii["url"], dest)
            except OSError as e:
                print(f"\n  failed: {title} @ {ii['timestamp']}: {e}", file=sys.stderr)
                failed.append({"title": title, "timestamp": ii["timestamp"], "error": str(e)})
                ii["saved_as"] = None
                continue
            if got != ii["sha1"]:
                print(f"\n  sha1 mismatch: {title} @ {ii['timestamp']}", file=sys.stderr)
                ii["sha1_mismatch"] = got
            print(f"\rfiles: {done}/{total}", end="", flush=True)
    print()
    write_json(out / "files.json", [merged[t] for t in sorted(merged)])
    if failed:
        write_json(out / "files.failed.json", failed)
        print(f"files: {len(failed)} downloads failed, listed in files.failed.json")


def file_sha1(path: Path) -> str:
    h = hashlib.sha1()
    with open(path, "rb") as f:
        while chunk := f.read(1 << 16):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# MediaWiki XML dump (export-0.11), built from revisions.jsonl
# ---------------------------------------------------------------------------


def base36_sha1(hexdigest: str) -> str:
    n, digits, s = int(hexdigest, 16), "0123456789abcdefghijklmnopqrstuvwxyz", ""
    while n:
        n, r = divmod(n, 36)
        s = digits[r] + s
    return s.rjust(31, "0")


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def stage_xml(out: Path) -> None:
    info = json.loads((out / "siteinfo.json").read_text(encoding="utf-8"))
    pages = {p["pageid"]: p for p in json.loads((out / "pages.json").read_text(encoding="utf-8"))}
    revs: dict[int, list[dict]] = {}
    with open(out / "revisions.jsonl", encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            revs.setdefault(r["pageid"], []).append(r)
    g = info["general"]
    dest = out / "tuxepedia-history.xml.xz"
    tmp = dest.with_name(dest.name + ".tmp")
    nrev = 0
    with lzma.open(tmp, "wt", encoding="utf-8", preset=6) as x:
        x.write('<mediawiki xmlns="http://www.mediawiki.org/xml/export-0.11/" '
                'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
                'xsi:schemaLocation="http://www.mediawiki.org/xml/export-0.11/ '
                'http://www.mediawiki.org/xml/export-0.11.xsd" version="0.11" '
                f'xml:lang="{esc(g.get("lang", "en"))}">\n')
        x.write("  <siteinfo>\n")
        x.write(f"    <sitename>{esc(g['sitename'])}</sitename>\n")
        x.write(f"    <dbname>{esc(g.get('wikiid', ''))}</dbname>\n")
        x.write(f"    <base>{esc(g['base'])}</base>\n")
        x.write(f"    <generator>{esc(g['generator'])}</generator>\n")
        x.write(f"    <case>{esc(g['case'])}</case>\n    <namespaces>\n")
        for k, ns in sorted(info["namespaces"].items(), key=lambda kv: int(kv[0])):
            name = ns["name"]
            x.write(f'      <namespace key="{k}" case="{ns["case"]}"'
                    + (f">{esc(name)}</namespace>\n" if name else " />\n"))
        x.write("    </namespaces>\n  </siteinfo>\n")
        for pageid in sorted(revs):
            rlist = sorted(revs[pageid], key=lambda r: r["revid"])
            p = pages.get(pageid, {})
            first = rlist[-1]
            x.write("  <page>\n")
            x.write(f"    <title>{esc(p.get('title', first['title']))}</title>\n")
            x.write(f"    <ns>{p.get('ns', first['ns'])}</ns>\n")
            x.write(f"    <id>{pageid}</id>\n")
            if p.get("redirect_target"):
                x.write(f'    <redirect title="{esc(p["redirect_target"])}" />\n')
            for r in rlist:
                write_revision(x, r)
                nrev += 1
            x.write("  </page>\n")
        x.write("</mediawiki>\n")
    tmp.replace(dest)
    print(f"xml: {len(revs)} pages, {nrev} revisions -> {dest.name}")


def write_revision(x, r: dict) -> None:
    x.write("    <revision>\n")
    x.write(f"      <id>{r['revid']}</id>\n")
    if r.get("parentid"):
        x.write(f"      <parentid>{r['parentid']}</parentid>\n")
    x.write(f"      <timestamp>{r['timestamp']}</timestamp>\n")
    if r.get("userhidden"):
        x.write('      <contributor deleted="deleted" />\n')
    elif r.get("anon") or not r.get("userid"):
        x.write(f"      <contributor>\n        <ip>{esc(r.get('user', ''))}</ip>\n      </contributor>\n")
    else:
        x.write(f"      <contributor>\n        <username>{esc(r['user'])}</username>\n"
                f"        <id>{r['userid']}</id>\n      </contributor>\n")
    if r.get("minor"):
        x.write("      <minor />\n")
    if r.get("commenthidden"):
        x.write('      <comment deleted="deleted" />\n')
    elif r.get("comment"):
        x.write(f"      <comment>{esc(r['comment'])}</comment>\n")
    main = (r.get("slots") or {}).get("main", {})
    x.write(f"      <model>{esc(main.get('contentmodel', 'wikitext'))}</model>\n")
    x.write(f"      <format>{esc(main.get('contentformat', 'text/x-wiki'))}</format>\n")
    sha = main.get("sha1") or r.get("sha1")
    if main.get("texthidden") or "content" not in main:
        x.write('      <text deleted="deleted" />\n')
    else:
        text = main["content"]
        x.write(f'      <text bytes="{len(text.encode("utf-8"))}"'
                + (f' sha1="{base36_sha1(sha)}"' if sha else "")
                + f' xml:space="preserve">{esc(text)}</text>\n')
    if sha:
        x.write(f"      <sha1>{base36_sha1(sha)}</sha1>\n")
    x.write("    </revision>\n")


def stage_pack(out: Path) -> None:
    """xz-compress the JSON outputs: these .xz files (with the XML dump,
    siteinfo.json and README.md) are what goes into git. The raw files and
    files/ are .gitignored."""
    for name in PACKED:
        src = out / name
        if not src.exists():
            continue
        dest = out / (name + ".xz")
        tmp = dest.with_name(dest.name + ".tmp")
        with open(src, "rb") as f, lzma.open(tmp, "wb", preset=9) as x:
            shutil.copyfileobj(f, x)
        tmp.replace(dest)
        print(f"pack: {dest.name} ({dest.stat().st_size // 1024} KiB)")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=ROOT / "archive" / "history")
    ap.add_argument("--api", default=API)
    ap.add_argument("--delay", type=float, default=0.3, help="seconds between requests")
    ap.add_argument("--only", choices=STAGES, action="append")
    ap.add_argument("--no-files", action="store_true", help="skip downloading file versions")
    ap.add_argument("--reuse", type=Path, action="append",
                    help="folder of files already downloaded (matched by sha1) to copy "
                         "instead of downloading; default public/files")
    ap.add_argument("--refresh", action="store_true", help="also fetch revisions newer than the last run")
    args = ap.parse_args()

    out: Path = args.out
    out.mkdir(parents=True, exist_ok=True)
    api = Api(args.api, args.delay)
    stages = args.only or STAGES
    if "siteinfo" in stages or not (out / "siteinfo.json").exists():
        stage_siteinfo(api, out)
    if "pages" in stages:
        stage_pages(api, out)
    if "revisions" in stages:
        stage_revisions(api, out, args.refresh)
    if "logs" in stages:
        stage_logs(api, out)
    if "users" in stages:
        stage_users(api, out)
    if "files" in stages:
        stage_files(api, out, download=not args.no_files,
                    reuse=args.reuse if args.reuse is not None else [ROOT / "public" / "files"])
    if "xml" in stages:
        stage_xml(out)
    if "pack" in stages:
        stage_pack(out)


if __name__ == "__main__":
    main()
