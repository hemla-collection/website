#!/usr/bin/env python3
"""Build the Hemla Collection website.

Wording lives in content/<lang>.json; this file holds the page layouts.
The contact address is read from content/contact-email.txt (one line).
Run from the repository root:

    python3 tools/build.py

It writes plain HTML files (index.html, homes/index.html, fr/..., 404.html),
sitemap.xml and robots.txt. Commit the output: GitHub Pages serves the files
as they are, with no build step on GitHub.
"""

import html
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://hemlacollection.com/"
YEAR = "2026"

_email_file = ROOT / "content" / "contact-email.txt"
EMAIL = _email_file.read_text(encoding="utf-8").strip() if _email_file.exists() else ""

LANGS = ["en", "fr", "de", "it"]
LANG_DIR = {"en": "", "fr": "fr/", "de": "de/", "it": "it/"}
LANG_NAME = {"en": "English", "fr": "Français", "de": "Deutsch", "it": "Italiano"}
LOCALE = {"en": "en_GB", "fr": "fr_FR", "de": "de_DE", "it": "it_IT"}

# Page id -> path under the language folder. Every page exists in every language.
PAGES = {
    "home": "",
    "homes": "homes/",
    "home_example": "homes/example-home/",
    "destinations": "destinations/",
    "destination_example": "destinations/example/",
    "experiences": "experiences/",
    "companies": "companies/",
    "owners": "owners/",
    "about": "about/",
    "faq": "faq/",
    "contact": "contact/",
    "privacy": "privacy/",
    "imprint": "imprint/",
}
MAIN_NAV = ["homes", "destinations", "experiences", "companies", "owners", "contact"]
FOOTER_NAV = ["about", "faq", "contact", "privacy", "imprint"]

# What each photo slot should show (for whoever swaps in the real photo).
PHOTOS = {
    "home-hero": "a Hemla home in its landscape at golden hour, a long table set outside or a lit window, warm side light.",
    "home-homes": "a living room laid out for a group: deep sofas, linen, a long low table, late afternoon light.",
    "home-companies": "a team around a long table in a home, mid-conversation, natural light, faces soft or turned away.",
    "home-owners": "an empty, prepared room: made beds, folded linen, a window onto the view.",
    "card-home": "the example home from outside, or its main room.",
    "home-example-wide": "the example home: its main room or terrace, wide, in daylight.",
    "home-example-arranged": "a detail of a stay being prepared: a table set for dinner, or a car arriving at the door.",
    "card-destination": "a landscape typical of the example destination.",
    "destination-wide": "the example destination: landscape, village or coast, wide, warm light.",
    "exp-arrival": "a car at the door of a home, or a driver loading luggage, early evening.",
    "exp-activities": "people walking a trail, skiing or at a vineyard, seen from behind, wide landscape.",
    "exp-dining": "a private chef plating at a kitchen island, or a long dinner table by candlelight.",
    "exp-groups": "a team retreat: notebooks and coffee on a long table in a bright room.",
    "exp-celebrations": "a celebration table: glasses, flowers and dried stems, warm evening light.",
    "companies-wide": "a meeting set up in a home: a long table, chairs, a window onto the landscape.",
    "owners-wide": "a well-kept estate or house exterior, quiet, in soft daylight.",
    "about-wide": "a group gathered around one table, seen from a distance, warm evening light.",
}

PHOTO_SVG = """<svg viewBox="0 0 400 440" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">
        <rect class="ps-ground" width="400" height="440"/>
        <polygon class="ps-light" points="0,0 230,0 60,440 0,440"/>
        <rect class="ps-floor" y="330" width="400" height="110"/>
        <polygon class="ps-shadow" points="205,350 285,350 400,410 400,440 330,440"/>
        <path class="ps-stem" d="M245 262 Q 225 180 205 112 M245 262 Q 236 170 227 87 M245 262 Q 248 175 251 102 M245 262 Q 258 190 271 122"/>
        <path class="ps-vessel" d="M222 262 h46 q4 18 22 40 q14 22 4 46 h-98 q-10 -24 4 -46 q18 -22 22 -40 z"/>
        <path class="ps-vessel-shade" d="M245 262 h23 q4 18 22 40 q14 22 4 46 h-49 z"/>
        <rect class="ps-cloth" x="90" y="310" width="96" height="20"/>
      </svg>"""

