// "/files/<name>" in page text: add the base path, or use the old wiki's copy if missing.
import { existsSync } from 'node:fs';
import { join } from 'node:path';

const PUBLIC_FILES = join(process.cwd(), 'public', 'files');
const WIKI_FILE = 'https://wiki.tuxemon.org/Special:FilePath/';

export function resolveFileSrc(src, base = '/') {
  if (typeof src !== 'string' || !src.startsWith('/files/')) return src;
  const encoded = src.slice('/files/'.length);
  let name;
  try { name = decodeURIComponent(encoded); } catch { name = encoded; }
  if (existsSync(join(PUBLIC_FILES, name))) return base.replace(/\/$/, '') + src;
  return WIKI_FILE + encodeURIComponent(name.replace(/ /g, '_'));
}

/** For HTML produced outside Astro's Markdown pipeline (e.g. marked). */
export function resolveFilesInHtml(html, base = '/') {
  return html.replace(/(<img[^>]*?\ssrc=")(\/files\/[^"]+)/g, (_, pre, src) => pre + resolveFileSrc(src, base));
}
