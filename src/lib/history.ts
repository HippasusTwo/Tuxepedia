// Last commit date and author for each content file. Empty without git history.
import { execFileSync } from 'node:child_process';

export type LastEdit = { date: string; author: string };

let cache: Map<string, LastEdit> | undefined;

function load(): Map<string, LastEdit> {
  const map = new Map<string, LastEdit>();
  let out = '';
  try {
    out = execFileSync('git', ['log', '--format=%x1e%aI%x1f%an', '--name-only', '--no-renames', '--', 'src/content'],
      { encoding: 'utf8', maxBuffer: 256 * 1024 * 1024 });
  } catch {
    return map;
  }
  for (const commit of out.split('\x1e').slice(1)) {
    const [head, ...files] = commit.split('\n');
    const [date, author] = head.split('\x1f');
    for (const f of files) if (f && !map.has(f)) map.set(f, { date, author });
  }
  return map;
}

export function lastEdit(filePath?: string): LastEdit | undefined {
  if (!filePath) return undefined;
  cache ??= load();
  return cache.get(filePath.replace(/^\.\//, ''));
}

export const historyUrl = (filePath: string) =>
  `https://github.com/${import.meta.env.PUBLIC_REPO ?? 'OWNER/REPO'}/commits/${import.meta.env.PUBLIC_BRANCH || 'master'}/${filePath.replace(/^\.\//, '')}`;
