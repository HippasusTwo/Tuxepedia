// Unused art: files no page uses yet. Sprites and animations of a kind that has a
// natural home elsewhere get their own page, filed under that section (sections.ts
// links them); everything else is left to "Files to sort" on /files/.
import { getCollection } from 'astro:content';
import { fileInfo, type FileEntry, type FileInfo } from './wiki';

export type UnusedKind = {
  slug: string;            // /unused/<slug>/
  kind: string;            // the file kind it collects
  title: string;
  section: string;         // where it's filed (see sections.ts)
  intro: string;
  /** Used even though no page links it (e.g. the game uses it). */
  usedAnyway?: (d: FileEntry['data']) => boolean;
};

export const UNUSED_KINDS: UnusedKind[] = [
  { slug: 'overland-sprites', kind: 'Overland Sprite', title: 'Unused overland sprites', section: 'trainers',
    intro: 'Overland sprites that no trainer, character or other page uses yet.' },
  { slug: 'main-sprites', kind: 'Main Sprite', title: 'Unused main sprites', section: 'items',
    intro: 'Main sprites that no item or other page uses yet.' },
  { slug: 'technique-animations', kind: 'Technique Animation', title: 'Unused technique animations', section: 'techniques',
    intro: 'Technique animations that no technique page uses, and that aren’t marked as used in the game.',
    usedAnyway: (d) => d.other_categories.includes('Used Technique Animation') },
];

/** Kinds with a page of their own, which "Files to sort" leaves out. */
export const HOMED_KINDS = new Set(UNUSED_KINDS.map((k) => k.kind));

/** Files of one kind that nothing uses. */
export async function unusedOfKind(k: UnusedKind): Promise<FileInfo[]> {
  return sortByName((await getCollection('files'))
    .filter((f) => f.data.kinds.includes(k.kind) && !f.data.illustrates.length && !k.usedAnyway?.(f.data)));
}

const sortByName = (fs: FileEntry[]) => fs.map(fileInfo).sort((a, b) => a.name.localeCompare(b.name));
