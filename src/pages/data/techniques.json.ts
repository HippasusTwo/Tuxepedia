// Machine-readable export of all technique data.
import type { APIRoute } from 'astro';
import { allMonsters, allTechniques, learnedBy } from '../../lib/wiki';

export const GET: APIRoute = async () => {
  const [ts, ms] = await Promise.all([allTechniques(), allMonsters()]);
  const users = learnedBy(ms);
  const out = ts.map((t) => ({
    slug: t.id,
    ...t.data,
    learned_by: users(t.id).map((u) => ({ monster: u.monster.id, level: u.level ?? null })),
    description_markdown: t.body ?? '',
  }));
  return new Response(JSON.stringify(out, null, 2), { headers: { 'Content-Type': 'application/json' } });
};
