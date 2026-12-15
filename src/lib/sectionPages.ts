// The pages filed under a section, grouped by subsection (kept apart from
// sections.ts, which the content config imports and so can't read collections).
import { getCollection } from 'astro:content';
import { url, articleHref, articleUrl } from './wiki';
import { SECTIONS, sectionByKey, isProposed, type Link } from './sections';

export type Group = { key: string; title: string; intro?: string; links: Link[];
  pages: { title: string; href: string; proposed: boolean }[] };

export async function sectionGroups(key: string): Promise<Group[]> {
  const s = sectionByKey.get(key)!;
  const all = (await getCollection('pages')).filter((p) => !p.data.value_of)
    .sort((a, b) => a.data.title.localeCompare(b.data.title));
  const entry = (p: (typeof all)[number]) => ({ title: p.data.title, href: articleHref(p), proposed: isProposed(p.data.categories) });
  const mine = all.filter((p) => p.data.section === s.key);
  // Pages with no subsection, or one the section doesn't have, go under Other
  // (the section's own Other, with its links, when it defines one).
  const known = new Set(s.subsections.map((x) => x.key).filter((k) => k !== 'other'));
  const inGroup = (p: (typeof all)[number], key: string) =>
    key === 'other' ? !known.has(p.data.subsection ?? '') : p.data.subsection === key;
  return [
    ...s.subsections.map((sub) => ({ ...sub, links: (sub.links ?? []).map((l) => ({ ...l, href: url(l.href) })),
      pages: mine.filter((p) => inGroup(p, sub.key)).map(entry) })),
    ...(s.subsections.some((x) => x.key === 'other') ? []
      : [{ key: 'other', title: 'Other', links: [], pages: mine.filter((p) => inGroup(p, 'other')).map(entry) }]),
    // Pages nobody has placed yet are listed on About, so they can be found and sorted
    // (not the text of a list page such as /types/, which is shown on that list).
    ...(s.key === 'about' ? [{ key: 'unsorted', title: 'Not yet sorted', intro: 'Pages without a section. Edit a page and choose one to move it.',
      links: [], pages: all.filter((p) => !p.data.section && articleHref(p) === articleUrl(p.id)).map(entry) }] : []),
  ].filter((g) => g.links.length + g.pages.length > 0);
}

/** Each section's menu: its overview, then each subsection that has anything in it,
 *  as a heading (linking to its place on the overview) with its lists beneath.
 *  Built once and shared by every page. */
export type MenuItem = { title: string; href: string; kind: 'home' | 'head' | 'link'; depth: number };
let _menus: { key: string; title: string; items: MenuItem[] }[] | undefined;
export async function sectionMenus() {
  if (_menus) return _menus;
  return (_menus = await Promise.all(SECTIONS.map(async (s) => ({
    key: s.key, title: s.title,
    items: [
      { title: s.homeTitle ?? 'Overview', href: url(s.home), kind: 'home' as const, depth: 0 },
      ...(await sectionGroups(s.key)).filter((g) => g.key !== 'unsorted').flatMap((g) => [
        { title: g.title, href: url(`${s.home}#${g.key}`), kind: 'head' as const, depth: 0 },
        ...g.links.filter((l) => l.menu !== false).map((l) => ({ title: l.title, href: l.href, kind: 'link' as const, depth: l.depth ?? 0 })),
      ]),
    ],
  }))));
}
