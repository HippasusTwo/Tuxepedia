// The game's rules in plain words, for item and condition pages: effects, usage conditions
// ("Usable only if"), stat modifiers and capture device rules. Each line keeps the game's own form
// as its tooltip. All the wording is here: change a phrase in this file and every page follows.
// A rule this file has no words for is shown as the game writes it (describeEffect / describeCondition).
import type { Rule, LogicRule, EffectLinks } from './effects';
import { describeEffect, describeCondition } from './effects';
import { url } from './url';

type Link = { title: string; href: string } | undefined;
type StatModifiers = Record<string, { step?: number | null; value?: number | null; operation?: string | null }>;
/** On a page for several game items, what "{name}" stands for. */
export type Named = 'technique' | 'element' | undefined;

const esc = (s: unknown) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]!);
const a = (l: Link, fallback: string) => (l ? `<a href="${l.href}">${esc(l.title)}</a>` : esc(fallback));
const cap = (s: string) => s.replace(/_/g, ' ').replace(/^\w/, (c) => c.toUpperCase());
const STATS: Record<string, string> = { hp: 'HP', current_hp: 'HP', armour: 'Armour', dodge: 'Dodge', melee: 'Melee', ranged: 'Ranged', speed: 'Speed' };
const stat = (s: string) => STATS[s] ?? cap(s);
const pct = (x: string | number) => `${Math.round(Number(x) * 100)}%`;
const fraction = (d: string) => `1/${d}`;
const list = (xs: string[], or = 'or') => (xs.length < 2 ? xs.join('') : `${xs.slice(0, -1).join(', ')} ${or} ${xs.at(-1)}`);
const ranges = (s: string) => list(s.split(':').map(cap));
const times = (x: number | string) => `×${Number(x)}`;

/** A line: the words, the game's form as a tooltip, linked to its page when the words hold no other link. */
function line(words: string, raw: string, page: Link) {
  const body = page && !words.includes('<a ') ? `<a href="${page.href}">${words}</a>` : words;
  return `<span class="rule" title="${esc(raw)}">${body}</span>`;
}
const rawRule = (r: Rule | LogicRule) => [r.type, 'operator' in r ? r.operator : '', ...(r.parameters ?? [])].filter(Boolean).join(' ');

/** Stat modifiers as "Armour +2 stages", "Melee ×0.5". */
export function readStats(stats: StatModifiers = {}): string[] {
  return Object.entries(stats).map(([s, m]) => {
    if (m.step != null) return `${stat(s)} ${m.step > 0 ? '+' : ''}${m.step} stage${Math.abs(m.step) === 1 ? '' : 's'}`;
    if (m.value != null) {
      const op = m.operation ?? '+';
      return op === '*' ? `${stat(s)} ${times(m.value)}` : op === '/' ? `${stat(s)} ÷${m.value}`
        : `${stat(s)} ${op === '-' ? '−' : '+'}${m.value}`;
    }
    return stat(s);
  });
}

