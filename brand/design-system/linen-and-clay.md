# Linen & Clay

Warm, quiet, tactile. Linen, plaster, walnut and clay in soft daylight with long shadows, with plants and dried stems as accents. Calm and editorial, never busy.

The Hemla logo files live in `brand/logo/`.

## Voice and content

- Few words, concrete nouns: *"Hand-thrown stoneware, 24 cm."* not *"Elevate your space with timeless artisan pieces."*
- Titles name a thing, a place or a material. *Walnut & plaster.* *The clay collection.* *Morning room.*
- Body copy is short: two to four sentences per block, 60 characters per line at most.
- Labels name a category in one to three words: MATERIALS, COLLECTION, STUDIO.
- Sentence case everywhere except labels and buttons, which are uppercase.

## Colour

Use the palette in three tiers and keep the proportions.

| Tier | Tokens | Share of a view | Use |
| --- | --- | --- | --- |
| Base | `linen`, `ghost-pumpkin`, `mushroom-taupe` | ~70% | Page ground, alternate bands, dividers, quiet panels |
| Anchor | `forest-olive`, `chocolate` | ~25% | Colour blocks in split panels, headers, footers |
| Accent | `terracotta` | one element | A button, one numeral, one swatch. Never two in a view |
| Optional deep | `beetroot`, `ripe-fig` | replaces an anchor | Choose per collection *before* designing; never add as a third anchor |

**Contrast rules**

- Dark text on linen, ghost pumpkin and taupe. Body text uses `ink` (12.7:1 on linen); headings use `chocolate` (9.6:1).
- Light text (`linen`) only on olive (8.1:1), chocolate (9.6:1), beetroot (10.3:1) or fig (9.4:1).
- **Never light text on taupe.** On taupe, use `ink` (6.9:1) or `chocolate` (5.2:1). `ink-muted` fails on taupe (2.9:1).
- **Terracotta with linen text is 4.2:1: large text only** (24px+, or 19px+ bold). The same goes for terracotta text on linen. Small labels never go on terracotta.
- Linen and ghost pumpkin are almost the same. Separate them with space or a `divider` hairline, never a bare edge.

## Typography

Two typefaces in total:

- **Display: Cormorant Garamond**, light (300), set very large. A high-contrast serif for section titles, numerals and pull quotes. Tight tracking (−0.02em) at display sizes.
- **Body: Jost**, light (300), at 13–15px with line height 1.75. A clean geometric sans for text, labels and buttons.
- **Labels:** Jost 500, 11px, uppercase, tracked +0.24em.

Both are self-hosted in `fonts/` (WOFF2, latin subset, SIL Open Font License) and declared with `@font-face` at the top of `css/site.css`: Cormorant Garamond 300, 400 and 300 italic; Jost 300, 400 and 500. No third-party font service is used.

Scale: `numeral` 220 · `display-xl` 112 · `display-l` 72 · `title` 40 · `title-italic` 28 · `body` 15 · `body-small` 13 · `label` 11. Use one `display-xl` per page. Below 600px wide, scale display sizes to about 55%.

## Layout

- **Split panels** are the main pattern: a full-bleed photo on one side and a solid anchor block with a label, a title and two sentences on the other. Alternate the photo side from panel to panel. See `SplitPanel`.
- **Generous space.** Sections are `space-8` (160px) apart on desktop and `space-7` on mobile. Block padding is `space-6`. When in doubt, add space instead of a divider.
- **Large faded numerals** mark numbered sections and collections (`SectionNumeral`): Cormorant 300 at 220px, tinted taupe on linen. The terracotta numeral is a view's one accent.
- **Swatch rows** of small circles or squares sit wherever a product or material is described (`SwatchRow`), with a 1px `divider` ring so pale swatches hold their edge.
- Square corners (`radius-none`) everywhere except swatch circles. No drop shadows; depth comes from colour blocks and daylight in the photography.

## Imagery

- **Own photography only.** Reference images are for mood, not for use; never reuse template or stock photos.
- Warm white balance, natural side light, long soft shadows, visible texture (linen weave, plaster, walnut grain, clay).
- Plants and dried stems appear as accents, not subjects.
- Photos are full-bleed inside their panel and never boxed, rounded or framed with a shadow.
- Until photography exists, pages show a drawn placeholder clearly marked *Photo slot*. Ship real photos in its place.

## Logo

The Hemla logo is the name in Cormorant Garamond 600 followed by a round terracotta full stop: *Hemla.* The stop is the brand's one accent, built into the signature.

- **Marks:** the wordmark (primary), the wordmark with COLLECTION in Jost 500 tracked caps (`hemla-wordmark-collection`), the *h.* short mark, a bolder small-size cut, and a favicon on a square `chocolate` tile.
- **Colour:** `chocolate` letters on linen, ghost pumpkin and taupe; `linen` letters on olive, chocolate, beetroot and fig. The stop stays `terracotta`, except on a terracotta ground, where it turns `chocolate`. One-colour versions are all chocolate or all linen.
- **The accent rule:** when the logo is the hero (a cover, a box, a sign), its stop is the view's one accent, so nothing else there is terracotta. In a header or footer the stop is part of the mark and doesn't count.
- **Clear space** is one stop diameter on every side. **Minimum sizes:** wordmark 72px / 18 mm wide, collection lockup 160px / 40 mm, h. mark 32px / 8 mm tall; below that use the small cut.
- On olive and chocolate the stop is low contrast (about 2:1), so keep the mark large there.
- Never recolour the stop, add shadows or outlines, stretch the mark, or retype it. Always use the outlined files.

## Iconography

None is defined. Prefer words and labels to icons. If one is ever needed, use a thin 1px line in `chocolate`, square caps, at the label's size.

## Patterns

| Pattern | Use |
| --- | --- |
| `SplitPanel` | Photo on one side, anchor colour block with text on the other |
| `SectionNumeral` | Large faded numeral with label and title for numbered sections |
| `SwatchRow` | Row of material/colour swatches, circle or square, with names |
| `Label` | Uppercase tracked sans label |
| `Button` | Quiet outline (default) or the terracotta accent, once per view |

Patterns read the tokens in `tokens.json` as CSS custom properties (`var(--linen)`, `var(--space-6)`, …). Use the self-hosted fonts above.
