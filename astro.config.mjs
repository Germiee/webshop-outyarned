import { defineConfig } from 'astro/config';

// GitHub Pages: https://DEIN-NAME.github.io/REPO-NAME/
// -> site = https://DEIN-NAME.github.io, base = /REPO-NAME
// Eigene Domain oder User-Page (DEIN-NAME.github.io): base weglassen.
export default defineConfig({
  site: 'https://Outyarned.github.io',
  base: '/webshop',
});
