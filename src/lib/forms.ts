// Monster forms (shinies, colourings, regional forms, sub-species). The monster's page is
// its default form; each form lists only what's different, and its sprites illustrate it.
import { getCollection } from 'astro:content';
import { monsterUrl, slugify, url, type Monster } from './wiki';
import { spritesOf } from './slots';

export type Form = Monster['data']['forms'][number];
export type NamedForm = Form & {
  monster: Monster;
  /** "Delichick (Eastern)". */
  label: string;
  /** Its address, which its files illustrate ("delichick_eastern"), and its row on the page. */
  anchor: string;
  href: string;
  /** Elements and types, the page's where the form doesn't say. */
  elements: string[];
  typesOrPage: string[];
  /** Slot -> file, as for a page ("front-sprite-64px"). */
  sprites: Record<string, string>;
};

export function formsOf(m: Monster): NamedForm[] {
  return m.data.forms.map((f) => {
    const label = `${m.data.title} (${f.name})`;
    const anchor = slugify(label);
    return { ...f, monster: m, label, anchor, href: `${monsterUrl(m.id)}#${anchor}`,
      elements: f.sub_elements.length ? f.sub_elements : m.data.sub_elements,
      typesOrPage: f.types.length ? f.types : m.data.types,
      // With the site's base path, as sprite() gives a page's own sprites.
      sprites: Object.fromEntries(Object.entries(spritesOf({ id: anchor })).map(([k, v]) => [k, url(v)])) };
  });
}

let _all: Promise<NamedForm[]> | undefined;
/** Every form of every monster. */
export const allForms = () => (_all ??= (async () => (await getCollection('monsters')).flatMap(formsOf))());

/** The form of `to` that form `f` evolves into: its evolves_into_form, else the form with the
 *  same name if `to` has one, else `to`'s default (undefined). */
export function evolvedForm(f: Form, to: Monster | undefined): NamedForm | undefined {
  if (!to) return undefined;
  const want = f.evolves_into_form ?? f.name;
  if (want.toLowerCase() === 'default') return undefined;
  return formsOf(to).find((t) => t.name.toLowerCase() === want.toLowerCase());
}

/** Whether evolution `e` of monster `m` applies to its form `f` (undefined: the default form). */
export function evolutionAppliesTo(e: { form?: string | null }, m: Monster, f?: { name: string }): boolean {
  if (!e.form) return true;
  const want = e.form.toLowerCase();
  if (f) return f.name.toLowerCase() === want;
  return want === 'default' || want === (m.data.default_form ?? '').toLowerCase();
}