/** An effect in words, or undefined when this file has none for it. */
function effectWords(e: Rule, links: EffectLinks, stats: StatModifiers, named: Named): string | undefined {
  const p = e.parameters ?? [];
  const cond = (s: string) => a(links.condition(s), cap(s));
  const subject = (v: string, kind: 'technique' | 'element') =>
    v === '{name}' ? `the item's ${named ?? kind}` : kind === 'technique' ? a(links.technique(v), cap(v)) : cap(v);
  switch (e.type) {
    // Items
    case 'heal': {
      const n = Number(p[0]);
      if (p[1] === 'percentage') return n < 0 ? `Loses ${pct(-n)} of its max HP` : `Heals ${pct(n)} of its max HP`;
      return n < 0 ? `Loses ${-n} HP` : `Heals ${n} HP`;
    }
    case 'buff': return `${stat(p[0])} ${Number(p[1]) < 0 ? '−' : '+'}${pct(Math.abs(Number(p[1])))} for the battle`;
    case 'capture': return 'Tries to capture the monster';
    case 'capture_combined': {
      // Compares the elements of your monster in battle and the wild one (tuxemon/core/effects/capture_combined.py).
      const [same, other] = p[1] === 'xero' ? [p[2], p[3]] : [p[3], p[2]];
      return `Tries to capture the monster: capture chance ${times(same)} if it shares your monster's element, ${times(other)} if not`;
    }
    case 'park': return p[0] === 'capture' ? 'Tries to capture the monster in the park' : `In the park: ${cap(p[0] ?? '')}`;
    case 'die': return `Gives one of these at random: ${list((p[0] ?? '').split(':').map(cond))}`;
    case 'evolve': return 'Evolves the monster';
    case 'food_preference': return `Bond up if the monster's tastes match ${cap(p[0])} and ${cap(p[1])}, down if they're the opposite`;
    case 'gain_xp': return `+${Number(p[0]).toLocaleString('en')} XP`;
    case 'give_tp': return `+${p[1]} ${stat(p[0])} training points`;
    case 'learn_tm': return `Teaches ${subject(p[0], 'technique')}`;
    case 'switch_type': return `Changes the monster's element to ${p[0] === 'random' ? 'a random one' : subject(p[0], 'element')}`;
    case 'repellent': return `No wild encounters for ${Number(p[0])} steps`;
    case 'restore': return p[0] === 'positive' ? 'Removes its positive conditions' : p[0] === 'negative' ? 'Removes its negative conditions' : 'Removes all its conditions';
    case 'remove_entity': return 'Removes what you are facing';
    case 'teleport_item': return p[0] === 'center' ? 'Takes you back to where you last recovered' : `Takes you to ${esc(p[0])}`;
    case 'statchange': { const s = readStats(stats); return s.length ? s.join(', ') : undefined; }
    // Conditions
    case 'burnt': case 'poisoned': return `Takes damage: ${fraction(p[0])} of its max HP`;
    case 'wasting': return `Takes damage each turn: ${fraction(p[0])} of its max HP × turns so far`;
    case 'recover': return `Heals ${fraction(p[0])} of its max HP`;
    case 'harpooned': return `Takes ${fraction(p[0])} of its max HP in damage when swapped out`;
    case 'spiky': return `A monster swapped in takes damage: ${fraction(p[0])} of this one's max HP`;
    case 'prickly': return `Attackers using ${ranges(p[1])} techniques take ${fraction(p[0])} of its max HP in damage`;
    case 'feedback': case 'elemental_shield': return `Attackers using ${ranges(p[1])} techniques take ${fraction(p[0])} of its max HP in damage`;
    case 'grabbed': case 'stuck': return `Its ${ranges(p[1])} techniques have power and potency ÷${p[0]}`;
    case 'lifegift': return `Gains HP from the linked monster: ${fraction(p[0])} of that monster's HP`;
    case 'lifeleech': return `Loses HP to the linked monster: ${fraction(p[0])} of its HP`;
    case 'diehard': return `Can't fall below ${p[0]} HP, once`;
    case 'confused': return `${pct(p[0])} chance to use a random technique instead of its own`;
    case 'charmed': return `Its techniques against opponents can fail (${pct(p[0])} chance to resist)`;
    case 'flinching': return `${pct(p[0])} chance to miss its next turn`;
    case 'noddingoff': return `Asleep: ${pct(p[0])} chance each turn to stay asleep, five turns at most`;
    case 'wild': return `${pct(p[0])} chance each turn to skip its technique and take ${fraction(p[1])} of its max HP in damage`;
    case 'lockdown': return 'Items can\'t be used on it';
    case 'retaliate': return 'Adds the damage it takes to its next attack';
    case 'revenge': return 'Strikes back once with the damage it took, and heals by as much';
  }
  return undefined;
}

/** An effect as a line of HTML. */
export function readEffect(e: Rule, links: EffectLinks, stats: StatModifiers = {}, named?: Named): string {
  const words = effectWords(e, links, stats, named);
  const page = links.effect(e.type);
  if (words) return line(words, rawRule(e), page);
  // No words for it: its page's title, if it has one, or the game's form.
  return page && !(e.parameters ?? []).length ? line(esc(cap(page.title)), rawRule(e), page) : describeEffect(e, links, stats);
}

