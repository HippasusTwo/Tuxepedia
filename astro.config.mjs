import { defineConfig } from 'astro/config';

// On GitHub Pages a project site lives under /<repo>/. The deploy workflow
// passes that path in BASE_PATH; locally it's just '/'.
export default defineConfig({
  site: process.env.SITE_URL || 'https://example.github.io',
  base: process.env.BASE_PATH || '/',
  trailingSlash: 'always',
});
