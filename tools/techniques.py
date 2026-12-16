#!/usr/bin/env python3
"""Technique effects, stored the way the game stores them, and a check against the game.

The old wiki wrote a technique's effects as loose phrases ("foresight 3",
"Switch Wood Target", "healing user") with the conditions it gives in two
separate lists (User Condition, Target Condition) and an "Is area" flag. The
game (mods/tuxemon/db/technique/*.yaml in the Tuxemon repository) stores them
as rules, and the wiki now does too, with the game's field names:

  effects         what happens, in order: {type, parameters}
                    - type: give
                      parameters: [exhausted, enemy_monster]
                  give/remove/switch/... take their parameters as the game does;
                  a status is named by its game slug (noddingoff, elementalshield).
                  The conditions a technique gives its user or target are the
                  `give` effects aimed at own_* or enemy_* monsters.
  conditions      when it can be used: {type, parameters, operator: is | not}
  stat_modifiers  for `statchange`: {stat: {step: 1}} (or value/operation/...)
  target          who it is aimed at, the game's six switches: enemy_monster,
                  enemy_team, enemy_trainer, own_monster, own_team, own_trainer.
                  An area attack is one aimed at enemy_team (the old "Is area").

Commands (GAME is a checkout of the Tuxemon repository, default ../Tuxemon):

    python tools/techniques.py convert [--game GAME] [--before DIR]
        Rewrite technique pages still in the old format. Techniques the game has
        take the game's effects and target; the rest are converted by hand
        (WIKI_ONLY below) or, failing that, from their phrases. Pages already
        converted but without a target get one. With --before (a copy of the
        pages in the old format), where the old fields said something the game
        doesn't (a condition, an area attack, who is healed), the old value is
        kept on the page as a needs_fixing note.

    python tools/techniques.py add [--game GAME]
        Make a page for each game technique the wiki doesn't have yet, from the
        game's data. Techniques the game keeps for itself (sort: meta, such as
        Run, Forfeit, Swap and Skip) are marked `internal: true`: they get a page
        but stay out of the main technique list.

    python tools/techniques.py report [--game GAME] [--out FILE]
        Compare every technique page with the game's data and write a Markdown
        list of what differs (default tools/technique-report.md).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TECH = ROOT / "src" / "content" / "techniques"
COND = ROOT / "src" / "content" / "conditions"

# Wiki page id -> game slug, where they differ.
RENAMED = {"wall_of_fire": "wall_fire"}

# Game status slugs whose condition page isn't the slug with its underscores removed.
STATUS_ALIASES = {"poison": "poisoned", "recover": "recovering", "spyderbite": "spyder_bite"}

TARGET_KEYS = ("enemy_monster", "enemy_team", "enemy_trainer", "own_monster", "own_team", "own_trainer")


def target_of(*aimed: str) -> dict:
    return {k: k in aimed for k in TARGET_KEYS}

# Techniques the game doesn't have (proposals), converted by hand from the old
# Effects / User Condition / Target Condition fields and the page text.
WIKI_ONLY: dict[str, dict] = {
    "body_swap": {"target": target_of("enemy_monster"), "effects": []},          # unfinished: the page lists three ideas
    "charge": {"target": target_of("enemy_monster"), "effects": [
        {"type": "foresight", "parameters": ["3"]},
        {"type": "damage"},
        {"type": "give", "parameters": ["charging", "own_monster"]}]},
    "cheat": {"effects": []},              # "a random buff to a random target": no game effect does this
    "earth_charge": {"target": target_of("enemy_monster"), "effects": [
        {"type": "foresight", "parameters": ["3"]},
        {"type": "damage"},
        {"type": "give", "parameters": ["charging", "own_monster"]}]},
    "fey_light": {"target": target_of("enemy_monster"), "effects": [
        {"type": "damage"},
        {"type": "give", "parameters": ["lifeleech", "enemy_monster"]}]},
    "glowing_punch": {"target": target_of("enemy_monster"), "effects": [{"type": "damage"}]},
    "heavy_metal": {"target": target_of("enemy_monster"), "effects": [
        {"type": "damage"},
        {"type": "remove", "parameters": ["all", "own_monster:enemy_monster"]}]},
    "lie": {"effects": []},                # "a random negative condition to a random target"
    "neuroshock": {"target": target_of("enemy_monster"), "effects": [
        {"type": "damage"},
        {"type": "give", "parameters": ["confused", "enemy_monster"]}]},
    "nursery_song": {"target": target_of("enemy_monster"), "effects": [
        {"type": "give", "parameters": ["noddingoff", "enemy_monster"]}]},
    "poison_gas": {"target": target_of("enemy_monster"), "effects": [
        {"type": "damage"},
        {"type": "give", "parameters": ["poison", "enemy_monster"]}]},
    "poisonous": {"target": target_of("own_monster"), "effects": [
        {"type": "reverse", "parameters": ["own_monster"]},
        {"type": "remove", "parameters": ["poison", "own_monster"]},
        {"type": "give", "parameters": ["elementalshield", "own_monster"]}]},
    "psychic_puppets": {"target": target_of("enemy_monster"), "effects": [
        {"type": "foresight", "parameters": ["3"]},
        {"type": "damage"}]},
    "shade_shield": {"target": target_of("own_monster"), "effects": [
        {"type": "give", "parameters": ["elementalshield", "own_monster"]}]},
    "shadow_sphere": {"target": target_of("enemy_monster"), "effects": [{"type": "damage"}]},
    "siren": {"target": target_of("enemy_monster"), "effects": [{"type": "sacrifice", "parameters": ["1"]}]},
    "spread_disease": {"target": target_of("enemy_monster"), "effects": [
        {"type": "damage"},
        {"type": "give", "parameters": ["festering", "enemy_monster"]}]},
    "summon_fire_spirits": {"target": target_of("enemy_monster"), "effects": [
        {"type": "foresight", "parameters": ["3"]},
        {"type": "damage"}]},
    "summon_ice_spirits": {"target": target_of("enemy_monster"), "effects": [
        {"type": "foresight", "parameters": ["3"]},
        {"type": "damage"},
        {"type": "give", "parameters": ["slow", "enemy_monster"]}]},
    "summon_shadows": {"target": target_of("enemy_monster"), "effects": [
        {"type": "foresight", "parameters": ["2"]},
        {"type": "damage"}]},
    "summon_water_spirits": {"target": target_of("enemy_monster"), "effects": [
        {"type": "foresight", "parameters": ["3"]},
        {"type": "damage"},
        {"type": "give", "parameters": ["stuck", "enemy_monster"]}]},
    "wind_leaf_blade": {"target": target_of("enemy_monster"), "effects": [{"type": "damage"}]},
}

OLD_FIELDS = ("user_condition", "target_condition", "is_area")

# The game's label for "none" (category and tags of its internal techniques).
NOTYPE = "notype"


def is_internal(g: dict) -> bool:
    """Used by the game itself (menus, confusion, plagues), not learned by monsters."""
    return g.get("sort") == "meta"


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", str(s).lower()).strip("_")


def status_slug(name: str) -> str:
    """Game status slug for a condition as the old wiki named it ("Nodding Off" -> noddingoff)."""
    s = re.sub(r"[^a-z]", "", str(name).lower())
    back = {v.replace("_", ""): k for k, v in STATUS_ALIASES.items()}
    return back.get(s, s)


# ------------------------------------------------------------------ pages
def read_page(path: Path):
    import yaml
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        raise ValueError(f"{path}: no frontmatter")
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


def write_page(path: Path, fm: dict, body: str) -> None:
    import yaml
    out = "---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=1000) + "---\n" + body
    path.write_text(out, encoding="utf-8", newline="\n")


def is_old(fm: dict) -> bool:
    return any(k in fm for k in OLD_FIELDS) or any(isinstance(e, str) for e in fm.get("effects") or [])


# ------------------------------------------------------------------ game
def load_game(game: Path) -> tuple[dict, dict]:
    """Game techniques by slug, and English names/descriptions by msgid."""
    import yaml
    db = game / "mods" / "tuxemon" / "db" / "technique"
    if not db.is_dir():
        sys.exit(f"no game data at {db} (pass --game)")
    techs = {}
    for f in sorted(db.glob("*.yaml")):
        d = yaml.safe_load(f.read_text(encoding="utf-8"))
        techs[d["slug"]] = d
    po = game / "mods" / "tuxemon" / "l18n" / "en_US" / "LC_MESSAGES" / "base.po"
    return techs, read_po(po)


def read_po(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    if not path.exists():
        return out
    key = None
    cur: list[str] | None = None
    for line in path.read_text(encoding="utf-8").splitlines() + [""]:
        if line.startswith("msgid "):
            key, cur = _po_str(line[6:]), None
        elif line.startswith("msgstr ") and key is not None:
            cur = [_po_str(line[7:])]
        elif line.startswith('"') and cur is not None:
            cur.append(_po_str(line))
        elif cur is not None:
            out[key] = "".join(cur)
            key, cur = None, None
    return out


def _po_str(s: str) -> str:
    s = s.strip()
    return s[1:-1].replace('\\"', '"').replace("\\n", "\n") if s.startswith('"') else s


def game_fields(g: dict) -> dict:
    """The effect fields of a game technique, as the wiki stores them."""
    effects = []
    for e in g.get("effects") or []:
        x = {"type": e["type"]}
        if e.get("parameters"):
            x["parameters"] = [str(p) for p in e["parameters"]]
        effects.append(x)
    out: dict = {"effects": effects}
    conds = [{"type": c["type"], "parameters": [str(p) for p in c.get("parameters") or []], "operator": c["operator"]}
             for c in g.get("conditions") or []]
    if conds:
        out["conditions"] = conds
    if g.get("stat_modifiers"):
        out["stat_modifiers"] = g["stat_modifiers"]
    if g.get("target"):
        out["target"] = {k: bool(g["target"].get(k)) for k in TARGET_KEYS}
    return out


# ------------------------------------------------------------------ old phrases
def from_phrases(phrases: list[str], user_conditions: list[str], target_conditions: list[str],
                 power=None) -> list[dict]:
    """Best guess at structured effects from the old wiki's fields. Each phrase
    becomes {type: first word, parameters: the rest}; conditions become `give`."""
    effects: list[dict] = []
    if power:
        effects.append({"type": "damage"})
    for p in phrases:
        words = str(p).strip().strip('"').split()
        if not words or words[0].isdigit():
            continue
        t = slug(words[0])
        rest = words[1:]
        if t == "multi" and rest[:1] == ["attack"]:
            t, rest = "multiattack", rest[1:]
        t = {"multi_attack": "multiattack", "healing": "healing", "cooldown": "cooldown_modifier"}.get(t, t)
        if t == "damage" and not rest:
            if {"type": "damage"} not in effects:
                effects.append({"type": "damage"})
            continue
        x: dict = {"type": t}
        if rest:
            x["parameters"] = [slug(w) for w in rest]
        effects.append(x)
    for c in user_conditions:
        effects.append({"type": "give", "parameters": [status_slug(c), "own_monster"]})
    for c in target_conditions:
        effects.append({"type": "give", "parameters": [status_slug(c), "enemy_monster"]})
    return effects


def place(fm: dict, new: dict) -> dict:
    """fm without the old fields, with `new` (effects, conditions, stat_modifiers)
    after power (or accuracy, or at the end)."""
    drop = set(OLD_FIELDS) | {"effects", "conditions", "stat_modifiers"}
    keys = [k for k in fm if k not in drop]
    anchor = next((k for k in ("power", "accuracy", "speed") if k in keys), None)
    out: dict = {}
    for k in keys:
        out[k] = fm[k]
        if k == anchor:
            out.update(new)
    if anchor is None:
        out.update(new)
    return out


def old_notes(old: dict, g: dict) -> list[str]:
    """What the old wiki fields said that the game's data doesn't, as needs_fixing notes."""
    notes = []
    new = game_fields(g)
    given = gives(new["effects"])
    for c in old.get("user_condition") or []:
        if not any(s == status_slug(c) and w.startswith("user") for s, w in given):
            notes.append(f"Old wiki User Condition: {c}. The game doesn't give it to the user.")
    for c in old.get("target_condition") or []:
        if not any(s == status_slug(c) and w.startswith("target") for s, w in given):
            notes.append(f"Old wiki Target Condition: {c}. The game doesn't give it to the target.")
    phrases = [str(p).strip().lower() for p in old.get("effects") or []]
    area = str(old.get("is_area")) == "True" or any(p in ("area", "areas") for p in phrases)
    team = bool(new.get("target", {}).get("enemy_team"))
    if area != team:
        aimed = ", ".join(k for k, v in new.get("target", {}).items() if v) or "nothing"
        notes.append(f"Old wiki: {'an area attack' if area else 'not an area attack'}. The game targets {aimed}.")
    healing = {e["parameters"][0] for e in new["effects"] if e["type"] == "healing" and e.get("parameters")}
    if "healing target" in phrases and "enemy_monster" not in healing:
        notes.append(f"Old wiki Effects: healing target. The game heals {', '.join(sorted(healing)) or 'its targets'}.")
    return notes


def add_target(fm: dict, target: dict) -> dict:
    """fm with target after the effect fields."""
    keys = [k for k in fm if k != "target"]
    anchor = next(k for k in ("stat_modifiers", "conditions", "effects") if k in keys)
    out: dict = {}
    for k in keys:
        out[k] = fm[k]
        if k == anchor:
            out["target"] = target
    return out


def convert(game: Path, before: Path | None = None) -> int:
    techs, _ = load_game(game)
    unread = []
    n = 0
    for path in sorted(TECH.glob("*.md")):
        fm, body = read_page(path)
        pid = path.stem
        g = techs.get(RENAMED.get(pid, pid))
        if before and g and (before / path.name).exists():
            old = read_page(before / path.name)[0]
            have = {x.get("issue") for x in fm.get("needs_fixing") or []}
            notes = [x for x in old_notes(old, g) if x not in have]
            if notes:
                fm["needs_fixing"] = (fm.get("needs_fixing") or []) + [{"issue": x} for x in notes]
                write_page(path, fm, body)
                n += 1
        if not is_old(fm) and "effects" in fm:
            target = game_fields(g).get("target") if g else (WIKI_ONLY.get(pid) or {}).get("target")
            if target and fm.get("target") != target:
                write_page(path, add_target(fm, target), body)
                n += 1
            continue
        if g:
            new = game_fields(g)
        elif pid in WIKI_ONLY:
            new = dict(WIKI_ONLY[pid])
        else:
            new = {"effects": from_phrases(fm.get("effects") or [], fm.get("user_condition") or [],
                                           fm.get("target_condition") or [], fm.get("power"))}
            unread.append(pid)
        write_page(path, place(fm, new), body)
        n += 1
    print(f"converted {n} technique pages")
    if unread:
        print("guessed from the old phrases (check these):", ", ".join(unread))
    return 0


# ------------------------------------------------------------------ report
SPEEDS = {"extremely_slow", "very_slow", "slow", "normal", "fast", "very_fast", "extremely_fast"}


def _num(v):
    return None if v is None or v == "" else float(v)


def _same_num(a, b) -> bool:
    a, b = _num(a), _num(b)
    return (a or 0.0) == (b or 0.0)


def _fmt(v) -> str:
    if v is None or v == [] or v == "":
        return "—"
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    if isinstance(v, list):
        return ", ".join(_fmt(x) for x in v) or "—"
    return str(v).replace("|", "\\|").replace("\n", " ")


def effect_text(e: dict) -> str:
    p = e.get("parameters") or []
    return e["type"] + (" " + " ".join(str(x) for x in p) if p else "")


WHO = {"own_monster": "user", "enemy_monster": "target", "own_team": "user's team", "enemy_team": "target's team"}


def gives(effects: list[dict]) -> set[tuple[str, str]]:
    """(status, who) for each monster or team a give effect aims at."""
    out = set()
    for e in effects:
        p = e.get("parameters") or []
        if e.get("type") == "give" and len(p) >= 2:
            for o in p[1].split(":"):
                out.add((p[0], WHO.get(o, o)))
    return out


def compare(pid: str, fm: dict, g: dict, po: dict) -> list[tuple[str, str, str]]:
    """(field, wiki, game) for each field that differs."""
    diffs = []

    def d(field, wiki, game):
        diffs.append((field, _fmt(wiki), _fmt(game)))

    if RENAMED.get(pid):
        d("page name / slug", pid, g["slug"])
    if bool(fm.get("internal")) != is_internal(g):
        d("internal", bool(fm.get("internal")), is_internal(g))
    if fm.get("txmn_id") != (g.get("tech_id") or None):
        d("txmn_id", fm.get("txmn_id"), g.get("tech_id"))
    name = po.get(g["slug"])
    if name and fm.get("title") != name:
        d("title", fm.get("title"), name)
    desc = po.get(f"{g['slug']}_description")
    if desc and (fm.get("blurb") or "").strip() != desc.strip():
        d("blurb", fm.get("blurb"), desc)
    if [slug(c) for c in fm.get("category") or []] != [g.get("range")]:
        d("category (game: range)", fm.get("category"), g.get("range"))
    if [slug(c) for c in fm.get("family") or []] != [c for c in [g.get("category")] if c != NOTYPE]:
        d("family (game: category)", fm.get("family"), g.get("category"))
    wiki_el = sorted(slug(x) for x in fm.get("sub_elements") or [])
    game_el = sorted(x for x in g.get("types") or [] if x)
    if wiki_el != game_el:
        d("sub_elements (game: types)", fm.get("sub_elements"), game_el)
    if slug(fm.get("speed") or "normal") != (g.get("speed") or "normal"):
        d("speed", fm.get("speed"), g.get("speed"))
    for f in ("accuracy", "power", "potency", "recharge", "healing_power"):
        if not _same_num(fm.get(f), g.get(f)):
            d(f, fm.get(f), g.get(f))
    wiki_tags = sorted(slug(t) for t in fm.get("tags") or [])
    if wiki_tags != sorted(t for t in g.get("tags") or [] if t != NOTYPE):
        d("tags", fm.get("tags"), sorted(t for t in g.get("tags") or [] if t != NOTYPE))
    new = game_fields(g)
    if fm.get("effects") != new["effects"]:
        d("effects", [effect_text(e) for e in fm.get("effects") or []], [effect_text(e) for e in new["effects"]])
    if (fm.get("conditions") or []) != new.get("conditions", []):
        d("conditions", [effect_text(c) + f" ({c.get('operator')})" for c in fm.get("conditions") or []],
          [effect_text(c) + f" ({c['operator']})" for c in new.get("conditions", [])])
    if (fm.get("target") or {}) != new.get("target", {}):
        d("target", ", ".join(k for k, v in (fm.get("target") or {}).items() if v),
          ", ".join(k for k, v in new.get("target", {}).items() if v))
    if (fm.get("stat_modifiers") or {}) != new.get("stat_modifiers", {}):
        d("stat_modifiers", str(fm.get("stat_modifiers") or ""), str(new.get("stat_modifiers") or ""))
    return diffs


def old_vs_game(fm: dict, g: dict, statuses: set[str]) -> list[str]:
    """Where the old wiki's effect phrases and condition lists disagreed with the game."""
    notes = []
    old_effects = from_phrases([], fm.get("user_condition") or [], fm.get("target_condition") or [])
    for p in fm.get("effects") or []:   # "festering enemy_team:own_team" was a give written as a phrase
        m = re.fullmatch(r"(\w+) ((?:own|enemy)_(?:monster|team)(?::(?:own|enemy)_(?:monster|team))*)", str(p).strip())
        if m and status_slug(m.group(1)) in statuses:
            old_effects.append({"type": "give", "parameters": [status_slug(m.group(1)), m.group(2)]})
    old = gives(old_effects)
    new = gives(game_fields(g)["effects"])
    for s, to in sorted(old - new):
        notes.append(f"wiki gave {to} **{s}**; the game doesn't")
    for s, to in sorted(new - old):
        notes.append(f"game gives {to} **{s}**; the wiki didn't list it")
    phrases = [str(p) for p in fm.get("effects") or [] if isinstance(p, str)]
    if fm.get("is_area"):
        phrases.append(f"is_area: {fm['is_area']}")
    if phrases:
        notes.append("old effects text: " + "; ".join(f"`{p}`" for p in phrases))
    return notes


