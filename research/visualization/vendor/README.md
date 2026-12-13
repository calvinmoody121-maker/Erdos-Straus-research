# Vendored libraries

These files let `../index.html` work offline and when opened straight from disk (`file://`), with no CDN.

| File | Source | License |
| --- | --- | --- |
| `three-bundle.min.js` | three.js 0.170.0 (`three`, `OrbitControls`, `CSS2DRenderer`), bundled into one classic script that sets `window.THREE` and `window.THREE_ADDONS` | MIT, `LICENSE-three.txt` |
| `katex/` | KaTeX 0.16.11 `dist/` (CSS, JS, auto-render, fonts) | MIT, `LICENSE-katex.txt` |

`three-bundle.min.js` is a classic script, not an ES module. Browsers refuse ES-module imports of local files opened via `file://`, but they allow classic `<script src>`.

To rebuild (Node 22; built 2026-12-13):

```sh
npm install three@0.170.0 katex@0.16.11 esbuild@0.24.2
npx esbuild three-bundle-entry.js --bundle --format=iife --minify --target=es2020 --outfile=three-bundle.min.js
```
