// Trainer variants (the game's colourings and alternative outfits of a trainer). The trainer's
// page lists them; each variant's sprites illustrate the variant ("adventurer_blue").
import { getCollection, type CollectionEntry } from 'astro:content';
import { slugify, trainerUrl, url } from './wiki';
import { spritesOf } from './slots';

type Trainer = CollectionEntry<'trainers'>;
export type TrainerVariant = Trainer['data']['variants'][number] & {
  trainer: Trainer;
  /** "Adventurer (Blue)". */
  label: string;
  /** Its address, which its files illustrate ("adventurer_blue"), and its row on the page. */
  anchor: string;
  href: string;
  /** Slot -> file, as for a page ("front-sprite-64px"). */
  sprites: Record<string, string>;
};

export function trainerVariantsOf(t: Trainer): TrainerVariant[] {
  return t.data.variants.map((v) => {
    const label = `${t.data.title} (${v.name})`;
    const anchor = slugify(label);
    return { ...v, trainer: t, label, anchor, href: `${trainerUrl(t.id)}#${anchor}`,
      sprites: Object.fromEntries(Object.entries(spritesOf({ id: anchor })).map(([k, f]) => [k, url(f)])) };
  });
}

let _all: Promise<TrainerVariant[]> | undefined;
/** Every variant of every trainer. */
export const allTrainerVariants = () => (_all ??= (async () => (await getCollection('trainers')).flatMap(trainerVariantsOf))());