def report(game: Path, out: Path, baseline: Path | None) -> int:
    techs, po = load_game(game)
    pages = {p.stem: read_page(p)[0] for p in sorted(TECH.glob("*.md"))}
    # The old fields, from a copy of the pages before `convert`, if given.
    before = {p.stem: read_page(p)[0] for p in sorted(baseline.glob("*.md"))} if baseline else {}
    to_game = {pid: RENAMED.get(pid, pid) for pid in pages}
    matched = {pid: gs for pid, gs in to_game.items() if gs in techs}
    wiki_only = sorted(pid for pid in pages if pid not in matched)
    game_only = sorted(set(techs) - set(matched.values()))
    ids = {g.get("tech_id"): s for s, g in techs.items()}
    statuses = {f.stem for f in (game / "mods" / "tuxemon" / "db" / "status").glob("*.yaml")}

    lines = ["# Techniques: wiki vs game", "",
             f"Wiki pages: {len(pages)}. Game techniques: {len(techs)}. In both: {len(matched)}.", "",
             "Generated by `python tools/techniques.py report`. Numbers left blank on the wiki count as 0.", ""]

    by_field: dict[str, int] = {}
    rows = []
    for pid, gs in sorted(matched.items()):
        diffs = compare(pid, pages[pid], techs[gs], po)
        for f, *_ in diffs:
            by_field[f] = by_field.get(f, 0) + 1
        if diffs:
            rows.append((pid, gs, diffs))

    lines += ["## Summary", "", "| Field | Techniques that differ |", "|---|---|"]
    lines += [f"| {f} | {n} |" for f, n in sorted(by_field.items(), key=lambda x: -x[1])]
    lines += ["", f"Techniques with at least one difference: {len(rows)} of {len(matched)}.", ""]

    lines += ["## Only on the wiki", "", "| Page | TXMN ID | Notes |", "|---|---|---|"]
    for pid in wiki_only:
        fm = pages[pid]
        i = fm.get("txmn_id")
        note = []
        if i in ids:
            note.append(f"game uses ID {i} for `{ids[i]}`")
        if "Complete" not in (fm.get("completed") or []):
            note.append("not marked complete")
        lines.append(f"| [{fm['title']}](../src/content/techniques/{pid}.md) | {_fmt(i)} | {'; '.join(note)} |")
    lines += ["", "## Only in the game", "", "| Slug | ID | Name |", "|---|---|---|"]
    for s in game_only:
        lines.append(f"| `{s}` | {techs[s].get('tech_id')} | {po.get(s, '')} |")

    if before:
        lines += ["", "## Effects: old wiki fields vs game", "",
                  "The old User Condition / Target Condition lists compared with the game's `give` effects,"
                  " and the old Effects phrases, which the game's effects replaced.", ""]
        for pid, gs in sorted(matched.items()):
            b = before.get(pid)
            if b is None or not is_old(b):
                continue
            notes = old_vs_game(b, techs[gs], statuses)
            if any(not n.startswith("old effects text") for n in notes):
                lines.append(f"- **{pages[pid]['title']}** (`{gs}`): " + "; ".join(notes))

    lines += ["", "## Differences by technique", ""]
    for pid, gs, diffs in rows:
        lines += [f"### {pages[pid]['title']} (`{gs}`)", "", "| Field | Wiki | Game |", "|---|---|---|"]
        lines += [f"| {f} | {w} | {g} |" for f, w, g in diffs]
        lines.append("")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(rows)} of {len(matched)} techniques differ; written to {out}")
    return 0


