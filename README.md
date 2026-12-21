# Scientific Intelligence Institute

Website and brand kit for the Scientific Intelligence Institute (SII).
Live at **https://sci-intelligence.org**. Every push to `main` redeploys the site in about a minute.

## What is where

| Folder | What it holds |
|---|---|
| `site/` | The website. This folder is what goes live. |
| `tools/` | Scripts that generate the inner pages from the home page. |
| `brand/` | The brand kit: guidelines PDF, logos, fonts, colours, elements, imagery, templates. Start with `brand/README.txt`. |

## Editing the site

- **Home page:** edit `site/index.html` directly.
- **About, Grand Challenges, Index:** the text lives in `tools/build_pages.py`. Edit it there, then run `python3 tools/build_pages.py`, which rewrites `site/about.html`, `site/challenges.html` and `site/the-index.html`. Edits made directly to those three files are lost on the next build.
- **Header, footer, navigation:** `site/assets/js/site.js` (the `NAV` list and the footer block).
- **Styles:** `site/assets/css/site.css`. Colour and type values match `brand/03_Color/SII_tokens.css`.
- **Preview locally:** `python3 -m http.server 8000 --directory site`, then open http://localhost:8000.

Check the phone width (390 px) before pushing: no single short word alone on a line, no sideways scrolling.

## Brand in one breath

Light Geist headlines; the last word may turn Newsreader italic. One saturated colour, SII Blue `#1848D0`, kept small. The blue dot marks what is live, selected or moving, one per view. Logo by size: full wordmark from 160 px wide, `SII.` from 32 px, `S.` only for 16 to 24 px browser icons. Details in `brand/00_Guidelines/SII_Brand_Guidelines_2026-12.pdf`.

Specimen art is by Kyle for SII: use it within SII materials and ask before passing the files to third parties.
