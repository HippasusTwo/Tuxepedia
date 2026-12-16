#!/usr/bin/env python3
"""
One-off: update content exported by the earlier version of export_wiki.py, so it
doesn't need re-scraping from the wiki.

  - names switch to the game's style: hyphens -> underscores
    (dune-pincher.md -> dune_pincher.md, and every reference to it)
  - file metadata: "monsters:" becomes "illustrates:"
  - images embedded in page text ([[File:...]]) point at /files/
  - pages renamed to the current naming rules (Nudiflot ♀ -> nudiflot_female,
    accents dropped) in every content folder

Safe to run more than once. Usage:  python tools/migrate_export.py
"""
import re
from pathlib import Path

import sys

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from export_wiki import fix_images, slugify  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MON = ROOT / "src/content/monsters"
FILES = ROOT / "src/content/files"


def new(slug: str) -> str:
    return slug.replace("-", "_")


def dump(data: dict) -> str:
    return yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=1000)


renamed = changed = 0
for path in sorted(MON.glob("*.md")):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        print(f"skipped (no frontmatter): {path.name}")
        continue
    fm = yaml.safe_load(m.group(1)) or {}
    body = m.group(2)
    if fm.get("evolves_from"):
        fm["evolves_from"] = new(fm["evolves_from"])
    for e in fm.get("evolutions") or []:
        e["to"] = new(e["to"])
    body = re.sub(r"\]\(\.\./([\w-]+)/\)", lambda x: f"](../{new(x.group(1))}/)", body)
    body = fix_images(body)
    for k, v in fm.items():
        if isinstance(v, str) and ("<img" in v or "![" in v):
            fm[k] = fix_images(v)
    out = "---\n" + dump(fm) + "---\n" + body
    target = path.with_name(new(path.stem) + ".md")
    if out != text:
        changed += 1
    target.write_text(out, encoding="utf-8", newline="\n")
    if target != path:
        path.unlink()
        renamed += 1

frenamed = 0
for path in sorted(FILES.glob("*.yaml")):
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if "monsters" in data:
        data["illustrates"] = sorted({new(s) for s in data.pop("monsters")} | set(data.get("illustrates", [])))
        # keep illustrates right after file
        order = ["file", "illustrates"]
        data = {k: data[k] for k in order if k in data} | {k: v for k, v in data.items() if k not in order}
    target = path.with_name(new(path.stem) + ".yaml")
    target.write_text(dump(data), encoding="utf-8", newline="\n")
    if target != path:
        path.unlink()
        frenamed += 1

# Rename pages whose name differs from what the current rules give their wiki title.
retitled = []
# (Not island_sheets: some were renamed after the game's sheets, e.g. grass_island_sheet.)
for folder in ("monsters", "techniques", "items", "conditions", "contributors", "trainers", "characters",
               "types", "body_shapes", "effects"):
    d = ROOT / "src/content" / folder
    for path in sorted(d.glob("*.md")) if d.exists() else []:
        m = re.search(r"^wiki_title:\s*(.+?)\s*$", path.read_text(encoding="utf-8"), re.M)
        if not m:
            continue
        title = yaml.safe_load(m.group(1))
        target = path.with_name(slugify(str(title)) + ".md")
        if target != path:
            if target.exists():
                print(f"  not renamed (target exists): {path.name} -> {target.name}")
                continue
            path.rename(target)
            retitled.append(f"{folder}/{path.name} -> {target.name}")

print(f"monsters: {changed} updated, {renamed} renamed; files: {frenamed} renamed")
for r in retitled:
    print(f"  renamed {r}")
