# Hemla Collection website

The website for Hemla Collection: quiet homewares in linen, plaster, walnut and clay, made in small runs. It is served by GitHub Pages from the `main` branch at [hemlacollection.com](https://hemlacollection.com).

This first version is a holding page in English, French, German and Italian, plus a 404 page. Plain HTML and CSS, no build step: GitHub Pages serves the files as they are.

## Folder structure

```
index.html            English holding page (default)
fr/ de/ it/           French, German and Italian versions
404.html              Not-found page, served by GitHub Pages for any missing path
css/site.css          The one stylesheet; every brand token is a CSS custom property on :root
brand/design-system/  Linen & Clay design system (linen-and-clay.md) and tokens.json
brand/logo/           Final logo files. Use them as they are
images/               Photography, once it exists (see below)
favicon.svg           Favicon; favicon-32.png and apple-touch-icon.png are rendered from it
og-image.png          Social preview image (1200 × 630)
CNAME                 Custom domain for GitHub Pages
.nojekyll             Tells GitHub Pages to serve the files without Jekyll
```

All links and asset paths are relative (`css/site.css`, `../css/site.css`), so the site also works at `hemla-collection.github.io/website/`. The 404 page sets its own base path because GitHub Pages serves it at whatever URL was missing.

## Preview locally

From the repository folder:

```bash
python3 -m http.server
```

Then open http://localhost:8000. The 404 page is at http://localhost:8000/404.html.

## Replacing a photo slot with a real photo

Each page shows a drawn placeholder marked "Photo slot". An HTML comment above it describes the photo that belongs there.

1. Export the photo as WebP (and a JPG fallback if you like), about 1600px on the long side, under 300 KB.
2. Put it in `images/`, named for what it shows, e.g. `images/materials-still-life.webp`.
3. Replace the `<svg>` and the `<span class="slot-tag">` inside `.split-photo` with:

   ```html
   <img src="images/materials-still-life.webp" width="1600" height="1760"
        alt="Folded linen and a clay vessel on a walnut bench" loading="eager">
   ```

   On the language pages the path starts with `../` (`../images/...`). Use the photo's real width and height, and write the alt text in that page's language.
4. Do the same on all four language pages.

## Languages

Each language is a full copy of the page with `lang` set, `hreflang` links between them, and a language switch in the header. When adding a page, add it in all four languages.
