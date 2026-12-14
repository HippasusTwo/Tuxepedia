// Sections and subsections. Pages pick theirs with `section`/`subsection`;
// generated lists are placed here with `links`.
import { url } from './wiki';

export type Link = { title: string; href: string; depth?: number };
export type Subsection = { key: string; title: string; intro?: string; links?: Link[] };
export type Section = {
  key: string;
  title: string;
  /** One line under the section's title, written by a person; none yet. */
  intro?: string;
  /** Where the section's overview page lives. */
  home: string;
  /** What the menu calls that page, when it's a list rather than an overview. */
  homeTitle?: string;
  subsections: Subsection[];
};

export const SECTIONS: Section[] = [
  {
    key: 'monsters', title: 'Monsters', home: '/monsters/', homeTitle: 'All monsters',
    subsections: [
      { key: 'browse', title: 'Browse', links: [
        { title: 'Body shapes', href: '/body-shapes/' },
        { title: 'Threats', href: '/threats/' },
        { title: 'Completed tuxemon', href: '/completed/' },
        { title: 'Creature Progress Tracker', href: '/progress/' },
      ] },
      { key: 'biology', title: 'Biology and growth' },
      { key: 'design', title: 'Names and design' },
    ],
  },
  {
    key: 'techniques', title: 'Techniques', home: '/techniques/', homeTitle: 'All techniques',
    subsections: [
      { key: 'browse', title: 'Browse', links: [
        { title: 'Effects', href: '/effects/' },
        { title: 'Conditions', href: '/conditions/', depth: 1 },
      ] },
      { key: 'mechanics', title: 'How techniques work' },
      { key: 'categories', title: 'Attack categories' },
    ],
  },
  {
    key: 'items', title: 'Items', home: '/items/', homeTitle: 'All items',
    subsections: [
      { key: 'using', title: 'Using and buying items' },
    ],
  },
  {
    key: 'trainers', title: 'Trainers', home: '/trainers/', homeTitle: 'All trainers',
    subsections: [
      { key: 'teams', title: 'Teams and tactics' },
    ],
  },
  {
    key: 'world', title: 'World', home: '/world/',
    subsections: [
      { key: 'regions', title: 'Regions' },
      { key: 'settlements', title: 'Towns and cities' },
      { key: 'routes', title: 'Routes and tunnels' },
      { key: 'places', title: 'Buildings and landmarks' },
      { key: 'environments', title: 'Environments', links: [{ title: 'All environments', href: '/environments/' }] },
      { key: 'factions', title: 'Factions' },
      { key: 'story', title: 'Story', links: [{ title: 'Characters', href: '/characters/' }] },
    ],
  },
  {
    key: 'rules', title: 'Rules', home: '/rules/',
    subsections: [
      { key: 'mechanics', title: 'Mechanics', links: [{ title: 'Types', href: '/types/' }] },
      { key: 'battle', title: 'Battle' },
      { key: 'capturing', title: 'Capturing' },
      { key: 'activities', title: 'Activities and minigames' },
      { key: 'design', title: 'Design principles' },
    ],
  },
  {
    key: 'contributing', title: 'Contributing', home: '/contributing/',
    subsections: [
      { key: 'start', title: 'Getting started', links: [{ title: 'Needs fixing', href: '/needs-fixing/' }] },
      { key: 'creating', title: 'Creating content' },
      { key: 'art', title: 'Art', links: [{ title: 'All files', href: '/files/' }] },
      { key: 'code', title: 'Code, maps and events' },
    ],
  },
  {
    key: 'about', title: 'About', home: '/about/',
    subsections: [
      { key: 'project', title: 'The project' },
      { key: 'community', title: 'Community and media', links: [{ title: 'Contributors', href: '/contributors/' }] },
      { key: 'index', title: 'Indexes', links: [
        { title: 'All pages', href: '/pages/' },
        { title: 'Categories', href: '/category/' },
      ] },
    ],
  },
];

export const SECTION_KEYS = SECTIONS.map((s) => s.key) as [string, ...string[]];
export const sectionByKey = new Map(SECTIONS.map((s) => [s.key, s]));

/** Categories that mark a page as an idea, not part of the game yet. */
export const PROPOSED_CATEGORIES = ['Proposed content', 'Proposed features'];
export const isProposed = (categories: string[] = []) => categories.some((c) => PROPOSED_CATEGORIES.includes(c));

export type Crumb = { title: string; href?: string };

/** Breadcrumbs for a free-form page from its section and subsection. */
export function crumbsFor(section?: string | null, subsection?: string | null): Crumb[] {
  const s = section ? sectionByKey.get(section) : undefined;
  if (!s) return [];
  const crumbs: Crumb[] = [{ title: s.title, href: url(s.home) }];
  const sub = s.subsections.find((x) => x.key === subsection);
  if (sub && sub.key !== 'browse') crumbs.push({ title: sub.title, href: url(`${s.home}#${sub.key}`) });
  return crumbs;
}

// Generated lists: where each sits in the hierarchy, as [section, subsection, list title].
// A list nested under another (conditions under effects) names its parent's path.
const LISTS: [prefix: string, section: string, subsection: string, title: string, parent?: string, listHref?: string][] = [
  ['/body-shapes/', 'monsters', 'browse', 'Body shapes'],
  ['/threats/', 'monsters', 'browse', 'Threats'],
  ['/completed/', 'monsters', 'browse', 'Completed tuxemon'],
  ['/progress/', 'monsters', 'browse', 'Creature Progress Tracker'],
  ['/monsters/', 'monsters', 'browse', 'All monsters'],
  ['/techniques/', 'techniques', 'browse', 'All techniques'],
  ['/effects/', 'techniques', 'browse', 'Effects'],
  ['/conditions/', 'techniques', 'browse', 'Conditions', '/effects/'],
  ['/items/', 'items', 'browse', 'All items'],
  ['/trainers/', 'trainers', 'browse', 'All trainers'],
  ['/environments/', 'world', 'environments', 'Environments'],
  ['/characters/', 'world', 'story', 'Characters'],
  ['/types/', 'rules', 'mechanics', 'Types'],
  ['/needs-fixing/', 'contributing', 'start', 'Needs fixing'],
  ['/files/', 'contributing', 'art', 'All files'],
  // File pages sit at /file/<Name>/, but their list is /files/ (there is no /file/ page).
  ['/file/', 'contributing', 'art', 'All files', undefined, '/files/'],
  ['/contributors/', 'about', 'community', 'Contributors'],
  ['/category/', 'about', 'index', 'Categories'],
  ['/pages/', 'about', 'index', 'All pages'],
];

/** Breadcrumbs worked out from a URL path, for the generated lists and their entries.
 *  The list's own page shows the trail above it; an entry also links back to the list. */
export function crumbsForPath(pathname: string): Crumb[] {
  const base = url('/');
  const path = '/' + pathname.slice(pathname.startsWith(base) ? base.length : 0).replace(/^\/+/, '');
  const hit = LISTS.find(([prefix]) => path.startsWith(prefix));
  if (!hit) return [];
  const [prefix, section, subsection, title, parent, listHref = prefix] = hit;
  const crumbs = crumbsFor(section, subsection);
  if (parent) {
    const p = LISTS.find(([pre]) => pre === parent);
    if (p) crumbs.push({ title: p[3], href: url(parent) });
  }
  if (path !== listHref) crumbs.push({ title, href: url(listHref) });
  // A section whose home is its list (Monsters) needs no separate "All monsters" step,
  // and a page never links to itself.
  const here = url(path);
  return crumbs.filter((c, i) => c.href !== here && !(i > 0 && c.href === crumbs[0].href));
}
