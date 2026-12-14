#!/usr/bin/env python3
"""
Recalculate which file fills which slot on every page, from the file details
already exported (src/content/files/*.yaml) -- no wiki access needed.

Run this after a change to the slot rules (tools/export_wiki.py: roles_for),
instead of re-exporting. For every page that has files it rewrites:
  sprites       slot -> file (a slot needs the "Main" category; a file tagged
                with several kinds, e.g. Art and Front Sprite, fills a slot for each)
  gallery       files tagged "Alternative"
  needs_fixing  two files competing for one slot the page's wiki template
                looks up (tools/export_wiki.py: SLOT_QUERIES)
and updates each file's "role". Everything else on the page is left alone.

Usage:  python tools/reassign_files.py
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from export_wiki import roles_for, slot_conflicts, sprite_roles  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "src/content"
FOLDERS = ["monsters", "techniques", "items", "conditions", "trainers", "characters",
           "types", "body_shapes", "environments"]


def dump(d: dict) -> str:
    return yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=1000)


def file_roles(meta: dict) -> list[str]:
    """Slots from the structured fields; older exports had raw categories."""
    if "categories" in meta and "status" not in meta and "kind" not in meta:
        return sprite_roles(meta.get("categories") or [])
    kinds = ([meta["kind"]] if meta.get("kind") else []) + list(meta.get("other_kinds") or [])
    return roles_for(kinds, meta.get("size"), meta.get("status"))


def file_categories(meta: dict) -> set[str]:
    """The wiki categories the templates' slot queries look at."""
    if "categories" in meta and "status" not in meta and "kind" not in meta:
        return set(meta.get("categories") or [])
    status = {"main": "Main", "alternative": "Alternative"}.get(meta.get("status") or "")
    return {c for c in [meta.get("kind"), *(meta.get("other_kinds") or []), meta.get("size"), status] if c}


# 1. Every file, grouped by the pages it illustrates (in file-name order, so the
#    "first" file for a slot is stable).
by_page: dict[str, list[tuple[Path, dict]]] = defaultdict(list)
for path in sorted((CONTENT / "files").glob("*.yaml"), key=lambda p: p.name.lower()):
    meta = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    roles = file_roles(meta)
    if meta.get("roles") != roles or "role" in meta:
        meta.pop("role", None)
        items = [(k, v) for k, v in meta.items() if k != "roles"]
        at = next((n + 1 for n, (k, _) in enumerate(items) if k == "illustrates"), 1)
        if roles:
            items.insert(at, ("roles", roles))
        meta = dict(items)
        path.write_text(dump(meta), encoding="utf-8", newline="\n")
    for page in meta.get("illustrates") or []:
        by_page[page].append((path, meta))

# 2. Rebuild sprites / gallery / needs_fixing on each page.
pages = changed = conflicts = 0
for folder in FOLDERS:
    d = CONTENT / folder
    if not d.exists():
        continue
    for md in sorted(d.glob("*.md")):
        text = md.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1)) or {}
        body = m.group(2)
        sprites: dict[str, str] = {}
        gallery: list[str] = []
        files = by_page.get(md.stem, [])
        for _, meta in files:
            f = meta["file"]
            for role in file_roles(meta):
                if role == "gallery":
                    if f not in gallery:
                        gallery.append(f)
                elif role not in sprites:
                    sprites[role] = f
        # Only the slots this page's wiki template asks for can clash.
        needs = slot_conflicts(folder, [(meta["file"], file_categories(meta)) for _, meta in files])
        # Keep any needs_fixing entries that aren't about slot conflicts (added by people).
        kept = [n for n in fm.get("needs_fixing") or [] if not str(n.get("issue", "")).startswith("Two files tagged as ")]
        new = dict(fm)
        new["sprites"] = dict(sorted(sprites.items()))
        new["gallery"] = sorted(gallery)
        new["needs_fixing"] = kept + needs
        for k in ("sprites", "gallery", "needs_fixing"):
            if not new[k]:
                new.pop(k)
        pages += 1
        conflicts += len(needs)
        if new != fm:
            changed += 1
            md.write_text("---\n" + dump(new) + "---\n" + body, encoding="utf-8", newline="\n")

print(f"{pages} pages checked, {changed} updated, {conflicts} slot conflicts left under needs_fixing")
