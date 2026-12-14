#!/usr/bin/env python3
"""Why do some links on the built site lead nowhere? For every link to a page that
doesn't exist here (shown as red text, data-wiki-title="…") and every remaining
link to wiki.tuxemon.org, ask the old wiki whether the page exists there:

  exists          on the wiki but not here: the export missed it (rerun the export)
  redirect        a redirect on the wiki that wasn't carried over
  moved           renamed on the wiki without leaving a redirect (the log says to what)
  deleted         deleted on the wiki
  never created   a red link on the wiki too: write the page, or unlink it

Run after `npm run build` (needs read access to the wiki, no login):

    python3 tools/check_links.py            # reads dist/
    python3 tools/check_links.py --no-log   # skip the move/delete log lookups (faster)

Writes tools/export-report-links.json, with the site pages each link is on.
"""
import argparse
from html import unescape
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://wiki.tuxemon.org/api.php"
USER_AGENT = "TuxepediaExporter/0.1 (migration to GitHub Pages)"
OLD = re.compile(r'href="https?://(?:www\.)?wiki\.tuxemon\.org/([^"]*)"')
RED = re.compile(r'data-wiki-title="([^"]*)"')


def old_wiki_title(path: str) -> str | None:
    """Same rules as src/lib/resolve.ts oldWikiTitle()."""
    path = path.replace("&amp;", "&")
    m = re.match(r"^images/(?!archive/|thumb/)[0-9a-f]/[0-9a-f]{2}/([^/?#]+)$", path) \
        or re.match(r"^images/thumb/[0-9a-f]/[0-9a-f]{2}/([^/?#]+)/", path)
    if m:
        return "File:" + urllib.parse.unquote(m.group(1))
    t = re.sub(r"^(?:index\.php/|wiki/)", "", path)
    if t.startswith("index.php?"):
        title = urllib.parse.parse_qs(t[len("index.php?"):]).get("title", [None])[0]
        return title
    if not t or t.startswith(("index.php", "images/")) or "?" in t:
        return None
    return urllib.parse.unquote(t).split("#", 1)[0]


def get(params: dict) -> dict:
    url = API + "?" + urllib.parse.urlencode({**params, "format": "json", "formatversion": "2"})
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = json.load(r)
            time.sleep(0.3)
            return data
        except OSError as e:
            if attempt == 3:
                raise
            print(f"  retry after error: {e}", file=sys.stderr)
            time.sleep(2 * (attempt + 1))
    raise AssertionError


def main() -> int:
    # Windows consoles default to a legacy code page; avoid crashes printing names.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except AttributeError:
            pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dist", type=Path, default=ROOT / "dist")
    ap.add_argument("--no-log", action="store_true", help="don't look up moves and deletions")
    args = ap.parse_args()
    if not args.dist.is_dir():
        ap.error(f"{args.dist} not found: run `npm run build` first")

    linked_from: dict[str, set[str]] = defaultdict(set)
    for html in args.dist.rglob("*.html"):
        page = "/" + str(html.parent.relative_to(args.dist)).replace("\\", "/") + "/"
        text = html.read_text(encoding="utf-8")
        found = [old_wiki_title(path) for path in OLD.findall(text)]
        found += [unescape(t) for t in RED.findall(text)]
        for title in found:
            if title and not title.lower().startswith("special:"):
                linked_from[title.replace("_", " ").strip()].add(page)
    titles = sorted(linked_from)
    print(f"{len(titles)} missing or old-wiki pages/files linked from the site; asking the wiki about them")

    status: dict[str, dict] = {}
    for i in range(0, len(titles), 50):
        batch = titles[i:i + 50]
        q = get({"action": "query", "prop": "info", "titles": "|".join(batch)}).get("query", {})
        norm = {n["to"]: n["from"] for n in q.get("normalized", [])}
        for p in q.get("pages", []):
            asked = norm.get(p["title"], p["title"])
            if p.get("invalid"):
                status[asked] = {"status": "invalid title"}
            elif p.get("missing") or p.get("pageid") is None:
                status[asked] = {"status": "never created", "wiki_title": p["title"]}
            elif p.get("redirect"):
                status[asked] = {"status": "redirect", "wiki_title": p["title"]}
            else:
                status[asked] = {"status": "exists", "wiki_title": p["title"], "namespace": p.get("ns")}

    if not args.no_log:
        missing = [t for t, s in status.items() if s["status"] == "never created"]
        print(f"checking the move/delete log for {len(missing)} missing pages")
        for t in missing:
            events = get({"action": "query", "list": "logevents", "letitle": status[t]["wiki_title"],
                          "leprop": "type|details|timestamp|comment", "lelimit": "10"}).get("query", {}).get("logevents", [])
            for e in events:   # newest first
                if e.get("type") == "move":
                    status[t] = {**status[t], "status": "moved", "moved_to": e.get("params", {}).get("target_title"),
                                 "when": e.get("timestamp")}
                    break
                if e.get("type") == "delete" and e.get("action") == "delete":
                    status[t] = {**status[t], "status": "deleted", "when": e.get("timestamp"),
                                 "reason": e.get("comment", "")}
                    break

    report = {t: {**status.get(t, {"status": "unknown"}), "linked_from": sorted(linked_from[t])} for t in titles}
    groups: dict[str, list[str]] = defaultdict(list)
    for t, r in report.items():
        groups[r["status"]].append(t)
    for name in ("exists", "redirect", "moved", "deleted", "never created", "invalid title", "unknown"):
        if groups.get(name):
            print(f"\n{name} ({len(groups[name])}):")
            for t in groups[name]:
                r = report[t]
                extra = f" -> {r['moved_to']}" if r.get("moved_to") else ""
                print(f"  {t}{extra}   [{', '.join(r['linked_from'][:2])}{', …' if len(r['linked_from']) > 2 else ''}]")
    path = ROOT / "tools/export-report-links.json"
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n")
    print(f"\nsee {path.relative_to(ROOT)}")
    if groups.get("exists") or groups.get("redirect"):
        print("everything under 'exists'/'redirect' was missed by the export: rerun "
              "`python3 tools/export_wiki.py --types pages --skip-existing` (and `--types files` for File: ones)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
