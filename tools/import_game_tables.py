#!/usr/bin/env python3
"""Bring the game's tastes, terrains, weather, flairs, wild encounters and shops into the wiki.

    python3 tools/import_game_tables.py PATH/TO/tuxemon            (a checkout of the game)
    python3 tools/import_game_tables.py PATH/TO/tuxemon --dry-run

Safe to run again whenever the game changes. One file per game entry, under src/content/:

- tastes/      from mods/tuxemon/db/taste      (slug, taste_type, rarity_score, modifiers)
- terrains/    from mods/tuxemon/db/terrain    (slug, modifiers)
- weather/     from mods/tuxemon/db/weather    (slug, temperature, wind, modifiers)
- flairs/      from mods/tuxemon/db/flair      (every field)
- encounters/  from mods/tuxemon/db/encounter  (every field)
- shops/       from mods/tuxemon/db/economy    (every field)

The game's fields are copied as the game has them, so the wiki can write the game's files
back. game_slug is the game's slug and game_file the file it is in (several entries can share
one). Encounters and shops also get `maps`: the maps that use them (random_encounter and
set_economy in mods/tuxemon/maps), each with the map's name from the game's English text.

The wiki's own fields (title, description) are kept once set. A new entry's title is the
game's English name (name, or the slug, looked up in base.po), or else its slug in words.
Entries the game no longer has are reported, not deleted.
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "src/content"
WIKI_FIELDS = ("title", "description")

# Wiki folder -> (game folder, uses maps)
TABLES = {
    "tastes": ("taste", False),
    "terrains": ("terrain", False),
    "weather": ("weather", False),
    "flairs": ("flair", False),
    "encounters": ("encounter", True),
    "shops": ("economy", True),
}


def load(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def dump(data: dict) -> str:
    return yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=1000)


def file_id(slug: str) -> str:
    return re.sub(r"[^a-z0-9_]+", "_", str(slug).lower()).strip("_")


def words(slug: str) -> str:
    return " ".join(w.capitalize() for w in re.split(r"[_\-\s]+", str(slug)) if w)


def po_strings(game: Path) -> dict[str, str]:
    po = game / "mods/tuxemon/l18n/en_US/LC_MESSAGES/base.po"
    text = po.read_text(encoding="utf-8") if po.exists() else ""
    return {m.group(1): m.group(2) for m in re.finditer(r'^msgid "([^"]*)"\nmsgstr "([^"]*)"', text, re.M)}


def map_uses(game: Path, po: dict[str, str]) -> dict[str, dict[str, list[dict]]]:
    """For encounters and shops: slug -> the maps that use it, as [{map, name}]."""
    uses = {"encounters": {}, "shops": {}}
    maps = game / "mods/tuxemon/maps"
    for tmx in sorted(maps.glob("*.tmx")):
        text = tmx.read_text(encoding="utf-8", errors="replace")
        m = re.search(r'name="slug" value="([^"]*)"', text)
        entry = {"map": tmx.stem, "name": po.get(m.group(1), words(m.group(1))) if m else words(tmx.stem)}
        # A map's events are in the .tmx, and for some maps also in a .yaml of the same name.
        events = maps / f"{tmx.stem}.yaml"
        if events.exists():
            text += "\n" + events.read_text(encoding="utf-8", errors="replace")
        found = {
            "encounters": set(re.findall(r'random_encounter ([^,"\s]+)', text)),
            "shops": {s.split(",")[1].strip() for s in re.findall(r'set_economy ([^"\n]+)', text) if "," in s},
        }
        for kind, slugs in found.items():
            for s in slugs:
                if entry not in uses[kind].setdefault(s, []):
                    uses[kind][s].append(entry)
    return uses


def slugify(s: str) -> str:
    return re.sub(r"[\s_-]+", "_", re.sub(r"[^\w\s-]", "", str(s).strip().lower())).strip("_")


def item_page_finder(po: dict[str, str]):
    """Game item slug -> the wiki item page that has it: same id, same name, or a family page's variant."""
    pages = {}
    for p in (CONTENT / "items").glob("*.md"):
        text = p.read_text(encoding="utf-8")
        pages[p.stem] = yaml.safe_load(text.split("---")[1]) or {} if text.startswith("---") else {}
    by_title = {slugify(fm.get("title", "")): k for k, fm in pages.items()}
    variant_of = {}
    for k, fm in pages.items():
        for v in fm.get("variants") or []:
            key = v.get("element") or v.get("technique")
            name = v.get("name") or (fm.get("variant_name") or "").replace("{name}", po.get(key or "", key or ""))
            variant_of[slugify(name)] = k
    def find(slug: str) -> str | None:
        name = slugify(po.get(slug, slug))
        return slug if slug in pages else variant_of.get(name) or by_title.get(name)
    return find


def game_entries(game: Path, folder: str):
    """(slug, game file, entry) for every entry in the game's db folder."""
    for f in sorted((game / "mods/tuxemon/db" / folder).glob("*.yaml")):
        data = load(f)
        for entry in data if isinstance(data, list) else [data]:
            if isinstance(entry, dict) and entry.get("slug"):
                yield str(entry["slug"]), f.name, entry


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("game", type=Path, help="a checkout of the game (the folder holding mods/)")
    ap.add_argument("--dry-run", action="store_true", help="report what would change, change nothing")
    args = ap.parse_args()
    game = args.game
    if not (game / "mods/tuxemon/db").is_dir():
        sys.exit(f"{game} is not a checkout of the game (no mods/tuxemon/db)")
    po = po_strings(game)
    uses = map_uses(game, po)
    find_item = item_page_finder(po)
    changed = 0
    for wiki_folder, (game_folder, with_maps) in TABLES.items():
        out = CONTENT / wiki_folder
        seen = set()
        for slug, fname, entry in game_entries(game, game_folder):
            path = out / f"{file_id(slug)}.yaml"
            seen.add(path.name)
            old = (load(path) or {}) if path.exists() else {}
            name = entry.get("name")
            title = po.get(name) if name else None
            # The game names some entries after a map ("spyder_route1": Route 1).
            map_name = po.get(re.sub(r"^(spyder|eclipse|taba)_", "", slug))
            new = {"title": old.get("title") or title or po.get(slug) or map_name or words(slug)}
            if old.get("description"):
                new["description"] = old["description"]
            new["game_slug"] = slug
            new["game_file"] = fname
            new.update({k: v for k, v in entry.items() if k != "slug"})
            if with_maps:
                new["maps"] = uses[wiki_folder].get(slug, [])
            if wiki_folder == "shops":
                # What the wiki calls each item: wiki_name (the game's English name) and wiki_page
                # (its page, when that isn't the slug). The game doesn't read wiki_ fields.
                for it in new.get("items") or []:
                    it["wiki_name"] = po.get(it["slug"], words(it["slug"]))
                    page = find_item(it["slug"])
                    if page and page != it["slug"]:
                        it["wiki_page"] = page
                    elif not page:
                        print(f"note: {slug} sells {it['slug']}, which has no wiki page")
            if new != old:
                changed += 1
                print(("would write" if args.dry_run else "wrote"), path.relative_to(ROOT))
                if not args.dry_run:
                    out.mkdir(parents=True, exist_ok=True)
                    path.write_text(dump(new), encoding="utf-8")
        gone = sorted(p.name for p in out.glob("*.yaml") if p.name not in seen) if out.exists() else []
        for g in gone:
            print(f"note: {wiki_folder}/{g} is not in the game any more (left as it is)")
    print(f"{changed} file(s) {'to change' if args.dry_run else 'changed'}")


if __name__ == "__main__":
    main()