TBC = re.compile(r"\[TO CONFIRM(?::[^\]]*)?\]")


def tx(s):
    """Escape text and mark [TO CONFIRM: ...] placeholders."""
    s = html.escape(s, quote=False)
    return TBC.sub(lambda m: '<span class="tbc">' + m.group(0) + "</span>", s)


def attr(s):
    return html.escape(s, quote=True)


def plain(s):
    """Text for meta tags: no placeholders."""
    return TBC.sub("", s).strip()


def email_link(cls=""):
    if not EMAIL:
        return '<span class="tbc">[TO CONFIRM: email address]</span>'
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="mailto:{attr(EMAIL)}">{tx(EMAIL)}</a>'


class Page:
    def __init__(self, lang, pid, c):
        self.lang, self.pid, self.c = lang, pid, c
        self.path = LANG_DIR[lang] + PAGES[pid]
        self.p = "../" * self.path.count("/")

    def href(self, pid, lang=None):
        """Relative link from this page to page `pid` (in `lang`)."""
        return self.p + LANG_DIR[lang or self.lang] + PAGES[pid]

    def mailto(self, subject_key="mail_subject"):
        c = self.c["common"]
        return "mailto:%s?subject=%s&body=%s" % (
            EMAIL, quote(c[subject_key]), quote(c["mail_body"]))


# ---------------------------------------------------------------- blocks

def photo(key, cls=""):
    return f"""<div class="photo {cls}">
      <!-- Photo slot. Intended photo: {PHOTOS[key]}
           Replace the svg and the tag with <img src="images/..." width="..." height="..." alt="..."> (see README). -->
      {PHOTO_SVG}
      <span class="slot-tag label">{{slot}}</span>
    </div>"""


def hero(s, big=False):
    cls = "display-xl" if big else "display-l"
    lead = f'\n      <p class="lead">{tx(s["lead"])}</p>' if s.get("lead") else ""
    return f"""<section class="hero band-tight stack">
      <p class="label muted">{tx(s["label"])}</p>
      <h1 class="{cls}">{tx(s["h1"])}</h1>{lead}
    </section>"""


def head_block(s, hid):
    out = f'<p class="label muted">{tx(s["label"])}</p>\n        <h2 class="display-l" id="{hid}">{tx(s["title"])}</h2>'
    if s.get("intro"):
        out += f'\n        <p>{tx(s["intro"])}</p>'
    return f'<div class="section-head stack">\n        {out}\n      </div>'


def link_btn(text, href):
    return f'<a class="btn" href="{attr(href)}">{tx(text)}</a>'


def split(s, hid, photo_key, tone="tone-olive", reverse=False, href=None):
    dark = tone != "tone-alt"
    paras = s["text"] if isinstance(s["text"], list) else [s["text"]]
    body = "\n        ".join(f"<p>{tx(x)}</p>" for x in paras)
    link = ""
    if href and s.get("link"):
        link = "\n        " + link_btn(s["link"], href)
    cls = "split" + (" reverse" if reverse else "")
    return f"""<section class="{cls}" aria-labelledby="{hid}">
      {photo(photo_key)}
      <div class="split-block {tone}{' on-dark' if dark else ''}">
        <p class="label">{tx(s["label"])}</p>
        <h2 class="title" id="{hid}">{tx(s["title"])}</h2>
        {body}{link}
      </div>
    </section>"""


def item_list(items, cls):
    lis = "\n        ".join(
        f'<li><h3 class="title-s">{tx(i["title"])}</h3><p>{tx(i["text"])}</p></li>' for i in items)
    return f'<ul class="{cls}">\n        {lis}\n      </ul>'


