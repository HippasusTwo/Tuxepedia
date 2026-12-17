// Technique effects in words. Effects are stored as the game stores them
// ({ type, parameters }, see tools/techniques.py); this turns each into a line
// with links to the effect's page and the conditions it names.
import { getCollection } from 'astro:content';
import { url } from './url';

export type Rule = { type: string; parameters: string[] };
export type LogicRule = Rule & { operator: 'is' | 'not' };
type StatModifiers = Record<string, { step?: number | null; value?: number | null; operation?: string | null }>;

// Game status slugs whose condition page isn't the slug with its underscores removed.
const STATUS_ALIASES: Record<string, string> = { poison: 'poisoned', recover: 'recovering', spyderbite: 'spyder_bite' };

/** Monsters a give effect's objectives reach, as the condition pages group them. */
export const recipient = (objective: string) => (objective.startsWith('own') ? 'user' : 'target') as 'user' | 'target';

const esc = (s: unknown) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]!);
const a = (l: { title: string; href: string } | undefined, fallback: string) =>
  l ? `<a href="${l.href}">${esc(l.title)}</a>` : esc(fallback);

/** Condition page id for a game status slug, given the condition page ids. */
export function statusPage(ids: Iterable<string>) {
  const byBare = new Map([...ids].map((id) => [id.replace(/_/g, ''), id]));
  return (status: string) => STATUS_ALIASES[status] ?? byBare.get(status);
}

/** Links for effect types, conditions and techniques, read once per build. */
export async function effectLinks() {
  const [es, cs, ts, us] = await Promise.all([getCollection('effects'), getCollection('conditions'), getCollection('techniques'), getCollection('usage_conditions')]);
  const usage = new Map(us.map((u) => [u.id, u.data.title]));
  const titles = (list: { id: string; data: { title: string } }[]) => new Map(list.map((x) => [x.id, x.data.title]));
  const [effects, conds, techs] = [titles(es), titles(cs), titles(ts)];
  const page = statusPage(conds.keys());
  // An effect only conditions use (burnt, charging...) has no page: it's described on the condition's.
  const onCondition = new Map<string, string>();
  for (const c of cs) for (const e of c.data.effects) if (!effects.has(e.type) && !onCondition.has(e.type)) onCondition.set(e.type, c.id);
  return {
    effect: (type: string) => effects.has(type) ? { title: effects.get(type)!, href: url(`/effects/${type}/`) }
      : onCondition.has(type) ? { title: conds.get(onCondition.get(type)!)!, href: url(`/conditions/${onCondition.get(type)}/`) } : undefined,
    usage: (type: string) => usage.has(type) ? { title: usage.get(type)!, href: url(`/usage-conditions/${type}/`) } : undefined,
    condition: (status: string) => {
      const id = page(status);
      return id && conds.has(id) ? { title: conds.get(id)!, href: url(`/conditions/${id}/`) } : undefined;
    },
    technique: (slug: string) => {
      // The game's slug, or the wiki page it was renamed from (wall_fire = Wall of Fire).
      const id = techs.has(slug) ? slug : [...techs.keys()].find((k) => k.replace(/_of_/g, '_') === slug);
      return id ? { title: techs.get(id)!, href: url(`/techniques/${id}/`) } : undefined;
    },
  };
}
export type EffectLinks = Awaited<ReturnType<typeof effectLinks>>;

// Parameters that name a condition or a technique, by effect type and position.
const STATUS_PARAM: Record<string, number> = { give: 0, remove: 0, transfer: 0, plague: 0 };
const TECHNIQUE_PARAM: Record<string, number> = { disappear: 0 };

/** One effect as HTML, as the game stores it: the effect (linked to its page)
 *  and its parameters, with conditions and techniques linked. */
export function describeEffect(e: Rule, links: EffectLinks, stats: StatModifiers = {}): string {
  const p = (e.parameters ?? []).map((v, i) =>
    i === STATUS_PARAM[e.type] ? a(links.condition(v), v)
      : i === TECHNIQUE_PARAM[e.type] ? a(links.technique(v), v)
      : `<code>${esc(v)}</code>`);
  if (e.type === 'statchange') {
    for (const [stat, m] of Object.entries(stats)) {
      const v = Object.entries(m).filter(([, x]) => x != null).map(([k, x]) => `${k} ${x}`).join(', ');
      p.push(`<code>${esc(stat)}: ${esc(v)}</code>`);
    }
  }
  const name = a(links.effect(e.type), e.type);
  return p.length ? `${name} ${p.join(' ')}` : name;
}

/** A usage condition as HTML, as the game stores it: type, operator, parameters. */
export function describeCondition(c: LogicRule, links: EffectLinks): string {
  const p = (c.parameters ?? []).map((v, i) => (c.type === 'status' && i === 0 ? a(links.condition(v), v) : `<code>${esc(v)}</code>`));
  return [a(links.usage(c.type), c.type), esc(c.operator), ...p].join(' ');
}

/** Statuses given by a technique's effects, and to whom. */
export function givenConditions(effects: Rule[]) {
  const out: { status: string; to: 'user' | 'target' }[] = [];
  for (const e of effects) {
    if (e.type !== 'give' || !e.parameters[0]) continue;
    for (const o of (e.parameters[1] ?? 'enemy_monster').split(':')) {
      const to = recipient(o);
      if (!out.some((x) => x.status === e.parameters[0] && x.to === to)) out.push({ status: e.parameters[0], to });
    }
  }
  return out;
}
