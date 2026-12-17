#!/usr/bin/env python3
"""Bring the game's effects into the wiki: effect pages, and the effects of items and conditions.

    python3 tools/import_effects.py PATH/TO/tuxemon        (a checkout of the game)
    python3 tools/import_effects.py PATH/TO/tuxemon --dry-run

Safe to run again whenever the game changes. What it does:

- Effect pages (src/content/effects/): one for each effect that a game technique or item uses
  (tuxemon/core/effects/<file>.py, by its `name`). A new page gets the effect's title and the
  description from the game's code, under "## In the game's code", with a credit line. A page that
  already has that section keeps it as it is (people may have corrected it); one without it gets it
  added after its own text. Effects without a description in the code get a title only.
- Conditions (src/content/conditions/): each game status's effects and stat_modifiers, as the game
  stores them. An effect that only conditions use (burnt, charging, noddingoff...) has no page of
  its own: its description from the code goes on the page of the condition that uses it.
- Items (src/content/items/): each item's effects, stat_modifiers, conditions (when it can be used,
  e.g. wild_monster is) and immunity_to_status (the conditions a held item protects from), as the
  game stores them, and for a capture device its
  entry in the game's mods/capture_devices.yaml (capture_device: modifiers, random bounds...).
  A page that stands for several game items (Element Berry, Technical Manual) gets their shared
  effects and conditions, with the element or technique that differs written as {name}, as in
  variant_name; a condition only some of them have (the tags a TM needs) goes on their variants.
  Items the game doesn't have keep the old wiki's effect phrases under other_fields.

- Usage conditions (src/content/usage_conditions/): one for each of the game's condition types
  (tuxemon/core/conditions) that a technique or item uses, the rules for when it can be used
  (base, has_tech, wild_monster...), with the description from the game's code as for effects.

Effects and condition types nothing in the game's data uses yet are reported, not given pages.
"""
import argparse
import re
import sys
import textwrap
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "src/content"
EFFECTS, CONDITIONS, ITEMS = CONTENT / "effects", CONTENT / "conditions", CONTENT / "items"
USAGE = CONTENT / "usage_conditions"
HEADING = "## In the game's code"

# Game status slugs whose condition page isn't the slug with its underscores removed (as src/lib/effects.ts).
STATUS_ALIASES = {"poison": "poisoned", "recover": "recovering", "spyderbite": "spyder_bite"}
# Page titles that plain title case gets wrong.
TITLES = {"learn_tm": "Learn TM", "learn_mm": "Learn MM", "give_tp": "Give TP", "gain_xp": "Gain XP",
          "current_hp": "Current HP", "has_tp_room": "Has TP Room"}
# Front matter keys that stay at the end of a page, after the game's fields.
TAIL = ("sources", "source_explanation", "translations", "contributors", "anonymous_edits", "wiki_title",
        "needs_fixing", "other_fields")


def slugify(s: str) -> str:
    return re.sub(r"[\s_/-]+", "_", re.sub(r"[^\w\s/-]", "", str(s).strip().lower())).strip("_")


def read_page(path: Path):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", path.read_text(encoding="utf-8"), re.S)
    if not m:
        raise ValueError(f"{path}: no front matter")
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


def page_text(fm: dict, body: str) -> str:
    return "---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=1000) + "---\n" + body


def put(fm: dict, key: str, value) -> dict:
    """fm with key set (or removed when empty), placed before the page's closing fields."""
    out = {k: v for k, v in fm.items() if k != key}
    if value in (None, [], {}):
        return out
    keys = list(out)
    at = next((i for i, k in enumerate(keys) if k in TAIL), len(keys))
    items = list(out.items())
    items.insert(at, (key, value))
    return dict(items)


def rules(effects) -> list:
    """Effects (or conditions) as the wiki stores them: {type, parameters} with the parameters as
    text, and a condition's operator (is / not)."""
    out = []
    for e in effects or []:
        r = {"type": e["type"]}
        if e.get("parameters"):
            r["parameters"] = [str(p) for p in e["parameters"]]
        if e.get("operator"):
            r["operator"] = e["operator"]
        out.append(r)
    return out


def named(rs: list, key: str) -> list:
    """Rules of one of a family's game items, with the element or technique that names it as {name}."""
    return [{a: (["{name}" if p == key else p for p in b] if a == "parameters" else b) for a, b in r.items()} for r in rs]