def rows(s, hid, href=None, tone=""):
    link = f"\n      {link_btn(s['link'], href)}" if href and s.get("link") else ""
    return f"""<section class="band stack-l {tone}" aria-labelledby="{hid}">
      {head_block(s, hid)}
      {item_list(s["items"], "rows")}{link}
    </section>"""


def grid(s, hid, tone=""):
    return f"""<section class="band stack-l {tone}" aria-labelledby="{hid}">
      {head_block(s, hid)}
      {item_list(s["items"], "grid4")}
    </section>"""


def cards(s, hid, items):
    """items: list of (photo_key, href, card dict with label/title/text)."""
    lis = []
    for key, href, c in items:
        lis.append(f"""<li>
          <a class="card" href="{attr(href)}">
            {photo(key, "photo-card")}
            <span class="label muted">{tx(c["label"])}</span>
            <span class="title">{tx(c["title"])}</span>
            <span class="card-text">{tx(c["text"])}</span>
          </a>
        </li>""")
    return f"""<section class="band stack-l" aria-labelledby="{hid}">
      {head_block(s, hid)}
      <ul class="cards">
        {"".join(lis)}
      </ul>
    </section>"""


def facts(s, hid, extra=None):
    rows_ = [(i["term"], tx(i["value"])) for i in s["items"]]
    if extra:
        rows_ += extra
    dl = "\n        ".join(
        f'<div><dt class="label muted">{tx(t)}</dt><dd>{v}</dd></div>' for t, v in rows_)
    return f"""<section class="band-tight stack-l" aria-labelledby="{hid}">
      <h2 class="title" id="{hid}">{tx(s["title"])}</h2>
      <dl class="facts">
        {dl}
      </dl>
    </section>"""


def prose(s, hid, tone=""):
    paras = "\n        ".join(f"<p>{tx(x)}</p>" for x in s["text"])
    return f"""<section class="band prose {tone}" aria-labelledby="{hid}">
      <p class="label muted">{tx(s["label"])}</p>
      <h2 class="title" id="{hid}">{tx(s["title"])}</h2>
      <div class="stack">
        {paras}
      </div>
    </section>"""


def legal(sections):
    out = []
    for n, s in enumerate(sections):
        paras = "\n        ".join(f"<p>{x}</p>" for x in s["text"])
        out.append(f"""<section aria-labelledby="l{n}" class="stack">
        <h2 class="title-s" id="l{n}">{tx(s["title"])}</h2>
        {paras}
      </section>""")
    return '<div class="band-tight legal stack-l">\n      ' + "\n      ".join(out) + "\n    </div>"


def cta(pg, s, subject_key="mail_subject"):
    return f"""<section class="band tone-alt stack" aria-labelledby="cta">
      <h2 class="display-l" id="cta">{tx(s["title"])}</h2>
      <p class="lead">{tx(s["text"])}</p>
      {link_btn(s["button"], pg.mailto(subject_key))}
    </section>"""


# ---------------------------------------------------------------- pages

def page_home(pg, t):
    c = t["home"]
    return "\n    ".join([
        hero(c["hero"], big=True),
        photo("home-hero", "photo-wide"),
        split(c["homes"], "h-homes", "home-homes", "tone-olive", href=pg.href("homes")),
        rows(c["services"], "h-services", href=pg.href("experiences")),
        split(c["companies"], "h-companies", "home-companies", "tone-chocolate", reverse=True, href=pg.href("companies")),
        split(c["owners"], "h-owners", "home-owners", "tone-alt", href=pg.href("owners")),
        grid(t["promises"], "h-promises"),
        cta(pg, t["cta"]),
    ])


def page_homes(pg, t):
    c = t["homes"]
    return "\n    ".join([
        hero(c["hero"]),
        cards(c["list"], "h-list", [("card-home", pg.href("home_example"), c["card"])]),
        cta(pg, t["cta"]),
    ])


