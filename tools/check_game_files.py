#!/usr/bin/env python3
"""Check the wiki's links to the game's files (game_files in src/content/files).

    python3 tools/check_game_files.py path/to/tuxemon [--accept] [--strict] [--all]

Lists:
  - links to game files that are gone, or to parts that sheets don't have
  - game files, or parts of sheets, that several wiki files claim
  - links whose game file or wiki file has changed since the last check
  - the game's pictures and sounds with no wiki file, and parts of sheets with none
  - based_on naming a file that isn't here

--accept records the files as they are now in tools/game_files.json. --all lists every
line instead of the first 20 of each. It's a report: it exits 0 unless --strict is given.
Needs only Python (and PyYAML, as the other tools do).
"""
import argparse
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
LOCK = ROOT / "tools/game_files.json"
FOLDERS = ("animations", "gfx", "music", "sounds", "sprites", "sprites_obj")
ASSETS = {".png", ".gif", ".jpg", ".ogg", ".mp3", ".wav", ".mid"}
PARTS = {"front", "back", "menu01", "menu02"}
Loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("game", type=Path, help="a clone of the game")
    ap.add_argument("--accept", action="store_true", help="record the files as they are now")
    ap.add_argument("--strict", action="store_true", help="exit 1 if there is anything to fix")
    ap.add_argument("--all", action="store_true", help="list everything")
    args = ap.parse_args()
    mod = args.game / "mods/tuxemon"
    if not mod.is_dir():
        ap.error(f"{mod} not found")

    problems: dict[str, list[str]] = {k: [] for k in (
        "Links to game files that are gone", "Links to parts that sheets don't have",
        "Claimed by several wiki files", "Based on files that aren't here",
        "The game's file changed", "The wiki's file changed", "Links not checked before",
        "Parts of sheets with no wiki file", "Game files with no wiki file")}
    gone, parts, shared, basis, game_new, wiki_new, unseen, part_unlinked, unlinked = problems.values()

    lock = json.loads(LOCK.read_text(encoding="utf-8")) if LOCK.exists() else {}
    now: dict[str, dict[str, str]] = {}
    claims = defaultdict(list)
    hashes: dict[Path, str] = {}

    def hashed(path: Path) -> str:
        if path not in hashes:
            hashes[path] = digest(path)
        return hashes[path]

    for page in sorted((ROOT / "src/content/files").glob("*.yaml")):
        data = yaml.load(page.read_text(encoding="utf-8"), Loader=Loader)
        name = data["file"].removeprefix("/files/")
        for other in data.get("based_on") or []:
            if not (ROOT / "public" / other.lstrip("/")).is_file():
                basis.append(f"{name}: {other}")
        for link in data.get("game_files") or []:
            path, _, part = link.partition("#")
            claims[link].append(name)
            if part and part not in PARTS:
                parts.append(f"{name}: {link}")
            if not (mod / path).is_file():
                gone.append(f"{name}: {link}")
                continue
            wiki_file = ROOT / "public/files" / name
            if not wiki_file.is_file():   # check_files.py reports it
                continue
            entry = {"game": hashed(mod / path), "wiki": hashed(wiki_file)}
            now.setdefault(name, {})[link] = f"{entry['game']} {entry['wiki']}"
            seen = lock.get(name, {}).get(link)
            if not seen:
                unseen.append(f"{link} ({name})")
                continue
            game, wiki = seen.split()
            if game != entry["game"]:
                game_new.append(f"{link} ({name})")
            if wiki != entry["wiki"]:
                wiki_new.append(f"{name} ({link})")

    shared += [f"{link}: {', '.join(names)}" for link, names in sorted(claims.items()) if len(names) > 1]
    linked = {link.partition("#")[0] for link in claims}
    assets = sorted(p.relative_to(mod).as_posix() for folder in FOLDERS for p in (mod / folder).rglob("*")
                    if p.is_file() and p.suffix.lower() in ASSETS)
    unlinked += [a for a in assets if a not in linked]

    for sheet in sorted({link.partition("#")[0] for link in claims if "#" in link}):
        if sheet in claims:   # the whole sheet is linked too
            continue
        kinds = PARTS if sheet.startswith("gfx/sprites/battle/") else {"front", "back"}
        part_unlinked += [f"{sheet}#{part}" for part in sorted(kinds) if f"{sheet}#{part}" not in claims]

    for title, lines in problems.items():
        if not lines:
            continue
        print(f"\n{title} ({len(lines)})")
        shown = lines if args.all else lines[:20]
        print("\n".join(f"  {line}" for line in shown))
        if len(lines) > len(shown):
            print(f"  … and {len(lines) - len(shown)} more (--all lists them)")
    print(f"\n{len(assets)} game files, {len(assets) - len(unlinked)} with a wiki file, {len(claims)} links")
    if args.accept:
        LOCK.write_text(json.dumps(now, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        print(f"Recorded in {LOCK.relative_to(ROOT)}")
    return 1 if args.strict and any(problems.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
