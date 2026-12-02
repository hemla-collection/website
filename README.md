# Hemla Collection website

The website for Hemla Collection: private homes and destination services. It is served by GitHub Pages from the `main` branch at [hemlacollection.com](https://hemlacollection.com).

The site is in English, French, German and Italian. Plain HTML and CSS: GitHub Pages serves the files as they are. A small Python script writes those files from the wording in `content/`.

## Pages

Each exists in all four languages (English at the root, then `fr/`, `de/`, `it/`):

```
index.html                    Home
homes/                        Homes overview
homes/example-home/           Template for one home
destinations/                 Destinations overview
destinations/example/         Template for one destination
experiences/                  Destination services
companies/                    For companies
owners/                       For owners
about/  faq/  contact/
privacy/  imprint/
404.html                      Not-found page (all four languages)
sitemap.xml  robots.txt
```

## Folder structure

```
content/en.json ...   All wording, one file per language (same keys in each)
content/contact-email.txt   The contact address shown on the site (one line)
tools/build.py        Writes every page, 404.html, sitemap.xml and robots.txt
css/site.css          The one stylesheet; every brand token is a CSS custom property
js/menu.js            The mobile menu toggle (the only script)
fonts/                Self-hosted Cormorant Garamond and Jost (SIL Open Font License)
brand/design-system/  Linen & Clay design system and tokens.json
brand/logo/           Final logo files. Use them as they are
images/               Photography, once it exists (see below)
CNAME                 Custom domain for GitHub Pages
```

## Changing text

1. Edit the wording in `content/en.json`, and the same key in `fr.json`, `de.json` and `it.json`.
2. Run `python3 tools/build.py` from the repository folder (Python 3, nothing to install).
3. Commit both the JSON and the regenerated HTML.

Don't edit the generated `.html` files by hand: the next build overwrites them. Page layouts live in `tools/build.py`.

## Adding a home or destination

Copy the example: add a page id and path to `PAGES` in `tools/build.py`, a page function like `page_home_example`, a card on the overview page, and the wording in all four JSON files. Then build.

## Preview locally

```bash
python3 -m http.server
```

Then open http://localhost:8000.

## Replacing a photo slot with a real photo

Pages show drawn placeholders marked "Photo slot". An HTML comment inside each one describes the photo that belongs there (the list is `PHOTOS` in `tools/build.py`).

1. Export the photo as WebP, about 1600px on the long side, under 300 KB, and put it in `images/`.
2. In `tools/build.py`, have that slot render `<img src="images/..." width="..." height="..." alt="...">` instead of the drawn placeholder, with the alt text taken from the content files so each language gets its own.
3. Build and check all four languages.

## Text still to confirm

Lines that need real information show on the page as *[TO CONFIRM: …]*. Find them with:

```bash
grep -rn "TO CONFIRM" content/
```

## Languages

Every page has `lang` set, `hreflang` links between the four versions, and a language switch in the header. When adding a page, add it in all four languages.
