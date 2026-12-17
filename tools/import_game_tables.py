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

Place pages (pages with section: world) get game_maps, the game's maps they are about, so they
can show those maps' encounters and shops. A page that already has game_maps is left alone,
so correct them on the page.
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
    out = {}
    for m in re.finditer(r'^msgid "([^"]*)"\nmsgstr "([^"]*)"', text, re.M):
        out.setdefault(m.group(1), m.group(2))     # the first, where the game has one twice
    return out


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


def read_maps(game: Path, po: dict[str, str]) -> dict[str, dict]:
    """Map file stem -> its name, scenario, type and the maps it leads to."""
    out = {}
    folder = game / "mods/tuxemon/maps"
    for tmx in sorted(folder.glob("*.tmx")):
        text = tmx.read_text(encoding="utf-8", errors="replace")
        events = folder / f"{tmx.stem}.yaml"
        if events.exists():
            text += "\n" + events.read_text(encoding="utf-8", errors="replace")
        prop = lambda k: (m.group(1) if (m := re.search(rf'name="{k}" value="([^"]*)"', text)) else None)
        slug = prop("slug")
        out[tmx.stem] = {"name": po.get(slug, slug) if slug else tmx.stem, "scenario": prop("scenario"), "type": prop("map_type"),
                         "leads_to": sorted(set(re.findall(r"transition_teleport player,([\w-]+)\.tmx", text)) - {tmx.stem})}
    return out


# Campaigns the wiki's place pages describe; a map of another campaign is only matched to a
# page none of these maps match.
CAMPAIGNS = ("spyder", "eclipse")
PLACES = ("regions", "settlements", "routes", "places")
INSIDE = ("shop", "notype", "building", "interior", "center", "dungeon")


def place_pages(game: Path, po: dict[str, str], dry_run: bool) -> int:
    """Give each place page (section: world, a place's subsection) game_maps: the game's maps it is about, unless it has them.

    A map goes with the page of the same name ("Route A" also with "Side Route A"), else the
    page whose id starts with its name's first word (omnichannel2: Omnichannel HQ), else, for a
    building, the one page among the maps it leads to (spyder_candy_scoop: Candy Town)."""
    maps = read_maps(game, po)
    pages = {}
    for p in sorted((CONTENT / "pages").glob("*.md")):
        text = p.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        fm = yaml.safe_load(text.split("---")[1]) or {}
        if fm.get("section") == "world" and fm.get("subsection") in PLACES and fm.get("title"):
            pages[p.stem] = (p, fm, text)
    by_title = {slugify(fm["title"]): k for k, (_, fm, _) in pages.items()}

    def direct(stem: str):
        name = slugify(maps[stem]["name"])
        if name in by_title:
            return by_title[name]
        joined = [k for tt, k in by_title.items() if tt.replace("_", "") == name.replace("_", "")]   # radiotower
        if len(joined) == 1:
            return joined[0]
        # "Route A" is "Side Route A"; a one-word name ("Tunnel") is too vague for this.
        ends = [k for t, k in by_title.items() if "_" in name and t.endswith("_" + name)]
        if len(ends) == 1:
            return ends[0]
        first = re.sub(r"\d+$", "", name.split("_")[0])
        starts = [k for k in pages if len(first) > 3 and (k == first or k.startswith(first + "_"))]
        return starts[0] if len(starts) == 1 else None

    found: dict[str, list[str]] = {}
    for stem, m in maps.items():
        if "test" in stem:
            continue
        page = direct(stem)
        if not page and (m["type"] or "notype") in INSIDE:
            near = {direct(x) for x in m["leads_to"] if x in maps} - {None}
            page = near.pop() if len(near) == 1 else None
        if page:
            found.setdefault(page, []).append(stem)
    changed = 0
    for page, stems in found.items():
        ours = [s for s in stems if maps[s]["scenario"] in CAMPAIGNS]
        stems = ours or stems
        path, fm, text = pages[page]
        if fm.get("game_maps"):
            continue
        changed += 1
        print(("would set" if dry_run else "set"), f"game_maps on {path.relative_to(ROOT)}: {', '.join(stems)}")
        if not dry_run:
            head, rest = text[3:].split("\n---", 1)
            add = "game_maps:\n" + "".join(f"- {s}\n" for s in sorted(stems))
            path.write_text("---" + head.rstrip("\n") + "\n" + add + "---" + rest, encoding="utf-8")
    return changed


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
    changed += place_pages(game, po, args.dry_run)
    print(f"{changed} file(s) {'to change' if args.dry_run else 'changed'}")


if __name__ == "__main__":
    main()