/** A usage condition in words. */
function conditionWords(c: LogicRule, links: EffectLinks, named: Named): string | undefined {
  const p = c.parameters ?? [];
  const not = c.operator === 'not';
  const yes = (pos: string, neg: string) => (not ? neg : pos);
  switch (c.type) {
    case 'wild_monster': return yes('Only on wild monsters', 'Not on wild monsters');
    case 'can_evolve': return yes('The monster can evolve now', "The monster can't evolve now");
    case 'has_evolution': return yes('The monster has an evolution ahead', 'The monster is fully evolved');
    case 'has_status': return yes('The monster has a condition', 'The monster has no condition');
    case 'status': {
      const l = links.condition(p[0]);
      const name = p[0] === 'faint' ? 'fainted' : a(l, cap(p[0]));
      return p[0] === 'faint' ? yes('The monster has fainted', "The monster hasn't fainted") : yes(`The monster is ${name}`, `The monster isn't ${name}`);
    }
    case 'has_tech': {
      const t = p[0] === '{name}' ? `the item's ${named ?? 'technique'}` : a(links.technique(p[0]), cap(p[0]));
      return yes(`The monster knows ${t}`, `The monster doesn't already know ${t}`);
    }
    case 'has_path': return yes('The monster evolves with this item', "The monster doesn't evolve with this item");
    case 'has_tp_room': return yes(`The monster can still gain ${stat(p[0])} training points`, `The monster can't gain more ${stat(p[0])} training points`);
    case 'current_hp': {
      const [op, v] = [p[0], Number(p[1])];
      const hp = v === 1 ? 'full' : v === 0 ? '0' : pct(v);
      const words = op === '<' ? `below ${hp}` : op === '>' ? `above ${hp}` : op === '<=' ? `at most ${hp}` : op === '>=' ? `at least ${hp}` : hp;
      return yes(`The monster's HP is ${words}`, `The monster's HP isn't ${words}`);
    }
    case 'facing_sprite': return yes(`You are facing a ${esc(cap(p[0]).toLowerCase())}`, `You aren't facing a ${esc(cap(p[0]).toLowerCase())}`);
    case 'facing_tile': return yes(`You are facing ${p[0] === 'surfable' ? 'water you can surf' : `a ${esc(cap(p[0]).toLowerCase())} tile`}`,
      `You aren't facing ${p[0] === 'surfable' ? 'water you can surf' : `a ${esc(cap(p[0]).toLowerCase())} tile`}`);
    case 'base': {
      const what: Record<string, [string, string]> = { tags: ['tag', 'tags'], types: ['element', 'elements'], shape: ['body shape', 'body shapes'],
        terrains: ['terrain', 'terrains'], species: ['species', 'species'] };
      const [one, many] = what[p[0]] ?? [cap(p[0] ?? ''), cap(p[0] ?? '')];
      if (p[1] === '{name}') return yes(`The monster is the item's ${one}`, `The monster isn't already the item's ${one}`);
      const opts = (p[1] ?? '').split(':');
      const wanted = opts.filter((o) => !o.startsWith('!')).map((o) => cap(o));
      const unwanted = opts.filter((o) => o.startsWith('!')).map((o) => cap(o.slice(1)));
      const all = ['true', '1', 'yes'].includes((p[2] ?? '').toLowerCase());
      const parts = [
        wanted.length ? (wanted.length === 1 ? `has the ${one} ${wanted[0]}` : `has ${all ? 'all of' : 'one of'} the ${many} ${list(wanted, all ? 'and' : 'or')}`) : '',
        unwanted.length ? (p[0] === 'species' && unwanted.join() === 'Threat' ? "isn't a threat" : `doesn't have the ${one} ${list(unwanted)}`) : '',
      ].filter(Boolean);
      const s = `The monster ${list(parts, 'and')}`;
      return not ? `Not if: ${s.charAt(0).toLowerCase()}${s.slice(1)}` : s;
    }
  }
  return undefined;
}

/** A usage condition as a line of HTML. */
export function readCondition(c: LogicRule, links: EffectLinks, named?: Named): string {
  const words = conditionWords(c, links, named);
  return words ? line(words, rawRule(c), links.usage(c.type)) : describeCondition(c, links);
}

