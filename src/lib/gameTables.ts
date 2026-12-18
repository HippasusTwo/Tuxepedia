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
/** Where each shop is shown: on the place page whose game maps include one of the shop's maps,
 *  at the shop's own heading (#shop-<id>). A shop on no place's maps has none. */
let _shopHrefs: Promise<Map<string, { href: string; place: string }>> | undefined;
export const shopHrefs = () => (_shopHrefs ??= (async () => {
  const [pages, shops] = await Promise.all([getCollection('pages'), getCollection('shops')]);
  const places = pages.filter((p) => p.data.game_maps?.length).sort((a, b) => a.id.localeCompare(b.id));
  const out = new Map<string, { href: string; place: string }>();
  for (const s of shops) {
    const p = places.find((p) => s.data.maps.some((m) => p.data.game_maps!.includes(m.map)));
    if (p) out.set(s.id, { href: url(`/pages/${p.id}/#shop-${s.id}`), place: p.data.title });
  }
  return out;
})());

const esc = (s: unknown) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]!);
const link = (l: { text: string; href?: string }) => (l.href ? `<a href="${l.href}">${esc(l.text)}</a>` : esc(l.text));
/** A sun or moon for when an entry shows up, '' at any time. */
const when = (w: { mark: string; title: string }) => (w.mark ? `<span title="${esc(w.title)}">${esc(w.mark)}</span>` : '');
/** "×3" after a name for a limited stock, '' for an unlimited one. */
export const stockMark = (n?: number | null) => (n == null || n < 0 ? '' : ` ×${n}`);

type Var = { key: string; value: string };
type EncounterMonster = { monster: string; variables?: Var[] | null; held_items?: unknown; exp_req_mod?: number | null };
/** An encounter's monsters, one row each, with the day and night entries of a monster side by
 *  side: `day` and `night` are the entries for each time (the same entry for one with no time).
 *  `split` is false when no entry in the list depends on the time of day. */
export function dayNightRows<M extends EncounterMonster>(list: M[]) {
  const time = (m: M) => m.variables?.find((v) => v.key === 'daytime')?.value;
  // Everything but the time of day, which a day entry and its night entry must share.
  const rest = (m: M) => JSON.stringify([m.monster, m.held_items, m.exp_req_mod, (m.variables ?? []).filter((v) => v.key !== 'daytime')]);
  const split = list.some((m) => time(m) != null);
  const rows: { monster: M; day?: M; night?: M }[] = [];
  for (const m of list) {
    const slot = { true: 'day', false: 'night' }[time(m) ?? ''] as 'day' | 'night' | undefined;
    const row = slot && rows.find((r) => !r[slot] && time(r.monster) != null && rest(r.monster) === rest(m));
    if (row && slot) row[slot] = m;
    else rows.push({ monster: m, ...(slot ? { [slot]: m } : { day: m, night: m }) });
  }
  return { split, rows };
}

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
  const encounters = es.filter((e) => here(e.data.maps)).sort((a, b) => a.data.title.localeCompare(b.data.title)).map((e) => {
    const { split, rows } = dayNightRows([...e.data.monsters, ...(e.data.horde?.monsters ?? [])]);
    const rate = (m?: (typeof rows)[number]['day']) => {
      if (!m) return '—';
      const w = when(whenMark(split ? m.variables?.filter((v) => v.key !== 'daytime') : m.variables));
      return String(m.encounter_rate) + (w && ` ${w}`);
    };
    const title = `<h3><a href="${encounterUrl(e.id)}">${esc(e.data.title)}</a>${where(e.data.maps)}</h3>`;
    if (!split) return title + table(['Monster', 'Level', 'Encounter rate'],
      rows.map((r) => [link(links.monster(r.monster.monster)), readLevels(r.monster.level_range), rate(r.monster)]));
    return title + `<div class="scroll"><table class="wikitable"><thead>`
      + `<tr><th rowspan="2">Monster</th><th colspan="2">☀️ Day</th><th colspan="2">🌙 Night</th></tr>`
      + `<tr><th>Level</th><th>Rate</th><th>Level</th><th>Rate</th></tr></thead><tbody>`
      + rows.map((r) => `<tr><td>${link(links.monster(r.monster.monster))}</td>`
        + `<td>${r.day ? readLevels(r.day.level_range) : '—'}</td><td>${rate(r.day)}</td>`
        + `<td>${r.night ? readLevels(r.night.level_range) : '—'}</td><td>${rate(r.night)}</td></tr>`).join('')
      + '</tbody></table></div>';
  }).join('');
  const placeShops = ss.filter((s) => here(s.data.maps)).sort((a, b) => a.data.title.localeCompare(b.data.title));
  const tablesOf = (s: (typeof ss)[number], caption = '') =>
    (s.data.items.length ? table(['Item', 'Price'], s.data.items.map((it) => {
      const w = when(whenMark(it.variables));
      return [link(links.item(it)) + stockMark(it.inventory), (w && `${w} `) + String(it.price)];
    }), caption) : '')
    + (s.data.monsters.length ? table(['Monster', 'Level', 'Price'], s.data.monsters.map((m) => [
      link(links.monster(m.slug)) + stockMark(m.inventory ?? 1), String(m.level ?? ''), String(m.price)]), s.data.items.length ? '' : caption) : '');
  const shops = placeShops.map((s) => `<h3 id="shop-${s.id}">${esc(s.data.title)}${where(s.data.maps)}</h3>` + tablesOf(s)).join('');
  const shop = Object.fromEntries(placeShops.map((s) => [s.id, `<div id="shop-${s.id}">${tablesOf(s, esc(s.data.title))}</div>`]));
  return { encounters, shops, shop, shopIds: placeShops.map((s) => s.id) };
}
