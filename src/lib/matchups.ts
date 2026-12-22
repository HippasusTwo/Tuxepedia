// How much damage a monster takes from each element, worked out from its own elements:
// the multipliers for its elements are multiplied together, as in the game.
import type { CollectionEntry } from 'astro:content';
import { slugify } from './resolve';

export type Matchup = { element: string; multiplier: number };
export type Matchups = { weak: Matchup[]; neutral: Matchup[]; resistant: Matchup[] };

/** `attackers` are the elements to check; undefined for a monster with no elements. */
export function matchupsOf(elements: string[], attackers: string[], types: CollectionEntry<'types'>[]): Matchups | undefined {
  if (!elements.length) return undefined;
  const byId = new Map(types.map((t) => [t.id, t.data]));
  const has = (xs: string[] | undefined, el: string) => (xs ?? []).some((x) => slugify(x) === slugify(el));
  const all = [...attackers].sort((a, b) => a.localeCompare(b)).map((element) => {
    const t = byId.get(slugify(element));
    const multiplier = elements.reduce((n, el) =>
      n * (has(t?.more_damage_against, el) ? 2 : has(t?.less_damage_against, el) ? 0.5 : 1), 1);
    return { element, multiplier };
  });
  return {
    weak: all.filter((m) => m.multiplier > 1).sort((a, b) => b.multiplier - a.multiplier),
    neutral: all.filter((m) => m.multiplier === 1),
    resistant: all.filter((m) => m.multiplier < 1).sort((a, b) => a.multiplier - b.multiplier),
  };
}