def page_home_example(pg, t):
    c = t["home_example"]
    return "\n    ".join([
        hero(c["hero"]),
        photo("home-example-wide", "photo-wide"),
        facts(c["facts"], "h-facts"),
        prose(c["house"], "h-house"),
        split(c["arranged"], "h-arranged", "home-example-arranged", "tone-olive", href=pg.href("experiences")),
        cta(pg, c["cta"]),
    ])


def page_destinations(pg, t):
    c = t["destinations"]
    return "\n    ".join([
        hero(c["hero"]),
        cards(c["list"], "h-list", [("card-destination", pg.href("destination_example"), c["card"])]),
        cta(pg, t["cta"]),
    ])


def page_destination_example(pg, t):
    c = t["destination_example"]
    return "\n    ".join([
        hero(c["hero"]),
        photo("destination-wide", "photo-wide"),
        prose(c["place"], "h-place"),
        cards(c["homes"], "h-homes", [("card-home", pg.href("home_example"), t["homes"]["card"])]),
        prose(c["arrange"], "h-arrange", "tone-alt"),
        facts(c["getting_there"], "h-getting"),
        cta(pg, t["cta"]),
    ])


def page_experiences(pg, t):
    c = t["experiences"]
    keys = ["exp-arrival", "exp-activities", "exp-dining", "exp-groups", "exp-celebrations"]
    tones = ["tone-olive", "tone-chocolate", "tone-alt", "tone-olive", "tone-chocolate"]
    blocks = [hero(c["hero"])]
    for n, s in enumerate(c["items"]):
        href = pg.href("companies") if n == 3 else None
        blocks.append(split(s, f"h-exp{n}", keys[n], tones[n], reverse=n % 2 == 1, href=href))
    blocks.append(cta(pg, t["cta"]))
    return "\n    ".join(blocks)


def page_companies(pg, t):
    c = t["companies"]
    return "\n    ".join([
        hero(c["hero"]),
        photo("companies-wide", "photo-wide"),
        grid(c["included"], "h-included"),
        rows(c["occasions"], "h-occasions", tone="tone-alt"),
        cta(pg, c["cta"], "mail_subject_companies"),
    ])


def page_owners(pg, t):
    c = t["owners"]
    return "\n    ".join([
        hero(c["hero"]),
        photo("owners-wide", "photo-wide"),
        prose(c["keep"], "h-keep"),
        rows(c["care"], "h-care", tone="tone-alt"),
        cta(pg, c["cta"], "mail_subject_owners"),
    ])


def page_about(pg, t):
    c = t["about"]
    return "\n    ".join([
        hero(c["hero"]),
        photo("about-wide", "photo-wide"),
        prose(c["both"], "h-both"),
        grid(t["promises"], "h-promises", "tone-alt"),
        cta(pg, t["cta"]),
    ])


def page_faq(pg, t):
    c = t["faq"]
    items = "\n      ".join(
        f'<details><summary class="title-s">{tx(i["q"])}</summary><p>{tx(i["a"])}</p></details>'
        for i in c["items"])
    return "\n    ".join([
        hero(c["hero"]),
        f'<section class="band-tight faq" aria-label="{attr(c["hero"]["h1"])}">\n      {items}\n    </section>',
        cta(pg, t["cta"]),
    ])


def page_contact(pg, t):
    c = t["contact"]
    lis = "".join(f"<li>{tx(x)}</li>" for x in c["include"]["items"])
    return "\n    ".join([
        hero(c["hero"]),
        f"""<section class="band-tight stack-l" aria-labelledby="h-mail">
      <h2 class="visually-hidden" id="h-mail">{tx(c["email_label"])}</h2>
      <p class="mail">{email_link()}</p>
      <div class="stack">
        <p class="label muted">{tx(c["include"]["label"])}</p>
        <ul class="ticks">{lis}</ul>
      </div>
      {link_btn(c["button"], pg.mailto())}
    </section>""",
    ])


