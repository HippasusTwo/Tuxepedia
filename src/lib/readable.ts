// The game's rules in plain words, for technique, item and condition pages: effects, usage conditions
// ("Usable only if"), stat modifiers and capture device rules. Each line keeps the game's own form
// as its tooltip. All the wording is here: change a phrase in this file and every page follows.
// A rule this file has no words for is shown as the game writes it (describeEffect / describeCondition).
import type { Rule, LogicRule, EffectLinks } from './effects';
import { describeEffect, describeCondition } from './effects';
import { url } from './url';

type Link = { title: string; href: string } | undefined;
type StatModifiers = Record<string, { step?: number | null; value?: number | null; operation?: string | null }>;
/** A technique's numbers that its effect lines show: power, potency, healing power. */
export type TechNumbers = { power?: number | null; potency?: number | null; healing_power?: number | null };
/** Effects whose line shows the technique's power or potency (so the infobox needn't). */
export const SHOWS_POWER = new Set(['damage', 'splash', 'money', 'multiattack']);
export const SHOWS_POTENCY = new Set(['give', 'remove', 'statchange']);
/** On a page for several game items, what "{name}" stands for. */
export type Named = 'technique' | 'element' | 'stat' | undefined;

const esc = (s: unknown) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]!);
const a = (l: Link, fallback: string) => (l ? `<a href="${l.href}">${esc(l.title)}</a>` : esc(fallback));
const cap = (s: string) => s.replace(/_/g, ' ').replace(/^\w/, (c) => c.toUpperCase());
const STATS: Record<string, string> = { hp: 'HP', current_hp: 'HP', armour: 'Armour', dodge: 'Dodge', melee: 'Melee', ranged: 'Ranged', speed: 'Speed' };
const stat = (s: string) => (s === '{name}' ? "The item's stat" : STATS[s] ?? cap(s));
const pct = (x: string | number) => `${Math.round(Number(x) * 100)}%`;
const fraction = (d: string) => `1/${d}`;
const list = (xs: string[], or = 'or') => (xs.length < 2 ? xs.join('') : `${xs.slice(0, -1).join(', ')} ${or} ${xs.at(-1)}`);
const ranges = (s: string) => list(s.split(':').map(cap));
const times = (x: number | string) => `×${Number(x)}`;
const turns = (n: string | number) => `${Number(n)} turn${Number(n) === 1 ? '' : 's'}`;
const hour = (h: string) => `${String(Number(h)).padStart(2, '0')}:00`;

// Who a technique's effect reaches (its "objectives", joined by ":").
const WHO: Record<string, string> = { own_monster: 'the user', enemy_monster: 'the target', own_team: "the user's team",
  enemy_team: "the target's team", own_trainer: "the user's party", enemy_trainer: "the target's party" };
const who = (objectives?: string, fallback = 'its targets') => (objectives ? list(objectives.split(':').map((o) => WHO[o] ?? cap(o)), 'and') : fallback);
const Who = (objectives?: string, fallback?: string) => cap(who(objectives, fallback));

/** A technique's Target field in words. */
export const readTarget = (target: string) => line(Who(target), target, undefined);

/** A line: the words, the game's form as a tooltip, linked to its page when the words hold no other link. */
function line(words: string, raw: string, page: Link) {
  const body = page && !words.includes('<a ') ? `<a href="${page.href}">${words}</a>` : words;
  return `<span class="rule" title="${esc(raw)}">${body}</span>`;
}
const rawRule = (r: Rule | LogicRule) => [r.type, 'operator' in r ? r.operator : '', ...(r.parameters ?? [])].filter(Boolean).join(' ');

/** Stat modifiers as "Armour +2 stages", "Melee ×0.5". */
export function readStats(stats: StatModifiers = {}): string[] {
  return Object.entries(stats).map(([s, m]) => {
    if (m.step != null) return `${stat(s)} ${m.step > 0 ? '+' : '−'}${Math.abs(m.step)} stage${Math.abs(m.step) === 1 ? '' : 's'}`;
    if (m.value != null) {
      const op = m.operation ?? '+';
      return op === '*' ? `${stat(s)} ${times(m.value)}` : op === '/' ? `${stat(s)} ÷${m.value}`
        : `${stat(s)} ${op === '-' ? '−' : '+'}${m.value}`;
    }
    return stat(s);
  });
}

