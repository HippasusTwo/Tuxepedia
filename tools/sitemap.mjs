// After the build: write dist/sitemap.xml and dist/robots.txt. Leaves out file and
// category pages (also kept out of search) and redirect pages.
import { readdirSync, readFileSync, writeFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const dist = 'dist';
const base = (process.env.BASE_PATH || '/').replace(/\/?$/, '/');
const site = new URL(base, process.env.SITE_URL || 'https://example.github.io').href;
const skip = /^(file|category|admin|pagefind|_astro|files|data)\//;

const urls = [];
const walk = (dir, rel = '') => {
  for (const name of readdirSync(dir)) {
    const path = join(dir, name);
    if (statSync(path).isDirectory()) {
      const r = rel + name + '/';
      if (!skip.test(r)) walk(path, r);
    } else if (name === 'index.html' && !readFileSync(path, 'utf8').includes('http-equiv="refresh"')) {
      urls.push(new URL(encodeURI(rel), site).href);
    }
  }
};
walk(dist);
urls.sort();

writeFileSync(join(dist, 'sitemap.xml'), `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map((u) => `  <url><loc>${u.replace(/&/g, '&amp;')}</loc></url>`).join('\n')}
</urlset>
`);
writeFileSync(join(dist, 'robots.txt'), `User-agent: *\nDisallow: ${base}admin/\nSitemap: ${site}sitemap.xml\n`);
console.log(`sitemap: ${urls.length} pages`);