def page_privacy(pg, t):
    c = t["privacy"]
    gh = f'<a href="{attr(c["github_privacy_url"])}">{tx(c["github_privacy_text"])}</a>'
    secs = []
    for s in c["sections"]:
        text = [tx(x).replace("{github_privacy}", gh).replace("{email}", email_link()) for x in s["text"]]
        secs.append({"title": s["title"], "text": text})
    return "\n    ".join([hero(c["hero"]), legal(secs)])


def page_imprint(pg, t):
    c = t["imprint"]
    return "\n    ".join([
        hero(c["hero"]),
        facts(c["facts"], "h-facts", extra=[(c["email_term"], email_link())]),
    ])


RENDER = {
    "home": page_home, "homes": page_homes, "home_example": page_home_example,
    "destinations": page_destinations, "destination_example": page_destination_example,
    "experiences": page_experiences, "companies": page_companies, "owners": page_owners,
    "about": page_about, "faq": page_faq, "contact": page_contact,
    "privacy": page_privacy, "imprint": page_imprint,
}


# ---------------------------------------------------------------- shell

def fonts_preload(p):
    return "".join(
        f'\n  <link rel="preload" href="{p}fonts/{f}" as="font" type="font/woff2" crossorigin>'
        for f in ("jost-latin-300-normal.woff2", "cormorant-garamond-latin-300-normal.woff2"))


def head(pg, title, desc, extra_head="", alternates=True):
    p = pg.p
    alt = ""
    if alternates:
        alt = f'\n  <link rel="canonical" href="{SITE}{pg.path}">'
        for l in LANGS:
            alt += f'\n  <link rel="alternate" hreflang="{l}" href="{SITE}{LANG_DIR[l]}{PAGES[pg.pid]}">'
        alt += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}{PAGES[pg.pid]}">'
    url = f'\n  <meta property="og:url" content="{SITE}{pg.path}">' if alternates else ""
    return f"""<!doctype html>
<html lang="{pg.lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">{extra_head}
  <script>document.documentElement.classList.add("js");</script>
  <!-- Generated by tools/build.py from content/{pg.lang}.json. Edit those, then run: python3 tools/build.py -->
  <title>{attr(title)}</title>
  <meta name="description" content="{attr(desc)}">{alt}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Hemla Collection">
  <meta property="og:title" content="{attr(title)}">
  <meta property="og:description" content="{attr(desc)}">{url}
  <meta property="og:image" content="{SITE}og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Hemla.">
  <meta property="og:locale" content="{LOCALE[pg.lang]}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
  <link rel="icon" href="{p}favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="{p}apple-touch-icon.png">{fonts_preload(p)}
  <link rel="stylesheet" href="{p}css/site.css">
  <script src="{p}js/menu.js" defer></script>
</head>"""


def nav_link(pg, pid, label):
    cur = ""
    if pg.pid == pid:
        cur = ' aria-current="page"'
    elif PAGES[pid] and PAGES[pg.pid].startswith(PAGES[pid]):
        cur = ' aria-current="true"'
    return f'<li><a href="{pg.href(pid)}"{cur}>{tx(label)}</a></li>'


def header(pg, c):
    main = "".join(nav_link(pg, pid, c["nav"][pid]) for pid in MAIN_NAV)
    langs = ""
    for l in LANGS:
        cur = ' aria-current="page"' if l == pg.lang else ""
        langs += (f'<li><a href="{pg.href(pg.pid, l)}" lang="{l}" hreflang="{l}"{cur}>'
                  f'<span class="label">{l.upper()}</span><span class="visually-hidden"> {LANG_NAME[l]}</span></a></li>')
    return f"""<body>
  <a class="skip" href="#main">{tx(c["skip"])}</a>
  <header class="site-header">
    <a class="home" href="{pg.href("home")}"><img src="{pg.p}brand/logo/hemla-wordmark.svg" width="129" height="34" alt="{attr(c["home_alt"])}"></a>
    <button class="menu-btn label" type="button" aria-expanded="false" aria-controls="site-nav" data-open="{attr(c["menu"])}" data-close="{attr(c["close"])}">{tx(c["menu"])}</button>
    <div class="nav-wrap" id="site-nav">
      <nav class="main-nav" aria-label="{attr(c["nav_main"])}"><ul>{main}</ul></nav>
      <nav class="lang" aria-label="{attr(c["nav_lang"])}"><ul>{langs}</ul></nav>
    </div>
  </header>"""


