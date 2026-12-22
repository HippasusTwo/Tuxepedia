// The gameplay fields copied from the game by tools/import_game_fields.py, as rows for a page's
// stats box: [label, value as text]. Fields a page doesn't have are left out.
type Any = any; // eslint-disable-line @typescript-eslint/no-explicit-any

const words = (s: string) => s.replace(/_/g, ' ').replace(/^\w/, (c) => c.toUpperCase());
const times = (n: number) => `×${n}`;
const pct = (n: number) => `${Math.round(n * 1000) / 10}%`;

function modifier(m: Record<string, Any>): string {
  if ('attribute' in m || 'multiplier' in m) {
    const what = [m.attribute, (m.values ?? []).join(', ')].filter(Boolean).join(': ');
    return `${what} ${m.multiplier != null ? times(m.multiplier) : ''}${m.source ? ` (${m.source})` : ''}`.trim();
  }
  return text(m);
}

function behaviors(b: Record<string, Any>): string {
  return Object.entries(b).map(([k, v]) => (v === true ? words(k) : v === false ? `Not ${k.replace(/_/g, ' ')}` : `${words(k)}: ${text(v)}`)).join(', ');
}

/** Any value, as short text. */
function text(v: Any): string {
  if (v == null) return '';
  if (typeof v === 'boolean') return v ? 'Yes' : 'No';
  if (Array.isArray(v)) return v.map((x) => (x && typeof x === 'object' ? text(x) : String(x))).join('; ');
  if (typeof v === 'object') return Object.entries(v).map(([k, x]) => `${k}: ${text(x)}`).join(', ');
  return String(v);
}

// Field -> [label, format]. In the order they're shown.
const FIELDS: Record<string, [string, (v: Any) => string]> = {
  gender_weights: ['Sex ratio', (v) => {
    const total = Object.values(v as Record<string, number>).reduce((a, b) => a + b, 0) || 1;
    return Object.entries(v as Record<string, number>).map(([k, n]) => `${words(k)} ${pct(n / total)}`).join(', ');
  }],
  randomly: ['Picked at random', text],
  max_moves: ['Most techniques it can know', text],
  flairs: ['Flairs', (v) => (v as string[]).map(words).join(', ')],
  sort: ['Sort (in the game)', words],
  rarity: ['Rarity', words],
  duration: ['Lasts (turns)', text],
  max_stacks: ['Most stacks', text],
  step_interval: ['Out of battle: every (steps)', text],
  step_effect_type: ['Out of battle: effect', words],
  step_effect_value: ['Out of battle: amount', text],
  min_recharge: ['Shortest recharge (turns)', text],
  initial_delay: ['Unavailable at the start (turns)', text],
  starting_charge: ['Uses before recharging', text],
  cooldown_multiplier: ['Recharge multiplier', (v) => times(v)],
  element_resistances: ['Element resistances', (v) => Object.entries(v as Record<string, number>).map(([k, n]) => `${words(k)} ${times(n)}`).join(', ')],
  granted_techniques: ['Gives techniques', (v) => (v as string[]).map(words).join(', ')],
  granted_statuses: ['Gives conditions', (v) => (v as string[]).map(words).join(', ')],
  max_wear: ['Uses before it wears out', text],
  break_chance: ['Chance of breaking', (v) => pct(v)],
  break_into_item: ['Breaks into', words],
  reward_method: ['Experience reward', words],
  money_multiplier: ['Money reward', (v) => times(v)],
  dynamic_menu: ['Adds a button to', (v) => `${words(v.menu_type ?? 'a')} menu`],
  modifiers: ['Modifiers', (v) => (v as Record<string, Any>[]).map(modifier).join('; ')],
  behaviors: ['Behaviours', behaviors],
  bond: ['Bond', text],
};

const empty = (v: Any) => v == null || v === '' || (Array.isArray(v) && !v.length) || (typeof v === 'object' && !Object.keys(v).length);

/** Rows for the fields a page (or item variant) has. With variants, a field that differs
 *  between them gets one row listing each variant's value. */
export function gameRows(data: Record<string, Any>, variants: Record<string, Any>[] = [], variantName = (v: Record<string, Any>) => words(String(v.name ?? v.element ?? v.technique ?? ''))): [string, string][] {
  const rows: [string, string][] = [];
  for (const [field, [label, format]] of Object.entries(FIELDS)) {
    if (!empty(data[field])) rows.push([label, format(data[field])]);
    const each = variants.filter((v) => !empty(v[field]));
    if (each.length) rows.push([label, each.map((v) => `${variantName(v)}: ${format(v[field])}`).join('; ')]);
  }
  return rows;
}