/** An effect in words, or undefined when this file has none for it. */
function effectWords(e: Rule, links: EffectLinks, stats: StatModifiers, named: Named, tech: TechNumbers): string | undefined {
  const p = e.parameters ?? [];
  const num = (x: number) => String(Math.round(x * 100) / 100);
  const power = tech.power != null ? ` (Power ${num(tech.power)})` : '';
  const heal = tech.healing_power != null ? ` (Healing Power ${num(tech.healing_power)})` : '';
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
    case 'give_tp': return p[0] === '{name}' ? `+${p[1]} training points in the item's stat` : `+${p[1]} ${stat(p[0])} training points`;
    case 'learn_tm': return `Teaches ${subject(p[0], 'technique')}`;
    case 'learn_mm': return `Teaches a random ${p[0] === '{name}' ? "technique of the item's element" : `${cap(p[0])} technique`} the monster doesn't know`;
    case 'bond': {
      const n = Number(p[0]);
      const amount = String(p[0]).includes('.') ? pct(Math.abs(n)) + ' of its bond' : String(Math.abs(n));
      return n < 0 ? `Bond −${amount}` : `Bond +${amount}`;
    }
    case 'switch_type': return `Changes the monster's element to ${p[0] === 'random' ? 'a random one' : subject(p[0], 'element')}`;
    case 'repellent': return `No wild encounters for ${Number(p[0])} steps`;
    case 'restore': return p[0] === 'positive' ? 'Removes its positive conditions' : p[0] === 'negative' ? 'Removes its negative conditions' : 'Removes all its conditions';
    case 'remove_entity': return 'Removes what you are facing';
    case 'teleport_item': return p[0] === 'center' ? 'Takes you back to where you last recovered' : `Takes you to ${esc(p[0])}`;
    case 'statchange': {
      const s = readStats(stats);
      return !s.length ? undefined : p[0] ? `${Who(p[0])}: ${s.join(', ')}` : s.join(', ');
    }
    // Techniques
    case 'damage': return tech.power != null ? `Damage${power}` : 'Deals damage';
    case 'give': return `Gives ${cond(p[0])} to ${who(p[1], 'the target')}`;
    case 'remove': {
      const what = p[0] === 'all' ? 'all conditions' : p[0] === 'positive' ? 'positive conditions' : p[0] === 'negative' ? 'negative conditions' : cond(p[0]);
      return `Removes ${what} from ${who(p[1], 'the target')}`;
    }
    case 'transfer': return p[1] === 'target_to_user' ? `Moves ${cond(p[0])} from the target to the user` : `Moves ${cond(p[0])} from the user to the target`;
    case 'plague': return `Infects the target with ${cond(p[0])}`;
    case 'healing': return heal ? `Heals ${who(p[0])}${heal}` : `Heals ${who(p[0])} by its healing power`;
    case 'prop_damage': return `Damages ${who(p[0], 'the target')}: ${pct(p[1])} of their max HP`;
    case 'prop_healing': return `Heals ${who(p[0], 'the user')}: ${pct(p[1])} of the user's max HP`;
    case 'photogenesis': return `Heals the user outdoors from ${hour(p[0])} to ${hour(p[2])}, most at ${hour(p[1])}${heal}`;
    case 'life_share': {
      const avg = p[1] === 'weighted' ? 'weighted average' : p[1] === 'geometric' ? 'geometric mean' : 'average';
      return p[0] === 'target_to_user' ? `Shares the target's HP with the user (${avg})` : `Shares the user's HP with the target (${avg})`;
    }
    case 'life_swap': return "Swaps the user's and the target's HP";
    case 'sacrifice': return Number(p[0]) === 1 ? 'The user faints, dealing its HP as damage'
      : `The user faints, dealing ${pct(p[0])} of its HP as damage`;
    case 'money': return `Earns money equal to its damage${power}; on a miss the user takes the damage`;
    case 'multiattack': return `Can hit up to ${Number(p[0])} times in a turn${power}`;
    case 'splash': return tech.power != null ? `Splash${power}: Power ${num(tech.power / Number(p[0]))} on a miss` : `Damage ÷${p[0]} on a miss`;
    case 'foresight': return `Used again after ${turns(p[0])}`;
    case 'disappear': return `Leaves the battle, then comes back with ${a(links.technique(p[0]), cap(p[0]))}`;
    case 'appear': return 'Comes back into battle';
    case 'move_type': return p[0] === 'enemy_monster' ? "Takes on the target's element" : "Takes on the user's element";
    case 'switch': return `Changes the element of ${who(p[0], 'the target')} to ${p[1] === 'random' ? 'a random one' : cap(p[1])}`;
    case 'reverse': return `Returns ${who(p[0], 'the target')} to their own element`;
    case 'cooldown_modifier': {
      const vals = list((p[3] ?? '').split(':').map(cap));
      const which = p[2] === 'types' ? `${vals} techniques` : p[2] === 'sort' ? `techniques that aren't ${vals} techniques` : `techniques that aren't ${vals}`;
      const n = Number(p[1]);
      return `${cap(who(p[0], 'the target'))}'s ${which}: ${n ? `can't be used for ${turns(n)}` : 'ready to use again'}`;
    }
    case 'swap': return 'Swaps the user for another monster';
    case 'run': return 'Tries to flee the battle';
    case 'forfeit': return 'Gives up the battle';
    case 'scope': return "Shows the target's stats";
    case 'empty': return 'Shows its animation only';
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
export function readEffect(e: Rule, links: EffectLinks, stats: StatModifiers = {}, named?: Named, tech: TechNumbers = {}): string {
  const words = effectWords(e, links, stats, named, tech);
  const page = links.effect(e.type);
  // A technique's give, remove and statchange effects happen only as often as its potency says.
  const chance = SHOWS_POTENCY.has(e.type) && tech.potency != null && tech.potency < 1 ? `${pct(tech.potency)} chance: ` : '';
  if (words) return chance + line(words, rawRule(e), page);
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
      return p[0] === 'faint' ? yes('The monster has fainted', "The monster hasn't fainted") : yes(`Only while ${name}`, `Not while ${name}`);
    }
    case 'has_tech': {
      const t = p[0] === '{name}' ? `the item's ${named ?? 'technique'}` : a(links.technique(p[0]), cap(p[0]));
      return yes(`The monster knows ${t}`, `The monster doesn't already know ${t}`);
    }
    case 'has_path': return yes('The monster evolves with this item', "The monster doesn't evolve with this item");
    case 'has_tp_room': {
      const s = p[0] === '{name}' ? " in the item's stat" : '';
      const t = s ? '' : `${stat(p[0])} `;
      return yes(`The monster can still gain ${t}training points${s}`, `The monster can't gain more ${t}training points${s}`);
    }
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
        unwanted.length ? (p[0] === 'species' && unwanted.join() === 'Threat' ? "isn't a Threat" : `doesn't have the ${one} ${list(unwanted)}`) : '',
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

// ---- Game tables (tastes, weather, encounters, shops) ----

/** A taste's or weather's modifier, e.g. "Speed ×0.9". */
export function readModifier(m: Record<string, any>): string {
  const vals = (m.values ?? []).map((v: string) => (m.attribute === 'stat' ? stat(v) : cap(v)));
  const what = m.attribute === 'stat' || m.attribute === 'type' ? list(vals, 'and') : `${cap(m.attribute ?? '')} ${list(vals, 'and')}`.trim();
  return `${what} ${times(m.multiplier ?? 1)}`;
}

/** When an encounter or a shop's entry applies (its game variables), or '' for always. */
export function readWhen(vars?: { key: string; value: string }[] | null): string {
  return (vars ?? []).map(({ key, value }) =>
    key === 'daytime' ? (value === 'true' ? 'By day' : 'At night')
      : key === 'stage_of_day' ? cap(value)
      : `${cap(key)}: ${cap(value)}`).join(', ');
}

/** A sun or moon for when an entry shows up ('' at any time), with readWhen's words as its
 *  tooltip. A condition that isn't the time of day stays as words. */
export function whenMark(vars?: { key: string; value: string }[] | null): { mark: string; title: string } {
  const stage: Record<string, string> = { dawn: '🌅', morning: '☀️', afternoon: '☀️', dusk: '🌇', night: '🌙' };
  const mark = (vars ?? []).map(({ key, value }) =>
    key === 'daytime' ? (value === 'true' ? '☀️' : '🌙')
      : key === 'stage_of_day' ? (stage[value] ?? cap(value))
      : `${cap(key)}: ${cap(value)}`).join(' ');
  return { mark, title: readWhen(vars) };
}

/** A level range, "2–4" (or "5"). */
export const readLevels = (r: number[] = []) => (r.length > 1 && r[0] !== r[1] ? `${r[0]}–${r[1]}` : String(r[0] ?? ''));

/** A chance, "25%". */
export const readChance = (x: number) => pct(x);

/** Labels for the game's taste types, temperatures and so on. */
export const readWord = (s?: string | null) => (s ? cap(s) : '');
