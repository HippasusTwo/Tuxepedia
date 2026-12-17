#!/usr/bin/env python3
"""Evolution conditions, stored as fields rather than a phrase.

The old wiki wrote each condition as a short phrase ("20", "Time Night,30",
"Bond 80", "Metal Booster"). The game stores the same rules as fields, so the
wiki now does too; the fields follow the game's own where they mean the same:

  to              monster it evolves into (slug)
  at_level        level it evolves at                        (game: at_level)
  items           any one of these items (titles)            (game: item)
  gender          male / female                              (game: gender)
  time_of_day     day / night                                (game: variables daytime)
  season          spring / summer / autumn / winter          (game: variables season)
  min_bond        bond at least this                         (game: bond)
  party_monster   a monster that must be in the party (slug) (game: party_conditions)
  party_count     how many of them (default 1)
  party_element   an element some party member must have
  technique       a technique it must know (title)           (game: tech)
  inside          true: must level up indoors                (game: inside)
  taste           a taste it must have (title)               (game: tastes)
  stats           {stat, comparison, than}                   (game: stats)
  steps           steps walked                               (game: steps)
  form            only this form of the monster evolves this way (a form's name)
  note            anything else, in words

Run this file to convert monster pages that still have the old `condition:`
phrase. Phrases it can't read are kept as `note` and listed.

    python tools/evolutions.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MON = ROOT / "src" / "content" / "monsters"
STATS = {"speed", "dodge", "armour", "armor", "melee", "ranged", "hp"}


def _slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def parse_condition(text) -> dict:
    """The fields for one old-style condition phrase (empty dict for none)."""
    if text is None:
        return {}
    s = str(text).strip()
    if not s:
        return {}
    out: dict = {}

    m = re.fullmatch(r"(\d+)", s)
    if m:
        return {"at_level": int(m.group(1))}

    # "Time Night,30" / "Time Day,20"
    m = re.fullmatch(r"Time (Day|Night)\s*,\s*(\d+)", s, re.I)
    if m:
        return {"at_level": int(m.group(2)), "time_of_day": m.group(1).lower()}

    # "14, while at night" / "14, during the day"
    m = re.fullmatch(r"(\d+),\s*(?:while at|at|during the)\s+(night|day)", s, re.I)
    if m:
        return {"at_level": int(m.group(1)), "time_of_day": m.group(2).lower()}

    # "18 (season:winter)"
    m = re.fullmatch(r"(\d+)\s*\(season:\s*(\w+)\)", s, re.I)
    if m:
        return {"at_level": int(m.group(1)), "season": m.group(2).lower()}

    # "24, if male" / "24 (male only)"
    m = re.fullmatch(r"(\d+)(?:,\s*if (male|female)|\s*\((male|female) only\))", s, re.I)
    if m:
        return {"at_level": int(m.group(1)), "gender": (m.group(2) or m.group(3)).lower()}

    # "32, if it has the Hearty taste"
    m = re.fullmatch(r"(\d+),\s*if it has the (\w+) taste", s, re.I)
    if m:
        return {"at_level": int(m.group(1)), "taste": m.group(2).title()}

    # "12 (if Speed is greater than Dodge)" / "(if Dodge is equal to Speed)"
    m = re.fullmatch(r"(\d+)\s*\(if (\w+) is (greater than|less than|equal to) (\w+)\)", s, re.I)
    if m and m.group(2).lower() in STATS and m.group(4).lower() in STATS:
        comp = {"greater than": "greater_than", "less than": "less_than", "equal to": "equals"}[m.group(3).lower()]
        return {"at_level": int(m.group(1)),
                "stats": {"stat": m.group(2).lower(), "comparison": comp, "than": m.group(4).lower()}}

    # "Bond 80" means a bond of at least 80
    m = re.fullmatch(r"Bond (\d+)", s, re.I)
    if m:
        return {"min_bond": int(m.group(1))}

    # "Party Tumbleworm" / "In Party 2 Puzzlemon"
    m = re.fullmatch(r"(?:In )?Party (?:(\d+) )?([A-Za-z][\w' -]*)", s, re.I)
    if m:
        out = {"party_monster": _slug(m.group(2))}
        if m.group(1) and int(m.group(1)) != 1:
            out["party_count"] = int(m.group(1))
        return out

    m = re.fullmatch(r"Level up while a (\w+) type is in the party", s, re.I)
    if m:
        return {"party_element": m.group(1).title()}

    m = re.fullmatch(r"Level up while knowing (.+)", s, re.I)
    if m:
        return {"technique": m.group(1).strip()}

    if re.fullmatch(r"Level up while (?:in a building|inside|indoors)", s, re.I):
        return {"inside": True}

    m = re.fullmatch(r"(\d+) steps", s, re.I)
    if m:
        return {"steps": int(m.group(1))}

    # A bare item name: one or more capitalised words, nothing else.
    if re.fullmatch(r"[A-Z][\w']*(?: [A-Z][\w']*){0,3}", s) and not re.match(r"(Happiness|If|When|To|In)\b", s):
        return {"items": [s]}

    return {"note": s}


def merge_items(evolutions: list[dict]) -> list[dict]:
    """The old wiki listed "X (Metal Booster)" and "X (Thunderstone)" as two
    evolutions to the same monster; they are one evolution with either item."""
    out: list[dict] = []
    for e in evolutions:
        if set(e) == {"to", "items"}:
            same = next((o for o in out if set(o) == {"to", "items"} and o["to"] == e["to"]), None)
            if same:
                same["items"] += [i for i in e["items"] if i not in same["items"]]
                continue
        out.append(dict(e))
    return out


def structure(evolutions: list[dict]) -> list[dict]:
    """Turn old {to, condition} entries into fields; leave new-style ones alone."""
    out = []
    for e in evolutions or []:
        if "condition" in e:
            fields = parse_condition(e.get("condition"))
            out.append({"to": e["to"], **fields})
        else:
            out.append(dict(e))
    return merge_items(out)


def main() -> int:
    import yaml

    changed, notes = 0, []
    for path in sorted(MON.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1)) or {}
        evs = fm.get("evolutions") or []
        if not any("condition" in e for e in evs):
            continue
        fm["evolutions"] = structure(evs)
        notes += [(path.stem, e["to"], e["note"]) for e in fm["evolutions"] if "note" in e]
        out = "---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=1000) + "---\n" + m.group(2)
        if out != text:
            path.write_text(out, encoding="utf-8", newline="\n")
            changed += 1
    print(f"{changed} monster pages converted")
    if notes:
        print("Kept as a note (not a known pattern):")
        for mon, to, note in notes:
            print(f"  {mon} -> {to}: {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