TARGETS = (("own_monster", "User"), ("enemy_monster", "Target"), ("own_team", "User"), ("enemy_team", "Target"))


def title_case(s: str) -> str:
    return " ".join(w.capitalize() for w in s.replace("_", " ").split())


def add(game: Path) -> int:
    techs, po = load_game(game)
    have = {RENAMED.get(p.stem, p.stem) for p in TECH.glob("*.md")}
    made = []
    for gs, g in sorted(techs.items()):
        if gs in have:
            continue
        target = g.get("target") or {}
        fm: dict = {"title": po.get(gs) or title_case(gs)}
        if is_internal(g):
            fm["internal"] = True
        if g.get("tech_id"):
            fm["txmn_id"] = g["tech_id"]
        if po.get(f"{gs}_description"):
            fm["blurb"] = po[f"{gs}_description"]
        fm["completed"] = ["Complete"]
        fm["category"] = [title_case(g["range"])] if g.get("range") else []
        fm["sub_elements"] = [title_case(t) for t in g.get("types") or [] if t]
        fm["family"] = [title_case(g["category"])] if g.get("category") not in (None, NOTYPE) else []
        fm["speed"] = title_case(g.get("speed") or "normal")
        fm["accuracy"] = float(g.get("accuracy") or 0)
        fm["power"] = float(g.get("power") or 0)
        fm.update(game_fields(g))
        if g.get("healing_power"):
            fm["healing_power"] = float(g["healing_power"])
        fm["potency"] = float(g.get("potency") or 0)
        if g.get("recharge"):
            fm["recharge"] = int(g["recharge"])
        fm["animation_target"] = next((w for k, w in TARGETS if target.get(k)), None)
        fm["tags"] = [title_case(t) for t in g.get("tags") or [] if t != NOTYPE]
        fm = {k: v for k, v in fm.items() if v not in (None, [])}
        fm.setdefault("effects", [])
        write_page(TECH / f"{gs}.md", fm, "")
        made.append(gs + (" (internal)" if is_internal(g) else ""))
    print(f"made {len(made)} technique pages" + (": " + ", ".join(made) if made else ""))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["convert", "add", "report"])
    ap.add_argument("--game", type=Path, default=ROOT.parent / "Tuxemon", help="Tuxemon repository checkout")
    ap.add_argument("--out", type=Path, default=ROOT / "tools" / "technique-report.md")
    ap.add_argument("--before", type=Path, help="a copy of src/content/techniques from before `convert`")
    a = ap.parse_args()
    if a.command == "convert":
        return convert(a.game, a.before)
    if a.command == "add":
        return add(a.game)
    return report(a.game, a.out, a.before)


if __name__ == "__main__":
    sys.exit(main())
