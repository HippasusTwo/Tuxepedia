// Lookup tables the 404 page uses to send old wiki addresses
// (wiki.tuxemon.org/Page, /index.php?title=File:X.png…) to their pages here.
import type { APIRoute } from 'astro';
import { linkTables } from '../../lib/render';

export const GET: APIRoute = async () =>
  new Response(JSON.stringify(await linkTables()), { headers: { 'Content-Type': 'application/json' } });
