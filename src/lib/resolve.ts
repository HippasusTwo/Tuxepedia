// Wiki title -> address here. No Astro imports: 404.astro runs this in the browser too.

// Same rule as the exporter and the game repo: lowercase, words joined by underscores.
export const slugify = (s: string) =>
  s.trim().toLowerCase().replace(/♀/g, ' female').replace(/♂/g, ' male').replace(/\//g, ' ')
    .normalize('NFKD').replace(/[̀-ͯ]/g, '').replace(/[^\w\s-]/g, '').replace(/[\s_-]+/g, '_').replace(/^_|_$/g, '');

/** Site addresses by slug, as worked out at build time (data/old-urls.json). */
export type LinkTables = {
  /** Articles of every kind, contributors, redirects and generated lists. */
  pages: Record<string, string>;
  /** Category pages and types, for "Category:X". */
  categories: Record<string, string>;
  /** Files by fileKey(name). */
  files: Record<string, string>;
  /** "Prefix: anything" titles that all lead to one page, by lowercase prefix
   *  ("TM: Acid" → the Technical Manual item, which replaced the TM pages). */
  prefixes: Record<string, string>;
};

/** missing: no page here (href is then the old wiki's address); external: not a wiki page at all. */
export type Resolved = { href: string; missing?: boolean; external?: boolean };

export const OLD_WIKI = 'https://wiki.tuxemon.org/';

/** Wiki file names match with spaces or underscores, first letter in either case. */
export const fileKey = (n: string) => n.trim().replace(/ /g, '_').replace(/^./, (c) => c.toUpperCase());

const toWiki = (t: string): Resolved =>
  ({ href: OLD_WIKI + encodeURI(t.replace(/ /g, '_')).replace(/\?/g, '%3F'), missing: true });

/** Where a wiki link target ("Nudiflot_♀", "Category:Variant", "File:X.png", "#Plot") leads. */
export function resolveTitle(tables: LinkTables, raw: string): Resolved {
  const { pages, categories, files, prefixes } = tables;
  const get = (m: Record<string, string>, k: string) => (Object.hasOwn(m, k) ? m[k] : undefined);
  // An outside address written as a wiki link ([[http://tuxemon.referata.com Referata]] exported as one).
  if (/^[a-z][a-z0-9+.-]*:\/\//i.test(raw.trim())) return { href: raw.trim(), external: true };
  let t = raw;
  try { t = decodeURIComponent(t); } catch { /* keep as is */ }
  t = t.replace(/_/g, ' ').trim().replace(/^:/, '');
  if (t.startsWith('#')) return { href: '#' + t.slice(1).trim().replace(/ /g, '_') };
  const [page, frag] = t.split('#', 2);
  const anchor = frag ? '#' + frag.trim().replace(/ /g, '_') : '';
  const m = page.match(/^([^:]+):\s*(.*)$/);
  const ns = m?.[1].trim().toLowerCase();
  if (ns === 'category') {
    const s = slugify(m![2]);
    const h = get(categories, s) ?? get(pages, s);
    return h ? { href: h + anchor } : toWiki(page);
  }
  if (ns === 'user' || ns === 'user talk') {
    const h = get(pages, slugify(m![2]));
    if (h) return { href: h + anchor };
  }
  if (ns === 'file' || ns === 'image' || ns === 'media') {
    const h = get(files, fileKey(m![2]));
    return h ? { href: h } : toWiki(page);
  }
  const hpre = ns ? get(prefixes, ns) : undefined;
  if (hpre) return { href: get(pages, slugify(page)) ?? hpre };   // "TM: Acid" → its row, if listed
  const s = slugify(page);
  const h = get(pages, s);
  if (h) return { href: h + anchor };
  // "Foo (plot)" / "Game Elements (The Spyder…)": try without the disambiguator.
  const plain = slugify(page.replace(/\s*\([^)]*\)\s*$/, ''));
  const hp = plain !== s ? get(pages, plain) : undefined;
  if (hp) return { href: hp + anchor };
  const hc = get(categories, s);
  if (hc) return { href: hc + anchor };
  return toWiki(page);
}

/** The wiki title in an old address ("Page", "index.php?title=Page", "images/a/ab/X.png"…). */
export function oldWikiTitle(path: string): string | undefined {
  const img = path.match(/^images\/(?!archive\/|thumb\/)[0-9a-f]\/[0-9a-f]{2}\/([^/?#]+)$/);
  if (img) return 'File:' + img[1];
  const thumb = path.match(/^images\/thumb\/[0-9a-f]\/[0-9a-f]{2}\/([^/?#]+)\//);
  if (thumb) return 'File:' + thumb[1];
  const t = path.replace(/^(?:index\.php\/|wiki\/)/, '');
  if (/^index\.php\?/.test(t)) {
    const title = new URLSearchParams(t.slice('index.php?'.length)).get('title');
    return title ? title.replace(/ /g, '_') : undefined;
  }
  if (!t || t.startsWith('index.php') || t.startsWith('images/') || t.includes('?')) return undefined;
  return t;
}
