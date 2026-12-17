// Links for the game tables' entries: monsters and items by the game's slug.
import { getCollection } from 'astro:content';
import { monsterUrl, itemUrl, url } from './wiki';

export async function tableLinks() {
  const [ms, is] = await Promise.all([getCollection('monsters'), getCollection('items')]);
  const monsters = new Map(ms.map((m) => [m.id, m.data.title]));
  const items = new Map(is.map((i) => [i.id, i.data.title]));
  return {
    monster: (slug: string) => ({ text: monsters.get(slug) ?? slug, href: monsters.has(slug) ? monsterUrl(slug) : undefined }),
    /** A shop's item: its wiki page (wiki_page, or the slug) and the game's name for it. */
    item: (it: { slug: string; wiki_page?: string; wiki_name?: string }) => {
      const page = it.wiki_page ?? it.slug;
      return { text: it.wiki_name ?? items.get(page) ?? it.slug, href: items.has(page) ? itemUrl(page) : undefined };
    },
  };
}

export const encounterUrl = (id: string) => url(`/encounters/${id}/`);
export const shopUrl = (id: string) => url(`/shops/${id}/`);

const esc = (s: unknown) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]!);
const link = (l: { text: string; href?: string }) => (l.href ? `<a href="${l.href}">${esc(l.text)}</a>` : esc(l.text));
/** A sun or moon for when an entry shows up, '' at any time. */
const when = (w: { mark: string; title: string }) => (w.mark ? `<span title="${esc(w.title)}">${esc(w.mark)}</span>` : '');
/** "×3" after a name for a limited stock, '' for an unlimited one. */
export const stockMark = (n?: number | null) => (n == null || n < 0 ? '' : ` ×${n}`);

/** A place page's wild encounters and shops, worked out from its game maps: HTML for each,
 *  '' when its maps have none. Each encounter or shop is a table under its name. `shop` has
 *  each shop on its own, a table captioned with its name, and `shopIds` the shops in `shops`. */
export async function placeTables(gameMaps: string[]) {
  const { readLevels, whenMark } = await import('./readable');
  if (!gameMaps.length) return { encounters: '', shops: '', shop: {} as Record<string, string>, shopIds: [] as string[] };
  const [es, ss, links] = await Promise.all([getCollection('encounters'), getCollection('shops'), tableLinks()]);
  const here = (maps: { map: string }[]) => maps.some((m) => gameMaps.includes(m.map));
  const where = (maps: { map: string; name: string }[]) => {
    const names = [...new Set(maps.filter((m) => gameMaps.includes(m.map)).map((m) => m.name))];
    return names.length ? ` <span class="muted">(${esc(names.join(', '))})</span>` : '';
  };
  const table = (head: string[], rows: string[][], caption = '') =>
    `<div class="scroll"><table class="wikitable">${caption && `<caption>${caption}</caption>`}<thead><tr>${head.map((h) => `<th>${h}</th>`).join('')}</tr></thead><tbody>`
    + rows.map((r) => `<tr>${r.map((c) => `<td>${c}</td>`).join('')}</tr>`).join('') + '</tbody></table></div>';
  const encounters = es.filter((e) => here(e.data.maps)).sort((a, b) => a.data.title.localeCompare(b.data.title)).map((e) =>
    `<h3><a href="${encounterUrl(e.id)}">${esc(e.data.title)}</a>${where(e.data.maps)}</h3>`
    + table(['Monster', 'Level', 'Encounter rate'],
      [...e.data.monsters, ...(e.data.horde?.monsters ?? [])].map((m) => {
        const w = when(whenMark(m.variables));
        return [link(links.monster(m.monster)), readLevels(m.level_range), String(m.encounter_rate) + (w && ` ${w}`)];
      }))).join('');
  const placeShops = ss.filter((s) => here(s.data.maps)).sort((a, b) => a.data.title.localeCompare(b.data.title));
  const tablesOf = (s: (typeof ss)[number], caption = '') =>
    (s.data.items.length ? table(['Item', 'Price'], s.data.items.map((it) => {
      const w = when(whenMark(it.variables));
      return [link(links.item(it)) + stockMark(it.inventory), (w && `${w} `) + String(it.price)];
    }), caption) : '')
    + (s.data.monsters.length ? table(['Monster', 'Level', 'Price'], s.data.monsters.map((m) => [
      link(links.monster(m.slug)) + stockMark(m.inventory ?? 1), String(m.level ?? ''), String(m.price)]), s.data.items.length ? '' : caption) : '');
  const shops = placeShops.map((s) => `<h3><a href="${shopUrl(s.id)}">${esc(s.data.title)}</a>${where(s.data.maps)}</h3>` + tablesOf(s)).join('');
  const shop = Object.fromEntries(placeShops.map((s) => [s.id, tablesOf(s, `<a href="${shopUrl(s.id)}">${esc(s.data.title)}</a>`)]));
  return { encounters, shops, shop, shopIds: placeShops.map((s) => s.id) };
}
