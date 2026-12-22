#!/usr/bin/env python3
"""Copy the game's gameplay fields onto the wiki's monster, technique, item and condition pages.

    python3 tools/import_game_fields.py PATH/TO/tuxemon            (a checkout of the game)
    python3 tools/import_game_fields.py PATH/TO/tuxemon --dry-run

Safe to run again whenever the game changes. The pages were exported from the old wiki, which
had no place for many of the game's fields (catch resistance, a monster's sex ratio, how long a
condition lasts...). This copies those fields from mods/tuxemon/db/{monster,technique,item,status}
onto the pages, under the game's own field names, so the wiki can write them back one day.

For each table, every field the game uses is in one of three lists below:

- COPY: copied onto the page as the game has it. The tool owns these fields: a value the game
  drops is taken off the page, so correct them in the game, not on the wiki.
- COVERED: the wiki already has it, under its own name and format (the game's height is the
  wiki's height_cm). Kept in step with the game by hand or by the other tools.
- IGNORED: not worth a field on the page: the translation keys for battle text, menus,
  animations and sounds (the wiki has its own text and file pages), the game's slug.

A field the game has that is in none of the lists is reported as new, so it can't be missed:
add it to one of them.

Only the fields the game's file sets are copied; a field it leaves at its default isn't (the
game's defaults are in tuxemon/db.py). Empty values ([] and {}) aren't copied either.

Monsters also get catch_resistance ({lower, upper}) from lower_catch_resistance and
upper_catch_resistance.

Pages are matched by id: the game's slug is the page's file name (techniques: see RENAMED in
tools/techniques.py; conditions: STATUS_ALIASES there, or the slug without underscores). Items
use the wiki's item finder (tools/import_game_tables.py), so the game's Fire Mantle, Sky Mantle...
all go to the Element Mantle page: a value they share goes on the page, and a value that differs
goes on each of the page's variants. Game entries with no page are reported, not made.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import import_game_tables as tables  # noqa: E402
import techniques as tech_tool  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "src/content"

# Text, menus, pictures and sounds: the wiki shows these its own way.
PRESENTATION = {"use_tech", "use_item", "use_success", "use_failure", "gain_cond", "confirm_text",
                "cancel_text", "menu_actions", "visuals", "sound", "sounds", "sprite", "sprites", "icon"}

TABLES = {
    "monsters": {
        "game": "monster",
        "copy": ["gender_weights", "randomly", "max_moves", "flairs"],
        "covered": {"txmn_id": "txmn_id", "species": "species", "height": "height_cm", "weight": "weight_kg",
                    "stage": "stages", "terrains": "terrains", "types": "types", "shape": "body_shape",
                    "tags": "tags", "catch_rate": "catch_rate", "moveset": "techniques",
                    "evolutions": "evolutions", "history": "evolutions (the game's history is worked out from them)",
                    "lower_catch_resistance": "catch_resistance", "upper_catch_resistance": "catch_resistance"},
        "ignored": PRESENTATION,
    },
    "techniques": {
        "game": "technique",
        "copy": ["sort", "modifiers", "behaviors", "min_recharge", "initial_delay", "starting_charge",
                 "cooldown_multiplier"],
        "covered": {"tech_id": "txmn_id", "accuracy": "accuracy", "category": "family", "range": "category",
                    "types": "sub_elements", "conditions": "conditions", "effects": "effects",
                    "healing_power": "healing_power", "potency": "potency", "power": "power",
                    "recharge": "recharge", "speed": "speed", "stat_modifiers": "stat_modifiers",
                    "tags": "tags", "target": "target"},
        "ignored": PRESENTATION,
    },
    "items": {
        "game": "item",
        "copy": ["sort", "rarity", "modifiers", "behaviors", "element_resistances", "granted_techniques",
                 "granted_statuses", "max_wear", "break_chance", "break_into_item", "reward_method",
                 "money_multiplier", "dynamic_menu"],
        "covered": {"category": "item_category", "conditions": "conditions", "cost": "cost", "effects": "effects",
                    "immunity_to_status": "immunity_to_status", "stat_modifiers": "stat_modifiers",
                    "usable_in": "usable_in"},
        "ignored": PRESENTATION,
    },
    "conditions": {
        "game": "status",
        "copy": ["sort", "duration", "max_stacks", "step_interval", "step_effect_type", "step_effect_value",
                 "modifiers", "behaviors", "bond"],
        "covered": {"cond_id": "txmn_id", "category": "positive_or_negative",
                    "on_positive_status": "response_to_positive_condition",
                    "on_negative_status": "response_to_negative_condition",
                    "on_tech_use": "response_to_technique_use", "on_item_use": "response_to_item_use",
                    "conditions": "conditions", "effects": "effects", "stat_modifiers": "stat_modifiers"},
        "ignored": PRESENTATION,
    },
}

# Where new fields go: before the first of these, so the wiki's own bookkeeping stays last.
BOOKKEEPING = ("sources", "source_explanation", "contributors", "anonymous_edits", "wiki_title",
               "needs_fixing", "other_fields")


def empty(v) -> bool:
    return v is None or v == [] or v == {}


# ------------------------------------------------------------------ frontmatter, edited as text
# Only the fields this tool owns are touched, so the rest of a page keeps its layout.
def split(text: str) -> tuple[list[str], str]:
    m = re.match(r"---\n(.*?\n)---\n?(.*)\Z", text, re.S)
    if not m:
        raise ValueError("no frontmatter")
    return m.group(1).splitlines(), m.group(2)


def block(lines: list[str], key: str) -> tuple[int, int] | None:
    """Where a top-level key's lines are: [start, end)."""
    for i, line in enumerate(lines):
        if line == f"{key}:" or line.startswith(f"{key}: "):
            j = i + 1
            while j < len(lines) and (lines[j].startswith((" ", "- ")) or lines[j] == "-"):
                j += 1
            return i, j
    return None