/** A capture device's rules (the game's mods/capture_devices.yaml) in words, one line each. */
export function readCapture(d: Record<string, any> = {}): string[] {
  const out: [string, string][] = [];
  const raw = (...keys: string[]) => keys.filter((k) => k in d).map((k) => `${k}: ${JSON.stringify(d[k])}`).join('; ');
  if (d.specific_capdev_modifier != null) out.push([`Capture chance ${times(d.specific_capdev_modifier)}`, raw('specific_capdev_modifier')]);
  if (d.specific_element_modifiers) out.push([Object.entries(d.specific_element_modifiers).map(([e, m]) => `${times(m as number)} on ${cap(e)} monsters`).join(', ')
    + (d.fallback_element_malus != null ? `, ${times(d.fallback_element_malus)} on others` : ''), raw('specific_element_modifiers', 'fallback_element_malus')]);
  if (d.specific_gender_modifiers) out.push([Object.entries(d.specific_gender_modifiers).map(([g, m]) => `${times(m as number)} on ${g} monsters`).join(', ')
    + (d.fallback_gender_malus != null ? `, ${times(d.fallback_gender_malus)} on others` : ''), raw('specific_gender_modifiers', 'fallback_gender_malus')]);
  if (d.specific_variables_modifiers) {
    const when = (d.specific_variables_modifiers as { key: string; value: unknown }[]).map(({ key, value }) =>
      key === 'daytime' ? (String(value) === 'true' ? 'by day' : 'at night') : `when ${key} is ${value}`);
    const other = when.every((w) => w === 'by day') ? 'at night' : when.every((w) => w === 'at night') ? 'by day' : 'otherwise';
    out.push([`${times(d.fallback_variables_bonus ?? 1)} ${list(when, 'and')}, ${times(d.fallback_variables_malus ?? 1)} ${other}`,
      raw('specific_variables_modifiers', 'fallback_variables_bonus', 'fallback_variables_malus')]);
  }
  if (d.positive_modifier != null) out.push([`${times(d.positive_modifier)} on monsters with a positive condition`, raw('positive_modifier')]);
  if (d.negative_modifier != null) out.push([`${times(d.negative_modifier)} on monsters with a negative condition`, raw('negative_modifier')]);
  if (d.specific_status_modifiers) out.push([Object.entries(d.specific_status_modifiers).map(([s, m]) => `${times(m as number)} on ${cap(s)} monsters`).join(', '), raw('specific_status_modifiers')]);
  if (d.random_bounds) out.push([`Capture chance ${times(d.random_bounds[0])} to ${times(d.random_bounds[1])}, at random`, raw('random_bounds')]);
  for (const x of d.capdev_effects ?? []) {
    const attr = x.target_attribute === 'taste_warm' ? 'warm taste' : x.target_attribute === 'taste_cold' ? 'cold taste' : String(x.target_attribute).replace(/_/g, ' ');
    const w = x.operation === 'increment' ? `+${x.value}` : x.operation === 'decrement' ? `−${x.value}` : x.operation === 'multiply' ? times(x.value)
      : x.operation === 'divide' ? `÷${x.value}` : `becomes ${cap(String(x.value))}`;
    out.push([`The caught monster's ${attr} ${w}`, `capdev_effects: ${JSON.stringify(x)}`]);
  }
  if (d.capdev_persistent_on_failure) out.push(['Not used up when the capture fails', raw('capdev_persistent_on_failure')]);
  if (d.capdev_persistent_on_success) out.push(['Not used up when the capture succeeds', raw('capdev_persistent_on_success')]);
  return out.map(([w, r]) => line(w, r, undefined));
}

/** "Immune to" in words: the conditions, or all of them. */
export function readImmunity(statuses: string[], links: EffectLinks): string[] {
  return statuses.map((s) => (s === 'all' ? line('All conditions', 'immunity_to_status: all', { title: 'Conditions', href: url('/conditions/') })
    : line(a(links.condition(s), cap(s)), `immunity_to_status: ${s}`, undefined)));
}
