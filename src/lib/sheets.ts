// Sprite sheets: files with an animation grid (the game's overland sheets: 3 x 4 frames, one row
// per direction). Pages play them (SheetImg); lists and galleries show their first frame.
import { getCollection } from 'astro:content';

export type Sheet = { w: number; h: number; cols: number; rows: number; seq: number[]; fps: number };

const byPath = new Map<string, Sheet>();
for (const f of await getCollection('files')) {
  const a = f.data.animation;
  if (!a?.columns || !f.data.width || !f.data.height) continue;
  const cols = a.columns, rows = a.rows ?? 1;
  const seq = a.sequence?.filter((n) => n >= 0 && n < cols);
  byPath.set(f.data.file, { w: Math.floor(f.data.width / cols), h: Math.floor(f.data.height / rows), cols, rows,
    seq: seq?.length ? seq : [...Array(cols).keys()], fps: a.fps ?? 6 });
}

const base = import.meta.env.BASE_URL.replace(/\/$/, '');
/** The sheet at this address (with or without the site's base path), if it is one. */
export function sheetOf(src?: string | null): Sheet | undefined {
  if (!src) return undefined;
  return byPath.get(base && src.startsWith(base + '/') ? src.slice(base.length) : src);
}

/** An <img> of a sheet's first frame (facing the viewer), cropped with CSS; any other image whole. */
export function frameImg(src: string, alt = '', cls = 'px'): string {
  const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
  const s = sheetOf(src);
  if (!s) return `<img class="${cls}" src="${esc(src)}" alt="${esc(alt)}" loading="lazy" />`;
  return `<img class="${cls} frame" data-frame src="${esc(src)}" alt="${esc(alt)}" loading="lazy" width="${s.w}" height="${s.h}"`
    + ` style="width:${s.w}px;height:${s.h}px;object-fit:none;object-position:${-s.seq[0] * s.w}px 0" />`;
}
