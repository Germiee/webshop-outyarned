# Webshop mit Astro

## Struktur
- `src/utils/site.ts` – Firmenname, Claim, Navigation
- `src/layouts/Layout.astro` – Rahmen (Header, Footer, Cookie-Banner)
- `src/pages/*.astro` – eine Datei = eine Seite (Dateiname = URL)
- `src/styles/global.css` – Design
- `public/img/` – Logos/Bilder (Pfad im Code: `url('img/datei.svg')`)

## Lokal arbeiten
    npm install
    npm run dev        # http://localhost:4321/webshop/
    npm run build      # erzeugt dist/

## GitHub Pages
1. In `astro.config.mjs` `site` (https://DEIN-NAME.github.io) und `base` (/REPO-NAME) setzen.
2. Repo auf GitHub anlegen und pushen (siehe Chat-Anleitung).
3. Repo -> Settings -> Pages -> Source: **GitHub Actions**.
4. Jeder Push auf `main` baut und veröffentlicht automatisch.

## React einbinden (optional)
    npx astro add react
Dann Komponente z. B. `Cart.tsx` schreiben und in einer Seite mit `<Cart client:load />` einbinden.
