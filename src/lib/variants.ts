// Items that stand for a family of game items (a Mantle for each element, a TM for
// each technique). Each variant is one item in the game, listed on the family's page.
import { getCollection } from 'astro:content';
import { itemUrl, slugify, url, filePageUrl, type Item } from './wiki';

export type Variant = Item['data']['variants'][number];
export type NamedVariant = Variant & {
  item: Item;
  /** The game item's name ("TM: Acid", "Fire Mantle"). */
  label: string;
  /** What it's for: the technique's or element's title. */
  subject?: string;
  /** Its row on the family page. */
  anchor: string;
  href: string;
  /** Its own sprite: a file that illustrates the variant (illustrates: tm_acid). */
  image?: { src: string; page: string };
};

let _sprites: Promise<Map<string, { src: string; page: string }>> | undefined;
/** The first file illustrating each page or variant, main sprites first. */
const firstFiles = () => (_sprites ??= (async () => {
  const m = new Map<string, { src: string; page: string }>();
  const fs = (await getCollection('files')).sort((a, b) => Number(b.data.status === 'main') - Number(a.data.status === 'main') || a.id.localeCompare(b.id));
  for (const f of fs) for (const id of f.data.illustrates) if (!m.has(id)) m.set(id, { src: url(f.data.file), page: filePageUrl(f.id) });
  return m;
})());

let _titles: Promise<{ techniques: Map<string, string>; types: Map<string, string> }> | undefined;
const titles = () => (_titles ??= (async () => ({
  techniques: new Map((await getCollection('techniques')).map((t) => [t.id, t.data.title])),
  types: new Map((await getCollection('types')).map((t) => [t.id, t.data.title])),
}))());

/** An item's variants, named. */
export async function variantsOf(item: Item): Promise<NamedVariant[]> {
  const { techniques, types } = await titles();
  const files = await firstFiles();
  return item.data.variants.map((v) => {
    const subject = v.technique ? techniques.get(v.technique) ?? v.technique : v.element ? types.get(v.element) ?? v.element : undefined;
    const label = v.name ?? (subject
      ? (item.data.variant_name ?? `${item.data.title} ({name})`).replace('{name}', subject)
      : item.data.title);
    const anchor = slugify(label);
    return { ...v, item, label, subject, anchor, href: `${itemUrl(item.id)}#${anchor}`, image: files.get(anchor) };
  });
}

let _all: Promise<NamedVariant[]> | undefined;
/** Every variant of every item. */
export const allVariants = () => (_all ??= (async () =>
  (await Promise.all((await getCollection('items')).map(variantsOf))).flat())());

export const variantsTeaching = async (technique: string) => (await allVariants()).filter((v) => v.technique === technique);
export const variantsForElement = async (element: string) => (await allVariants()).filter((v) => v.element === element);
