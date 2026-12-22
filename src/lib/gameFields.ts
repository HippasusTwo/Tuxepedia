// The gameplay fields copied from the game by tools/import_game_fields.py, as rows for a page's
// stats box: [label, value in plain words]. Fields a page doesn't have are left out.
// The game's meanings are in its tuxemon/db.py and tuxemon/combat/experience_strategies.py.
type Any = any; // eslint-disable-line @typescript-eslint/no-explicit-any
type Rec = Record<string, Any>;

const words = (s: string) => String(s).replace(/_/g, ' ').replace(/^\w/, (c) => c.toUpperCase());
const titled = (s: string) => String(s).split(/[_\s]+/).map((w) => w.charAt(0).toUpperCase() + w.slice(1)).join(' ');
const num = (n: number) => String(Math.round(n * 1000) / 1000);
const times = (n: number) => `×${num(n)}`;
const pct = (n: number) => `${num(n * 100)}%`;
const list = (xs: string[]) => (xs.length < 2 ? xs.join('') : `${xs.slice(0, -1).join(', ')} and ${xs[xs.length - 1]}`);
const plural = (n: number, one: string, many = `${one}s`) => `${num(n)} ${n === 1 ? one : many}`;

// What each value means, where the game's word alone doesn't say.
const SORTS: Record<string, Record<string, string | null>> = {
  techniques: { damage: 'Battle technique', meta: 'Used by the game itself (not learned by monsters)' },
  items: { potion: 'Potion', utility: 'Utility', quest: 'Quest item' },
  conditions: { meta: null },   // every condition is "meta": nothing to show
};
/** A technique's `sort` in words, as its page shows it. */
export const techniqueKind = (sort: string) => SORTS.techniques[sort] ?? words(sort);
const REWARDS: Record<string, string> = {
  default: 'Battle experience split evenly between the monsters that fought',
  xp_equal: 'Battle experience shared by how many hits each monster landed',
  xp_feeder: 'The holder gets half the battle experience; the other monsters that fought share the rest',
  xp_transmitter: 'Half the battle experience goes to the monsters that fought, half to the rest of the team',
  xp_overkill: 'A 25% experience bonus for the monster that lands the final blow',
  xp_damage_prop: 'Battle experience shared by how much damage each monster did',
  xp_bond: 'More battle experience the stronger the monster\'s bond (up to double)',
  xp_stage: 'More battle experience for defeating later-stage monsters',
  xp_survivor: 'Battle experience shared by the monsters still standing at the end',
};
const STEP_EFFECTS: Record<string, (v: number) => string> = {
  none: () => '',
  flat_damage: (v) => `loses ${plural(v, 'HP', 'HP')}`,
  percent_max_hp_damage: (v) => `loses ${num(v)}% of its maximum HP`,
  percent_current_hp_damage: (v) => `loses ${num(v)}% of its current HP`,
  percent_max_hp_heal: (v) => `heals ${num(v)}% of its maximum HP`,
  percent_current_hp_heal: (v) => `heals ${num(v)}% of its current HP`,
};
// Behaviours: [shown when true, shown when false]. The show_dialog_* switches only decide
// whether a message pops up, so they aren't shown.
const BEHAVIORS: Record<string, [string, string]> = {
  consumable: ['Used up when used', 'Not used up when used'],
  throwable: ['Thrown', 'Not thrown'],
  holdable: ['Can be held by a monster', 'Can\'t be held'],
  resellable: ['Can be sold', 'Can\'t be sold'],
  visible: ['Shown in the bag', 'Hidden from the bag'],
  requires_monster_menu: ['Used on a monster chosen from the team', 'Used without choosing a monster'],
  repairable: ['Can be repaired', 'Can\'t be repaired'],
  craftable: ['Can be crafted', 'Can\'t be crafted'],
  destroy_on_break: ['Gone from the bag when it breaks', 'Stays in the bag when it breaks'],
  wear_on_use: ['Wears out with use', 'Doesn\'t wear out with use'],
  block_evolution: ['Stops the holder evolving', 'Doesn\'t stop the holder evolving'],
  persists_after_combat: ['Lasts after the battle', 'Ends with the battle'],
  is_field_tech: ['Can be used outside battle', 'Battle only'],
  bypasses_selection: ['Used on the user\'s own monster without choosing a target', 'Needs a target'],
};
const QUIET = new Set(['show_dialog_on_success', 'show_dialog_on_failure']);
const MENUS: Record<string, string> = { phone: 'The Nu Phone', world: 'The main menu' };

export function sexRatio(v: Record<string, number>): string {
  const entries = Object.entries(v).filter(([, n]) => n > 0);
  const total = entries.reduce((a, [, n]) => a + n, 0) || 1;
  if (entries.length === 1) return `Always ${entries[0][0]}`;
  return entries.map(([k, n]) => `${words(k)} ${pct(n / total)}`).join(', ');
}

