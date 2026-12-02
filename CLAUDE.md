# CLAUDE.md

## Brand

- The design system in `brand/design-system/` (`linen-and-clay.md`, `tokens.json`) is the source of truth for colour, type, layout and imagery. Follow it exactly.
- Use the logo files in `brand/logo/` as they are. Never redraw, recolour or retype the logo.
- One terracotta element per view, and the logo's full stop counts. Buttons are the quiet outline.
- Never light text on taupe. Terracotta with text only at 24px and up.

## Tone

- Few words, concrete nouns. Titles name a thing, a place or a material.
- Sentence case, except labels and buttons, which are uppercase.
- Don't invent facts: no prices, homes, destinations, partners, opening hours or testimonials. Use [TO CONFIRM: ...] instead.

## Language

- The site is in English (root), French (`fr/`), German (`de/`) and Italian (`it/`). Every page exists in all four, with `lang`, `hreflang` links and the same structure.

## Code

- Plain HTML and CSS, no framework. Vanilla JS only where needed.
- Wording lives in `content/<lang>.json`; layouts in `tools/build.py`. Run `python3 tools/build.py` and commit the output. Never hand-edit generated HTML.
- Fonts are self-hosted in `fonts/`; no third-party requests.
- One stylesheet, `css/site.css`. Use the custom properties; no raw colour values in HTML.
- Relative paths only (`css/site.css`, `../css/site.css`), never root-absolute.
- Semantic HTML: one `h1` per page, a skip link, visible focus, `prefers-reduced-motion` respected.
- Every page has a unique `<title>`, a meta description and Open Graph tags.
- Photos go in `images/` as optimised WebP or JPG, with width, height and alt text.
- Commit in small, clearly named steps. Nothing internal (decisions, approvals, pricing, plans) goes in this repo.