def footer(pg, c):
    links = "".join(nav_link(pg, pid, c["nav"][pid]) for pid in FOOTER_NAV)
    return f"""<footer class="site-footer on-dark">
    <img src="{pg.p}brand/logo/hemla-h-mark-mono-light.svg" width="35" height="44" alt="">
    <div class="stack-s">
      <p class="title-s">{tx(c["tagline"])}</p>
      <nav aria-label="{attr(c["nav_footer"])}"><ul>{links}</ul></nav>
    </div>
    <div class="meta">
      {email_link()}
      <p>© {YEAR} Hemla Collection</p>
    </div>
  </footer>
</body>
</html>
"""


def build_page(lang, pid, t):
    pg = Page(lang, pid, t)
    c = t[pid]
    body = RENDER[pid](pg, t).replace("{slot}", tx(t["common"]["photo_slot"]))
    out = (head(pg, c["title"], plain(c["description"])) + "\n"
           + header(pg, t["common"]) + "\n"
           + f'  <main id="main">\n    {body}\n  </main>\n  '
           + footer(pg, t["common"]))
    dest = ROOT / pg.path / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding="utf-8")


def build_404(content):
    t = content["en"]
    pg = Page("en", "home", t)
    base = """
  <meta name="robots" content="noindex">
  <script>
    (function () {
      var b = document.createElement("base");
      b.href = location.pathname.indexOf("/website/") === 0 ? "/website/" : "/";
      document.head.appendChild(b);
    })();
  </script>"""
    c = t["notfound"]
    rows_ = ""
    for l in LANGS:
        n = content[l]["notfound"]
        rows_ += (f'\n        <li lang="{l}"><span class="label">{l.upper()}</span>'
                  f'<span>{tx(n["text"])} <a href="{LANG_DIR[l]}">{tx(n["link"])}</a></span></li>')
    out = (head(pg, c["title"], c["description"], extra_head=base, alternates=False) + "\n"
           + header(pg, t["common"]) + "\n"
           + f"""  <main id="main">
    <section class="band notfound stack-l">
      <h1 class="display-l">{tx(c["h1"])}</h1>
      <ul>{rows_}
      </ul>
    </section>
  </main>
  """ + footer(pg, t["common"]))
    # Served at any missing URL: no nav item is current.
    out = out.replace(' aria-current="page"', "")
    (ROOT / "404.html").write_text(out, encoding="utf-8")


def build_sitemap():
    urls = []
    for path in PAGES.values():
        for l in LANGS:
            alts = "".join(
                f'\n    <xhtml:link rel="alternate" hreflang="{a}" href="{SITE}{LANG_DIR[a]}{path}"/>' for a in LANGS)
            urls.append(f"  <url>\n    <loc>{SITE}{LANG_DIR[l]}{path}</loc>{alts}\n  </url>")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")


def main():
    content = {l: json.loads((ROOT / "content" / f"{l}.json").read_text(encoding="utf-8")) for l in LANGS}
    n = 0
    for l in LANGS:
        for pid in PAGES:
            build_page(l, pid, content[l])
            n += 1
    build_404(content)
    build_sitemap()
    print(f"Built {n} pages, 404.html, sitemap.xml and robots.txt.")
    if not EMAIL:
        print("Note: content/contact-email.txt is missing, so pages show [TO CONFIRM: email address].")


if __name__ == "__main__":
    main()