# ------------------------------------------------------------------ the game's code
def docstring_markdown(doc: str) -> str:
    """A game effect's docstring (reStructuredText) as the wiki's Markdown, without its examples."""
    lines = textwrap.dedent(doc).strip("\n").splitlines()
    cut = next((i for i, l in enumerate(lines) if re.match(r"\s*(\*\*Examples?\*\*|\.\. code-block)", l)), len(lines))
    out, nested = [], None            # nested: (old indent, new indent) of the nested bullet being copied
    for line in lines[:cut]:
        line = re.sub(r"``([^`]+)``", r"`\1`", line.rstrip())
        indent = len(line) - len(line.lstrip())
        in_list = any(l.strip() for l in out) and next(l for l in reversed(out) if l.strip()).lstrip().startswith("- ")
        if line.lstrip().startswith("- ") and indent >= 2 and not (in_list or nested) and not (out and out[-1].strip()):
            line = line.lstrip()                                  # an indented list of its own: not a code block
        elif line.lstrip().startswith("- ") and indent >= 2:      # a nested bullet: Markdown wants four spaces
            nested = (indent, indent * 2)
            line = " " * nested[1] + line.lstrip()
        elif nested and line.strip() and indent > nested[0]:      # its continuation lines
            line = " " * (nested[1] + 2) + line.lstrip()
        elif line.strip():
            nested = None
        # A list straight after a heading line ("**Supported Stats**") needs a blank line in Markdown.
        if line.startswith("- ") and out and out[-1].strip() and not out[-1].lstrip().startswith("- ") \
                and not out[-1].startswith(" "):
            out.append("")
        out.append(line)
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()
    return text


def code_section(name: str, effect: dict) -> str:
    return (f"{HEADING}\n\n{docstring_markdown(effect['doc'])}\n\n"
            f"*From the [Tuxemon](https://github.com/Tuxemon/Tuxemon) source code, "
            f"`{effect['path']}` (GPL-3.0).*\n")


def has_code_section(body: str, effect: dict) -> bool:
    return f"{effect['path']}`" in body


def with_section(body: str, section: str) -> str:
    body = body.rstrip("\n")
    return (body + "\n\n" if body.strip() else "\n") + section


def game_effects(game: Path, folder: str = "effects") -> dict:
    """Effect (or condition type) name -> {path, doc} from tuxemon/core/<folder>."""
    out = {}
    for f in sorted((game / "tuxemon/core" / folder).glob("*.py")):
        text = f.read_text(encoding="utf-8")
        for m in re.finditer(r'^class \w+\([^)]*\):\n(?:\s*"""(.*?)"""\n)?(.*?)^\s+name\s*=\s*"(\w+)"', text, re.S | re.M):
            out[m.group(3)] = {"path": f"tuxemon/core/{folder}/{f.name}", "doc": m.group(1)}
    return out


def game_db(game: Path, kind: str) -> dict:
    out = {}
    for f in sorted((game / "mods/tuxemon/db" / kind).glob("*.yaml")):
        d = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        if isinstance(d, dict) and d.get("slug"):
            out[d["slug"]] = d
    return out


def game_names(game: Path) -> dict:
    po = (game / "mods/tuxemon/l18n/en_US/LC_MESSAGES/base.po").read_text(encoding="utf-8")
    return dict(re.findall(r'msgid "((?:[^"\\]|\\.)*)"\nmsgstr "((?:[^"\\]|\\.)*)"', po))


# ------------------------------------------------------------------ run
class Run:
    def __init__(self, dry: bool):
        self.dry, self.changed, self.notes = dry, [], []

    def save(self, path: Path, fm0: dict, body0: str, fm: dict, body: str):
        """Write a page only if its data or text changed (not just how YAML quotes it)."""
        if fm != fm0 or body != body0:
            self.write(path, page_text(fm, body))

    def write(self, path: Path, text: str):
        if path.exists() and path.read_text(encoding="utf-8") == text:
            return
        self.changed.append(path.relative_to(ROOT))
        if not self.dry:
            path.write_text(text, encoding="utf-8", newline="\n")


def effect_pages(run: Run, effects: dict, used: set, folder: Path = EFFECTS, what: str = "effect"):
    folder.mkdir(exist_ok=True)
    for name in sorted(used):
        e = effects.get(name)
        if not e:
            run.notes.append(f"{what} {name}: used by the game's data but not in the game's code")
            continue
        path = folder / f"{name}.md"
        if path.exists():
            fm, body = read_page(path)
            if e["doc"] and not has_code_section(body, e) and HEADING not in body:
                run.save(path, fm, body, fm, with_section(body, code_section(name, e)))
        else:
            title = TITLES.get(name, name.replace("_", " ").title())
            run.write(path, page_text({"title": title}, "\n" + code_section(name, e) if e["doc"] else ""))
            if not e["doc"]:
                run.notes.append(f"{what} {name}: no description in the game's code, page has a title only")


def condition_pages(run: Run, effects: dict, statuses: dict, page_effects: set):
    ids = {p.stem for p in CONDITIONS.glob("*.md")}
    bare = {i.replace("_", ""): i for i in ids}
    for slug, s in statuses.items():
        cid = STATUS_ALIASES.get(slug) or bare.get(slug)
        if not cid:
            if s.get("effects"):
                run.notes.append(f"condition {slug}: no wiki page")
            continue
        path = CONDITIONS / f"{cid}.md"
        fm0, body0 = fm, body = read_page(path)
        fm = put(fm, "effects", rules(s.get("effects")))
        fm = put(fm, "stat_modifiers", s.get("stat_modifiers") or {})
        for e in s.get("effects") or []:
            eff = effects.get(e["type"])
            if e["type"] in page_effects or not eff or not eff["doc"] or has_code_section(body, eff):
                continue
            body = with_section(body, code_section(e["type"], eff))
        run.save(path, fm0, body0, fm, body)


