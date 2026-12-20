// @ts-check
import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';
import sitemap from '@astrojs/sitemap';
import { readFileSync } from 'node:fs';

// Only indexable (golden) /can/ pages go in the sitemap; the rest are noindex
// Pages that 301 elsewhere (public/_redirects) must not be listed in the sitemap
const redirected = new Set(readFileSync(new URL('./public/_redirects', import.meta.url), 'utf8')
  .split('\n').map((l) => l.trim().split(/\s+/)[0]).filter((x) => x && x.startsWith('/'))
  .map((x) => 'https://libreaideck.com' + (x.endsWith('/') ? x : x + '/')));
const goldenCan = new Set(readFileSync(new URL('./golden-can-urls.txt', import.meta.url), 'utf8').split('\n').map((s) => s.trim()).filter(Boolean));

// lastmod = build date, so Google knows pages changed when we deploy
const buildDate = new Date().toISOString().slice(0, 10);

// https://astro.build/config
export default defineConfig({
  trailingSlash: "always",
  site: 'https://libreaideck.com',
  vite: {
    plugins: [tailwindcss()],
  },
  integrations: [
    sitemap({
      filter: (page) =>
        !redirected.has(page) &&
        !page.includes("/best-offline-ai-for-8gb-vram/") &&
        !page.endsWith("/vram/4gb/") &&
        (!/\/can\/[^/]+\/$/.test(page) || goldenCan.has(page)),
      serialize(item) {
        item.lastmod = buildDate;
        return item;
      },
    }),
  ],
});
