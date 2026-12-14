#!/usr/bin/env python3
"""
Download the wiki's templates and forms (exact source), plus one sample page of
each content type, into wiki-templates.zip, so the new site's page layouts can
be matched to the wiki's element by element.

Usage:  python tools/fetch_templates.py
Needs only Python (no extra packages). Read-only; takes a minute or two.
"""
import json
import time
import urllib.parse
import urllib.request
import zipfile

API = "https://wiki.tuxemon.org/api.php"
UA = "TuxepediaExporter/0.1 (template download for migration)"
CATEGORIES = ["Monster", "Technique", "Item", "Condition", "Contributor", "Trainer",
              "Character", "Type", "Body Shape", "Environment", "Effect"]


def get(params):
    params = {**params, "format": "json", "formatversion": "2"}
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers={"User-Agent": UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = json.load(r)
            time.sleep(0.3)
            return data
        except OSError as e:
            print(f"  retry after error: {e}")
            time.sleep(2 * (attempt + 1))
    raise SystemExit("The wiki isn't responding; try again later.")


def titles_in_namespace(ns):
    out, cont = [], {}
    while True:
        d = get({"action": "query", "list": "allpages", "apnamespace": ns, "aplimit": "max", **cont})
        out += [p["title"] for p in d["query"]["allpages"]]
        if "continue" not in d:
            return out
        cont = d["continue"]


def wikitext(titles):
    out = {}
    for i in range(0, len(titles), 50):
        batch = titles[i:i + 50]
        cont = {}
        while True:
            d = get({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                     "titles": "|".join(batch), **cont})
            for p in d["query"]["pages"]:
                revs = p.get("revisions") or []
                if revs:
                    out[p["title"]] = revs[0]["slots"]["main"]["content"]
            if "continue" not in d:
                break
            cont = d["continue"]
    return out


def main():
    ns = get({"action": "query", "meta": "siteinfo", "siprop": "namespaces"})["query"]["namespaces"]
    wanted = {n["id"]: n["name"] for n in ns.values() if n.get("canonical", n["name"]) in ("Template", "Form")
              or n["name"] in ("Template", "Form")}
    print("namespaces:", ", ".join(f"{v} ({k})" for k, v in wanted.items()))

    pages = []
    for nid in wanted:
        t = titles_in_namespace(nid)
        print(f"  {wanted[nid]}: {len(t)} pages")
        pages += t

    samples = []
    for cat in CATEGORIES:
        d = get({"action": "query", "list": "categorymembers", "cmtitle": f"Category:{cat}",
                 "cmnamespace": 0, "cmlimit": 2})
        found = [m["title"] for m in d["query"]["categorymembers"]]
        print(f"  sample {cat}: {', '.join(found) or 'none'}")
        samples += found
    samples += ["Aardart", "Main Page", "Creature Progress Tracker", "Completed Tuxemon"]

    texts = wikitext(sorted(set(pages + samples)))
    safe = lambda t: t.replace("/", "∕").replace(":", "꞉") + ".wiki"
    with zipfile.ZipFile("wiki-templates.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for title, text in sorted(texts.items()):
            folder = title.split(":", 1)[0] if ":" in title and title.split(":", 1)[0] in wanted.values() else "Samples"
            z.writestr(f"{folder}/{safe(title)}", text)
    print(f"done: {len(texts)} pages written to wiki-templates.zip")


if __name__ == "__main__":
    main()
