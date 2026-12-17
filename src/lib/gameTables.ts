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