def set_field(lines: list[str], key: str, value) -> list[str]:
    """Put key: value in the frontmatter (replacing it where it is), or take it out if value is None."""
    new = [] if value is None else yaml.safe_dump({key: value}, sort_keys=False, allow_unicode=True,
                                                  width=1000).splitlines()
    at = block(lines, key)
    if at:
        return lines[:at[0]] + new + lines[at[1]:]
    if not new:
        return lines
    marks = [b[0] for k in BOOKKEEPING if (b := block(lines, k))]
    i = min(marks) if marks else len(lines)
    return lines[:i] + new + lines[i:]


def field_value(lines: list[str], key: str):
    at = block(lines, key)
    return (yaml.safe_load("\n".join(lines[at[0]:at[1]])) or {}).get(key) if at else None


# ------------------------------------------------------------------ matching
def page_finders(game: Path, po: dict[str, str]):
    monsters = {p.stem for p in (CONTENT / "monsters").glob("*.md")}
    techs = {p.stem for p in (CONTENT / "techniques").glob("*.md")}
    tech_back = {tech_tool.RENAMED.get(p, p): p for p in techs}
    conds = {p.stem for p in (CONTENT / "conditions").glob("*.md")}
    cond_flat = {c.replace("_", ""): c for c in conds}
    find_item = tables.item_page_finder(po)

    def condition(slug: str) -> str | None:
        alias = tech_tool.STATUS_ALIASES.get(slug)
        if alias in conds:
            return alias
        return slug if slug in conds else cond_flat.get(slug.replace("_", ""))

    return {
        "monsters": lambda s: s if s in monsters else None,
        "techniques": lambda s: tech_back.get(s),
        "items": find_item,
        "conditions": condition,
    }


def variant_index(fm: dict, slug: str, po: dict[str, str]) -> int | None:
    """Which of an item page's variants is the game's item `slug` (same rule as item_page_finder)."""
    want = tables.slugify(po.get(slug, slug))
    for i, v in enumerate(fm.get("variants") or []):
        key = v.get("element") or v.get("technique")
        name = v.get("name") or (fm.get("variant_name") or "").replace("{name}", po.get(key or "", key or ""))
        if tables.slugify(name) == want:
            return i
    return None


# ------------------------------------------------------------------ the import
def wanted(kind: str, entry: dict) -> dict:
    """The fields this tool puts on a page for one game entry (None: take it off)."""
    spec = TABLES[kind]
    out = {f: (None if empty(entry.get(f)) else entry[f]) for f in spec["copy"]}
    if kind == "monsters":
        lo, up = entry.get("lower_catch_resistance"), entry.get("upper_catch_resistance")
        out["catch_resistance"] = {"lower": lo, "upper": up} if lo is not None and up is not None else None
    return out