def capture_devices(game: Path) -> dict:
    """Item slug -> its capture rules (mods/capture_devices.yaml), without unset values."""
    path = game / "mods/capture_devices.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8")) if path.exists() else {}
    return {k: {a: b for a, b in (v or {}).items() if b is not None}
            for k, v in ((data or {}).get("items") or {}).items() if k != "example"}


def item_pages(run: Run, items: dict, names: dict, capdev: dict):
    pages = {p.stem: read_page(p) for p in sorted(ITEMS.glob("*.md"))}
    by_title = {slugify(fm.get("title", "")): k for k, (fm, _) in pages.items()}
    # Game items a family page stands for, with the element or technique that names each one.
    variant_of = {}
    for k, (fm, _) in pages.items():
        for v in fm.get("variants") or []:
            key = v.get("element") or v.get("technique")
            name = v.get("name") or (fm.get("variant_name") or "").replace("{name}", names.get(key or "", key or ""))
            variant_of[slugify(name)] = (k, key)
    members: dict[str, list] = {}
    for slug, g in items.items():
        name = slugify(names.get(slug, slug))
        if slug in pages:
            members.setdefault(slug, []).append((g, None))
        elif name in variant_of:
            k, key = variant_of[name]
            members.setdefault(k, []).append((g, key))
        elif name in by_title:
            members.setdefault(by_title[name], []).append((g, None))
        else:
            run.notes.append(f"item {slug} ({names.get(slug, slug)}): no wiki page")
    for k, (fm, body) in pages.items():
        old = [e for e in fm.get("effects") or [] if isinstance(e, str)]
        if k not in members:
            if old:                       # not in the game: keep the old wiki's phrases
                other = dict(fm.get("other_fields") or {})
                other["Effects"] = ", ".join(old)
                run.save(ITEMS / f"{k}.md", fm, body, put(put(fm, "effects", []), "other_fields", other), body)
            continue
        found = []
        for g, key in members[k]:
            rs, cs = rules(g.get("effects")), rules(g.get("conditions"))
            if key:
                rs, cs = named(rs, key), named(cs, key)
            found.append((rs, g.get("stat_modifiers") or {}, list(g.get("immunity_to_status") or []),
                          capdev.get(g["slug"]) or {}, cs))
        # Conditions all of a family's items share go on the page, the rest on each one's variant.
        shared = [c for c in found[0][4] if all(c in f[4] for f in found)]
        extra = {key: [c for c in f[4] if c not in shared] for (g, key), f in zip(members[k], found)}
        found = [f[:4] + (shared,) for f in found]
        if any(f != found[0] for f in found) or (any(extra.values()) and None in extra):
            run.notes.append(f"item page {k}: its game items have different effects, left as it is")
            continue
        variants = []
        for v in fm.get("variants") or []:
            key = v.get("element") or v.get("technique")
            v = {a: b for a, b in v.items() if a != "conditions"}
            if extra.get(key):
                v["conditions"] = extra[key]
            variants.append(v)
        if old:
            run.notes.append(f"item {k}: old effects {old} replaced by the game's")
        new = put(fm, "effects", found[0][0])
        new = put(new, "stat_modifiers", found[0][1])
        new = put(new, "immunity_to_status", found[0][2])
        new = put(new, "capture_device", found[0][3])
        new = put(new, "conditions", found[0][4])
        if variants:
            new = {a: (variants if a == "variants" else b) for a, b in new.items()}
        run.save(ITEMS / f"{k}.md", fm, body, new, body)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("game", type=Path, help="a checkout of the Tuxemon repository")
    ap.add_argument("--dry-run", action="store_true", help="report what would change, write nothing")
    a = ap.parse_args()
    if not (a.game / "tuxemon/core/effects").is_dir():
        sys.exit(f"no game code at {a.game / 'tuxemon/core/effects'}")
    effects = game_effects(a.game)
    techniques, items, statuses = (game_db(a.game, k) for k in ("technique", "item", "status"))
    uses = lambda db: {e["type"] for d in db.values() for e in d.get("effects") or []}
    page_effects = uses(techniques) | uses(items)

    run = Run(a.dry_run)
    effect_pages(run, effects, page_effects)
    condition_pages(run, effects, statuses, page_effects)
    item_pages(run, items, game_names(a.game), capture_devices(a.game))
    kinds = game_effects(a.game, "conditions")
    used_kinds = {c["type"] for db in (techniques, items) for d in db.values() for c in d.get("conditions") or []}
    effect_pages(run, kinds, used_kinds, USAGE, "condition type")
    unused = sorted(set(effects) - page_effects - uses(statuses))
    if unused:
        run.notes.append("effects nothing in the game's data uses (no page): " + ", ".join(unused))
    if set(kinds) - used_kinds:
        run.notes.append("condition types nothing in the game's data uses (no page): " + ", ".join(sorted(set(kinds) - used_kinds)))

    for p in run.changed:
        print(("would change " if a.dry_run else "changed ") + str(p))
    for n in run.notes:
        print("note: " + n)
    print(f"{len(run.changed)} page(s) {'to change' if a.dry_run else 'changed'}")


if __name__ == "__main__":
    main()
