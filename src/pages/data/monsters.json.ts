// Machine-readable export of all monster data (the "free API").
import type { APIRoute } from 'astro';
import { allMonsters, connectionsOf, evolutionGraph } from '../../lib/wiki';

export const GET: APIRoute = async () => {
  const ms = await allMonsters();
  const g = evolutionGraph(ms);
  const out = ms.map((m) => ({
    slug: m.id,
    ...m.data,
    evolves_from: g.from(m.id),
    evolves_into: g.into(m.id),
    connections: connectionsOf(ms, m),
    description_markdown: m.body ?? '',
  }));
  return new Response(JSON.stringify(out, null, 2), { headers: { 'Content-Type': 'application/json' } });
};