def new_fields(kind: str, entries: list[tuple[str, str, dict]]) -> dict[str, int]:
    spec = TABLES[kind]
    known = set(spec["copy"]) | set(spec["covered"]) | set(spec["ignored"]) | {"slug"}
    found: dict[str, int] = defaultdict(int)
    for _, _, e in entries:
        for k, v in e.items():
            if k not in known and not empty(v):
                found[k] += 1
    return dict(found)


def unique(kind: str, entries: list[tuple[str, str, dict]]) -> list[tuple[str, str, dict]]:
    """One entry per slug. Where the game has a slug in more than one file (a copied file whose
    slug wasn't changed), say so and use the file named after the slug, else the first."""
    by_slug: dict[str, list[tuple[str, str, dict]]] = defaultdict(list)
    for e in entries:
        by_slug[e[0]].append(e)
    out = []
    for slug, group in by_slug.items():
        if len(group) > 1:
            files = [f for _, f, _ in group]
            named = [e for e in group if Path(e[1]).stem.endswith(slug)]
            pick = (named or group)[0]
            print(f"GAME BUG: {kind}: slug `{slug}` is in {len(group)} files ({', '.join(files)}); "
                  f"using {pick[1]}")
            group = [pick]
        out.append(group[0])
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("game", type=Path, help="a checkout of the game (the folder holding mods/)")
    ap.add_argument("--dry-run", action="store_true", help="report what would change, change nothing")
    args = ap.parse_args()
    game = args.game
    if not (game / "mods/tuxemon/db").is_dir():
        sys.exit(f"{game} is not a checkout of the game (no mods/tuxemon/db)")
    po = tables.po_strings(game)
    finders = page_finders(game, po)
    changed = 0
    for kind, spec in TABLES.items():
        entries = unique(kind, list(tables.game_entries(game, spec["game"])))
        for field, n in sorted(new_fields(kind, entries).items()):
            print(f"NEW FIELD: the game's {spec['game']} data has `{field}` ({n} entries), which "
                  f"tools/import_game_fields.py doesn't know: add it to COPY, COVERED or IGNORED for {kind}")
        # Page id -> the game entries that go on it (several for an item family page).
        by_page: dict[str, list[tuple[str, dict]]] = defaultdict(list)
        for slug, _, entry in entries:
            page = finders[kind](slug)
            if page:
                by_page[page].append((slug, entry))
            else:
                print(f"note: {kind}: the game's `{slug}` has no page")
        for page, group in sorted(by_page.items()):
            path = CONTENT / kind / f"{page}.md"
            text = path.read_text(encoding="utf-8")
            lines, body = split(text)
            values = [wanted(kind, e) for _, e in group]
            shared = {f: values[0][f] for f in values[0] if all(v[f] == values[0][f] for v in values)}
            for f, v in shared.items():
                lines = set_field(lines, f, v)
            differs = [f for f in values[0] if f not in shared]
            if len(group) > 1 or field_value(lines, "variants"):
                # A family page: what differs goes on each variant; what's shared, off them.
                fm = yaml.safe_load("\n".join(lines)) or {}
                variants = fm.get("variants") or []
                if variants:
                    for v in variants:
                        for f in values[0]:
                            v.pop(f, None)
                    for (slug, _), val in zip(group, values):
                        i = variant_index(fm, slug, po)
                        if i is None:
                            if differs:
                                print(f"note: {kind}/{page}: no variant for the game's `{slug}`, so its "
                                      f"{', '.join(differs)} isn't on the page")
                            continue
                        variants[i].update({f: val[f] for f in differs if val[f] is not None})
                    lines = set_field(lines, "variants", variants)
                elif differs:
                    print(f"note: {kind}/{page}: the game's {', '.join(s for s, _ in group)} differ on "
                          f"{', '.join(differs)}, and the page has no variants to put them on")
            new = "---\n" + "\n".join(lines) + "\n---\n" + body
            if new != text:
                changed += 1
                print(("would change" if args.dry_run else "changed"), path.relative_to(ROOT))
                if not args.dry_run:
                    path.write_text(new, encoding="utf-8", newline="\n")
    print(f"{changed} page(s) {'to change' if args.dry_run else 'changed'}")


if __name__ == "__main__":
    main()
