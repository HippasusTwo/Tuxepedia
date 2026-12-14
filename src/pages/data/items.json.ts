// Machine-readable export of all item data.
import type { APIRoute } from 'astro';
import { allItems } from '../../lib/wiki';

export const GET: APIRoute = async () => {
  const out = (await allItems()).map((i) => ({ slug: i.id, ...i.data, details_markdown: i.body ?? '' }));
  return new Response(JSON.stringify(out, null, 2), { headers: { 'Content-Type': 'application/json' } });
};