// A modifier: an attribute (usually the monster's element type), the values it applies to,
// and a multiplier. On a condition, the multiplier scales the condition's effect on monsters
// of those types: ×0 means they're immune.
function modifier(m: Rec): string {
  const values = (m.values ?? []).map(titled);
  const who = m.attribute === 'type' ? `${list(values)} types` : `${words(m.attribute ?? '')} ${list(values)}`.trim();
  const how = m.multiplier === 0 ? 'immune' : m.multiplier != null ? times(m.multiplier) : '';
  return `${who}: ${how}${m.source ? ` (${m.source})` : ''}`;
}

function behaviors(b: Rec): string {
  return Object.entries(b).filter(([k]) => !QUIET.has(k))
    .map(([k, v]) => (k in BEHAVIORS && typeof v === 'boolean' ? BEHAVIORS[k][v ? 0 : 1] : `${words(k)}: ${String(v)}`))
    .join('; ');
}

function resistances(v: Record<string, number>): string {
  return Object.entries(v).map(([el, n]) => `${titled(el)} damage ${times(n)}${n < 1 ? ' (resists)' : n > 1 ? ' (weak)' : ''}`).join(', ');
}

type Field = { label: string; show: (v: Any, data: Rec, kind: string) => string | null | undefined };
// In the order they're shown. step_effect_type and step_effect_value are shown with step_interval.
const FIELDS: Record<string, Field> = {
  gender_weights: { label: 'Sex ratio', show: sexRatio },
  randomly: { label: 'Can be a random monster', show: (v) => (v ? 'Yes' : 'No (left out when the game picks a monster at random)') },
  max_moves: { label: 'Most techniques it can know', show: num },
  flairs: { label: 'Flairs', show: (v: string[]) => v.map(titled).join(', ') },
  sort: { label: 'Kind', show: (v, _d, kind) => (SORTS[kind] && v in SORTS[kind] ? SORTS[kind][v] : words(v)) },
  rarity: { label: 'Rarity', show: words },
  duration: { label: 'Lasts', show: (v) => plural(v, 'turn') },
  max_stacks: { label: 'Stacks up to', show: (v) => plural(v, 'time') },
  step_interval: { label: 'Outside battle', show: (v, d) => {
    const effect = STEP_EFFECTS[d.step_effect_type ?? 'none']?.(d.step_effect_value ?? 0);
    return effect ? `Every ${plural(v, 'step')}, the monster ${effect}` : null;
  } },
  min_recharge: { label: 'Shortest recharge', show: (v) => plural(v, 'turn') },
  initial_delay: { label: 'Unavailable at the start of a battle for', show: (v) => plural(v, 'turn') },
  starting_charge: { label: 'Uses before it needs recharging', show: num },
  cooldown_multiplier: { label: 'Recharge time', show: times },
  element_resistances: { label: 'Damage taken by the holder', show: resistances },
  granted_techniques: { label: 'Holder can use', show: (v: string[]) => v.map(titled).join(', ') },
  granted_statuses: { label: 'Holder has', show: (v: string[]) => v.map(titled).join(', ') },
  max_wear: { label: 'Wears out after', show: (v) => plural(v, 'use') },
  break_chance: { label: 'Chance of breaking each use', show: pct },
  break_into_item: { label: 'Breaks into', show: titled },
  reward_method: { label: 'Experience when held', show: (v) => REWARDS[v] ?? words(v) },
  money_multiplier: { label: 'Battle prize money when held', show: times },
  dynamic_menu: { label: 'Adds a button to', show: (v) => MENUS[v.menu_type] ?? `The ${words(v.menu_type ?? '')} menu` },
  modifiers: { label: 'Modifiers', show: (v: Rec[]) => v.map(modifier).join('; ') },
  behaviors: { label: 'Behaviour', show: behaviors },
  bond: { label: 'Bonded', show: (v) => (v ? 'Yes: linked to the monster that gave it, and ends when that link does' : 'No') },
};

const empty = (v: Any) => v == null || v === '' || (Array.isArray(v) && !v.length) || (typeof v === 'object' && !Object.keys(v).length);

/** Rows for the fields a page has. `kind` is its collection (monsters, techniques, items,
 *  conditions). On an item family page, a field that differs between the variants gets one
 *  row listing each variant, named as the page names them ("{name} Mantle"). */
export function gameRows(kind: string, data: Rec, variants: Rec[] = []): [string, string][] {
  const variantName = (v: Rec) => {
    if (v.name) return String(v.name);
    const key = titled(String(v.element ?? v.technique ?? ''));
    return data.variant_name ? String(data.variant_name).replace('{name}', key) : key;
  };
  const rows: [string, string][] = [];
  for (const [field, { label, show }] of Object.entries(FIELDS)) {
    if (!empty(data[field])) {
      const text = show(data[field], data, kind);
      if (text) rows.push([label, text]);
    }
    const each = variants.filter((v) => !empty(v[field]))
      .map((v) => [variantName(v), show(v[field], v, kind)] as const).filter(([, t]) => t);
    if (each.length) rows.push([label, each.map(([n, t]) => `${n}: ${t}`).join('; ')]);
  }
  return rows;
}
