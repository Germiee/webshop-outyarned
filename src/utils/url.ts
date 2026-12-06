// Baut Links/Asset-Pfade inkl. base-Pfad (wichtig für GitHub Pages in Unterordnern)
const base = import.meta.env.BASE_URL.replace(/\/$/, '');
export const url = (path = '') => `${base}/${path}`;
