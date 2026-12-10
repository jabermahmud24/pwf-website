#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds the People's Welfare Foundation website into ./docs

    python3 src/build.py

English pages go in docs/, Bengali pages in docs/bn/.
Photos and PDFs live in docs/media/. Any file not downloaded yet is linked
from the old website instead, so the site still works (run
`python3 src/fetch_media.py` to download them).
"""
import datetime
import html
import json
import os
import shutil
import sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(__file__))
import content as C  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs")
OLD_SITE = "https://peopleswelfarefoundation.org/"

# Where the site will finally live. Used for canonical links and the sitemap.
SITE_URL = os.environ.get("PWF_SITE_URL", "https://peopleswelfarefoundation.org").rstrip("/")
# Path the site is served from: "/" on its own domain, "/<repo>/" on <user>.github.io/<repo>/
BASE_PATH = os.environ.get("PWF_BASE_PATH", "/")
# If docs/CNAME names a custom domain, use it.
_cname = os.path.join(OUT, "CNAME")
if os.path.exists(_cname):
    with open(_cname, encoding="utf-8") as _f:
        _domain = _f.read().strip()
    if _domain:
        SITE_URL = "https://" + _domain
        BASE_PATH = "/"

LANGS = ["en", "bn"]
YEAR = datetime.date.today().year
BN_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")

MANIFEST = {}  # old path -> new path under docs/
VARIANTS = {}  # "thumbs"/"medium"/"avatars" -> set of new paths that need that size


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def e(s):
    return html.escape(str(s), quote=True)


class Ctx:
    def __init__(self, lang, slug):
        self.lang = lang
        self.slug = slug
        self.root = "" if lang == "en" else "../"   # path back to docs/ root

    def t(self, d):
        if isinstance(d, dict):
            return d[self.lang]
        return d

    def num(self, s):
        return str(s).translate(BN_DIGITS) if self.lang == "bn" else str(s)

    def page(self, slug, anchor=""):
        name = "index.html" if slug == "index" else f"{slug}.html"
        return f"{name}{('#' + anchor) if anchor else ''}"

    def other_lang_href(self):
        name = "index.html" if self.slug in ("index", "404") else f"{self.slug}.html"
        return f"bn/{name}" if self.lang == "en" else f"../{name}"

    def asset(self, path):
        return self.root + "assets/" + path

    def media(self, old, kind="img", rename=None):
        """Return a URL for a file from the old site: local copy if downloaded, else the old URL."""
        old = old.lstrip("./").lstrip("/")
        while old.startswith("../"):
            old = old[3:]
        base = rename or os.path.basename(old).replace(" ", "-")
        sub = "docs" if kind == "doc" else "img"
        new = f"media/{sub}/{base}"
        MANIFEST[old] = new
        if os.path.exists(os.path.join(OUT, new)):
            return self.root + new
        return OLD_SITE + quote(old)

    def _variant(self, old, kind):
        """A smaller copy of a photo (made by fetch_media.py) if it exists, else the original."""
        full = self.media(old)
        clean = old.lstrip("./").lstrip("/")
        while clean.startswith("../"):
            clean = clean[3:]
        VARIANTS.setdefault(kind, set()).add(MANIFEST[clean])
        base = os.path.splitext(os.path.basename(clean).replace(" ", "-"))[0] + ".jpg"
        vpath = f"media/{kind}/{base}"
        if os.path.exists(os.path.join(OUT, vpath)):
            return self.root + vpath
        return full

    def thumb(self, old):
        """About 720px wide, for grids and cards."""
        return self._variant(old, "thumbs")

    def medium(self, old):
        """About 1100px wide, for the slideshow and large pictures."""
        return self._variant(old, "medium")

    def avatar(self, old):
        """Small square, for portraits."""
        return self._variant(old, "avatars")


# ---------------------------------------------------------------------------
# icons (inline SVG, stroke-based)
# ---------------------------------------------------------------------------
_ICON = {
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
    "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "left": '<path d="m15 18-6-6 6-6"/>',
    "right": '<path d="m9 18 6-6-6-6"/>',
    "heart": '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/>',
    "pause": '<path d="M9 5v14M15 5v14"/>',
    "play": '<path d="M7 4l13 8-13 8z"/>',
    "external": '<path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
}


def icon(name, size=18, cls=""):
    return (f'<svg class="icon {cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true" focusable="false">{_ICON[name]}</svg>')


# ---------------------------------------------------------------------------
# layout
# ---------------------------------------------------------------------------
def nav_html(c):
    items = []
    for i, item in enumerate(C.NAV):
        if "children" in item:
            active = any(ch["page"] == c.slug for ch in item["children"])
            sub = "".join(
                f'<li><a href="{c.page(ch["page"])}"{" aria-current=\"page\"" if ch["page"] == c.slug else ""}>{e(c.t(ch["label"]))}</a></li>'
                for ch in item["children"])
            items.append(
                f'<li class="has-sub{" is-active" if active else ""}">'
                f'<button type="button" class="nav-toggle" aria-expanded="false" aria-controls="sub-{i}">'
                f'{e(c.t(item["label"]))}{icon("chev", 16)}</button>'
                f'<ul class="sub" id="sub-{i}">{sub}</ul></li>')
        else:
            cur = ' aria-current="page"' if item["page"] == c.slug else ""
            items.append(f'<li><a href="{c.page(item["page"])}"{cur}>{e(c.t(item["label"]))}</a></li>')
    return "".join(items)


def header(c):
    phones = C.ORG["phones"]
    lang_label = c.t(C.UI["lang_switch_label"])
    other_lang = "bn" if c.lang == "en" else "en"
    return f'''
<a class="skip" href="#main">{e(c.t(C.UI["skip"]))}</a>
<div class="topbar">
  <div class="wrap topbar-in">
    <ul class="topbar-info">
      <li class="tb-phones">{icon("phone", 15)}<span>{", ".join(f'<a href="tel:{p}">{c.num(p)}</a>' for p in phones)}</span></li>
      <li><a href="mailto:{C.ORG["email"]}">{icon("mail", 15)}<span>{C.ORG["email"]}</span></a></li>
    </ul>
    <a class="lang-switch" href="{c.other_lang_href()}" hreflang="{other_lang}" lang="{other_lang}" data-lang="{other_lang}">{icon("globe", 15)}<span>{e(lang_label)}</span></a>
  </div>
</div>
<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="{c.page("index")}">
      <img src="{c.media(C.ORG["logo"])}" alt="" width="52" height="49">
      <span class="brand-text"><strong>{e(c.t(C.ORG["name"]))}</strong><small>{e(c.t(C.ORG["tagline"]))}</small></span>
    </a>
    <button type="button" class="menu-btn" aria-expanded="false" aria-controls="site-nav">
      {icon("menu", 22, "i-open")}{icon("x", 22, "i-close")}<span>{e(c.t(C.UI["menu"]))}</span>
    </button>
    <nav class="site-nav" id="site-nav" aria-label="{e(c.t(C.UI["main_menu"]))}">
      <ul class="nav-list">{nav_html(c)}</ul>
      <a class="btn btn-accent nav-donate" href="{c.page("donate")}">{icon("heart", 17)}{e(c.t(C.UI["donate"]))}</a>
    </nav>
  </div>
</header>'''


def footer(c):
    links = [("about", C.NAV[1]["children"][0]["label"]), ("microfinance", C.NAV[2]["children"][0]["label"]),
             ("reports", C.NAV[3]["label"]), ("news", C.NAV[4]["children"][0]["label"]),
             ("gallery", C.NAV[4]["children"][1]["label"]), ("careers", C.NAV[5]["label"]),
             ("donate", C.UI["donate"]), ("contact", C.NAV[6]["label"])]
    link_html = "".join(f'<li><a href="{c.page(s)}">{e(c.t(lbl))}</a></li>' for s, lbl in links)
    phones = "".join(f'<li><a href="tel:{p}">{c.num(p)}</a></li>' for p in C.ORG["phones"])
    return f'''
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="f-about">
      <a class="brand brand-light" href="{c.page("index")}">
        <img src="{c.media(C.ORG["logo"])}" alt="" width="52" height="49">
        <span class="brand-text"><strong>{e(c.t(C.ORG["name"]))}</strong><small>{e(c.t(C.ORG["tagline"]))}</small></span>
      </a>
      <p>{e(c.t(C.ORG["description"]))}</p>
    </div>
    <div>
      <h2 class="f-title">{e(c.t(C.UI["quick_links"]))}</h2>
      <ul class="f-links">{link_html}</ul>
    </div>
    <div>
      <h2 class="f-title">{e(c.t(C.UI["contact_us"]))}</h2>
      <p class="f-row">{icon("pin", 17)}<span>{e(c.t(C.ORG["address"]))}</span></p>
      <div class="f-row">{icon("phone", 17)}<ul class="plain">{phones}</ul></div>
      <p class="f-row">{icon("mail", 17)}<a href="mailto:{C.ORG["email"]}">{C.ORG["email"]}</a></p>
    </div>
    <div>
      <h2 class="f-title">{e(c.t(C.UI["office_hours"]))}</h2>
      <p class="f-row">{icon("clock", 17)}<span>{e(c.t(C.ORG["hours"]))}<br>{e(c.t(C.ORG["closed"]))}</span></p>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <span>© {c.num(YEAR)} {e(c.t(C.ORG["name"]))}. {e(c.t(C.UI["rights"]))}</span>
    <a class="lang-switch lang-switch-footer" href="{c.other_lang_href()}" lang="{"bn" if c.lang == "en" else "en"}" data-lang="{"bn" if c.lang == "en" else "en"}">{icon("globe", 15)}{e(c.t(C.UI["lang_switch_label"]))}</a>
  </div>
</footer>'''


def page_hero(c, title, intro, crumbs=None):
    crumb_html = f'<li><a href="{c.page("index")}">{e(c.t(C.UI["home"]))}</a></li>'
    for label, slug in (crumbs or []):
        crumb_html += f'<li><a href="{c.page(slug)}">{e(c.t(label))}</a></li>' if slug else f'<li>{e(c.t(label))}</li>'
    crumb_html += f'<li aria-current="page">{e(c.t(title))}</li>'
    intro_html = f'<p class="lead">{e(c.t(intro))}</p>' if intro else ""
    return f'''
<section class="page-hero">
  <div class="wrap">
    <nav aria-label="{e(c.t(C.UI["breadcrumb"]))}"><ol class="crumbs">{crumb_html}</ol></nav>
    <h1>{e(c.t(title))}</h1>
    {intro_html}
  </div>
</section>'''


def document(c, title, body, description=None, page_title_full=False):
    org = c.t(C.ORG["name"])
    full_title = c.t(title) if page_title_full else f"{c.t(title)} | {org}"
    desc = c.t(description) if description else c.t(C.ORG["description"])
    name = "index.html" if c.slug == "index" else f"{c.slug}.html"
    en_url = f"{SITE_URL}/{'' if name == 'index.html' else name}"
    bn_url = f"{SITE_URL}/bn/{'' if name == 'index.html' else name}"
    canonical = en_url if c.lang == "en" else bn_url
    og_image = c.media(C.HOME["hero_image"])
    if not og_image.startswith("http"):
        og_image = SITE_URL + "/" + og_image.replace("../", "")
    fonts = ("family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Tiro+Bangla:ital@0;1"
             "&family=Inter:wght@400;500;600;700&display=swap")
    return f'''<!doctype html>
<html lang="{c.lang}" class="lang-{c.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="bn" href="{bn_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{og_image}">
<meta property="og:locale" content="{"en_US" if c.lang == "en" else "bn_BD"}">
<meta name="theme-color" content="#0F4C3A">
<link rel="icon" href="{c.media(C.ORG["favicon"])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}">
<link rel="stylesheet" href="{c.asset("site.css")}">
<script src="{c.asset("site.js")}" defer></script>
</head>
<body>
{header(c)}
<main id="main" tabindex="-1">
{body}
</main>
{footer(c)}
</body>
</html>
'''


# ---------------------------------------------------------------------------
# reusable blocks
# ---------------------------------------------------------------------------
def stats(c, items, cls=""):
    cells = "".join(f'<div class="stat"><span class="stat-num">{e(c.t(n))}</span><span class="stat-label">{e(c.t(l))}</span></div>'
                    for n, l in items)
    return f'<div class="stats {cls}">{cells}</div>'


def doc_list(c, docs):
    rows = []
    for title, path, friendly in docs:
        href = c.media(path, "doc", friendly)
        rows.append(f'''<li><a class="doc" href="{href}" target="_blank" rel="noopener">
<span class="doc-icon">{icon("doc", 22)}</span><span class="doc-title">{e(c.t(title))}</span>
<span class="doc-cta">{e(c.t(C.UI["view_pdf"]))}{icon("external", 15)}</span></a></li>''')
    return f'<ul class="docs">{"".join(rows)}</ul>'


def photo_grid(c, photos, alt, group, captions=None, cls=""):
    figs = []
    for p in photos:
        cap = c.t(captions[p]) if captions and p in captions else c.t(alt)
        figs.append(f'''<figure class="ph"><a href="{c.media(p)}" data-lightbox="{group}" data-caption="{e(cap)}">
<img src="{c.thumb(p)}" alt="{e(cap)}" loading="lazy" decoding="async"></a></figure>''')
    return f'<div class="photo-grid {cls}">{"".join(figs)}</div>'


def prose(c, paragraphs):
    return "".join(f"<p>{e(c.t(p))}</p>" for p in paragraphs)


def lightbox(c):
    return f'''
<dialog class="lightbox" aria-label="{e(c.t(C.UI["photo"]))}">
  <button type="button" class="lb-close" aria-label="{e(c.t(C.UI["close"]))}">{icon("x", 24)}</button>
  <button type="button" class="lb-prev" aria-label="{e(c.t(C.UI["previous"]))}">{icon("left", 28)}</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <button type="button" class="lb-next" aria-label="{e(c.t(C.UI["next"]))}">{icon("right", 28)}</button>
</dialog>'''


# ---------------------------------------------------------------------------
# pages
# ---------------------------------------------------------------------------
def slideshow(c, slides):
    items = []
    for i, (path, cap) in enumerate(slides):
        load = 'fetchpriority="high"' if i == 0 else 'loading="lazy"'
        items.append(f'''<li class="slide" id="slide-{i + 1}" aria-roledescription="{e(c.t(C.UI["slide"]))}" aria-label="{c.num(i + 1)} / {c.num(len(slides))}">
<img src="{c.medium(path)}" alt="{e(c.t(cap))}" width="1280" height="960" decoding="async" {load}>
<p class="slide-cap">{e(c.t(cap))}</p></li>''')
    return f'''
<section class="hero-img slideshow" aria-roledescription="carousel" aria-label="{e(c.t(C.UI["slideshow"]))}" data-autoplay="6000">
  <ul class="slides" tabindex="0">{"".join(items)}</ul>
  <div class="ss-bar">
    <button type="button" class="ss-btn ss-prev" aria-label="{e(c.t(C.UI["previous"]))}">{icon("left", 22)}</button>
    <span class="ss-count" aria-live="polite"><span class="ss-now">{c.num(1)}</span> / {c.num(len(slides))}</span>
    <button type="button" class="ss-btn ss-play" aria-label="{e(c.t(C.UI["pause"]))}" data-label-play="{e(c.t(C.UI["play"]))}" data-label-pause="{e(c.t(C.UI["pause"]))}">{icon("pause", 20, "i-pause")}{icon("play", 20, "i-play")}</button>
    <button type="button" class="ss-btn ss-next" aria-label="{e(c.t(C.UI["next"]))}">{icon("right", 22)}</button>
  </div>
</section>'''


def p_home(c):
    H = C.HOME
    impact = "".join(f'<div class="stat"><span class="stat-num">{e(c.t(n))}</span><span class="stat-label">{e(c.t(l))}</span></div>'
                     for n, l in H["impact"])
    cards = "".join(f'''
<article class="card program">
  <a class="card-img" href="{c.page(p["page"])}" tabindex="-1" aria-hidden="true"><img src="{c.thumb(p["image"])}" alt="" loading="lazy" decoding="async"></a>
  <div class="card-body">
    <h3><a href="{c.page(p["page"])}">{e(c.t(p["title"]))}</a></h3>
    <p>{e(c.t(p["text"]))}</p>
    <span class="more">{e(c.t(C.UI["learn_more"]))}{icon("arrow", 16)}</span>
  </div>
</article>''' for p in H["programs"])
    partners = "".join(f"<li>{e(c.t(p))}</li>" for p in C.PARTNERS)
    news = "".join(f'''
<li><a class="news-row" href="{c.page("news")}#n-{i}">
<time datetime="{d}">{e(c.t(lbl))}</time><span>{e(c.t(title))}</span></a></li>'''
                   for i, (d, lbl, title, _t, _p, _img) in enumerate(C.NEWS["items"][:4]))
    gallery = "".join(f'<a href="{c.page("gallery")}" class="gp"><img src="{c.thumb(p)}" alt="" loading="lazy" decoding="async"></a>'
                      for p in H["gallery_preview"])
    docs = [(s["title"], s["id"]) for s in C.REPORTS["sections"]] + [(C.LEGAL["title"], None)]
    doc_tiles = "".join(
        f'<a class="tile" href="{c.page("reports", sid) if sid else c.page("legal-status")}">{icon("doc", 22)}<span>{e(c.t(t))}</span></a>'
        for t, sid in docs)
    pillars = "".join(f'<div class="pillar"><h3>{e(c.t(h))}</h3><p>{e(c.t(t))}</p></div>' for h, t in C.ABOUT["pillars"][1:])
    body = f'''
<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-text">
      <span class="badge">{e(c.t(H["badge"]))}</span>
      <h1>{e(c.t(H["title"]))}</h1>
      <p class="lead">{e(c.t(H["lead"]))}</p>
      <div class="btn-row">
        <a class="btn btn-accent" href="#work">{e(c.t(H["cta_work"]))}</a>
        <a class="btn btn-ghost-light" href="{c.page("donate")}">{e(c.t(H["cta_support"]))}</a>
      </div>
    </div>
    {slideshow(c, H["slides"])}
  </div>
</section>

<section class="impact" aria-labelledby="impact-h">
  <div class="wrap">
    <h2 id="impact-h" class="eyebrow">{e(c.t(H["impact_title"]))}</h2>
    <div class="stats stats-6">{impact}</div>
    <p class="note">{e(c.t(H["impact_note"]))} <a href="{c.page("at-a-glance")}">{e(c.t(C.GLANCE["title"]))}{icon("arrow", 14)}</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div>
      <span class="kicker">{e(c.t(H["about_kicker"]))}</span>
      <h2>{e(c.t(H["about_title"]))}</h2>
      <p class="big">{e(c.t(H["about_text"]))}</p>
      <ul class="link-row">
        <li><a href="{c.page("about")}">{e(c.t(C.ABOUT["title"]))}{icon("arrow", 15)}</a></li>
        <li><a href="{c.page("leadership")}">{e(c.t(C.LEADERSHIP["title"]))}{icon("arrow", 15)}</a></li>
        <li><a href="{c.page("governance")}">{e(c.t(C.GOVERNANCE["title"]))}{icon("arrow", 15)}</a></li>
      </ul>
    </div>
    <div class="pillars">{pillars}</div>
  </div>
</section>

<section class="section tint" id="work">
  <div class="wrap">
    <div class="section-head"><span class="kicker">{e(c.t(H["work_kicker"]))}</span><h2>{e(c.t(H["work_title"]))}</h2></div>
    <div class="cards">{cards}</div>
  </div>
</section>

<section class="section partners" aria-labelledby="partners-h">
  <div class="wrap">
    <h2 id="partners-h" class="eyebrow center">{e(c.t(H["partners_title"]))}</h2>
    <ul class="chips">{partners}</ul>
  </div>
</section>

<section class="section white">
  <div class="wrap split">
    <div>
      <div class="row-head"><h2>{e(c.t(H["news_title"]))}</h2><a href="{c.page("news")}">{e(c.t(C.UI["all_news"]))}{icon("arrow", 15)}</a></div>
      <ul class="news-list">{news}</ul>
    </div>
    <div>
      <div class="row-head"><h2>{e(c.t(H["gallery_title"]))}</h2><a href="{c.page("gallery")}">{e(c.t(C.UI["all_photos"]))}{icon("arrow", 15)}</a></div>
      <div class="gallery-preview">{gallery}</div>
    </div>
  </div>
</section>

<section class="section dark">
  <div class="wrap">
    <div class="section-head"><h2>{e(c.t(H["transparency_title"]))}</h2><p class="big">{e(c.t(H["transparency_text"]))}</p></div>
    <div class="tiles">{doc_tiles}</div>
  </div>
</section>

<section class="section">
  <div class="wrap cta-row">
    <div class="cta cta-warm">
      <h2>{e(c.t(H["donate_title"]))}</h2>
      <p class="big">{e(c.t(H["donate_text"]))}</p>
      <a class="btn btn-dark" href="{c.page("donate")}">{icon("heart", 17)}{e(c.t(C.UI["donate"]))}</a>
    </div>
    <div class="cta cta-plain">
      <h2>{e(c.t(H["careers_title"]))}</h2>
      <p>{e(c.t(H["careers_text"]))}</p>
      <a class="btn btn-primary" href="{c.page("careers")}">{e(c.t(H["careers_cta"]))}</a>
    </div>
  </div>
</section>'''
    return document(c, C.ORG["name"], body, page_title_full=True)


def p_about(c):
    A = C.ABOUT
    pillars = "".join(f'<div class="pillar"><h3>{e(c.t(h))}</h3><p>{e(c.t(t))}</p></div>' for h, t in A["pillars"])
    body = page_hero(c, A["title"], A["intro"], [(C.NAV[1]["label"], None)]) + f'''
<section class="section">
  <div class="wrap split split-media">
    <div class="prose">{prose(c, A["paragraphs"])}</div>
    <figure class="media-fig"><img src="{c.medium(A["image"])}" alt="{e(c.t(A["image_alt"]))}" loading="lazy"><figcaption>{e(c.t(A["image_alt"]))}</figcaption></figure>
  </div>
</section>
<section class="section tint">
  <div class="wrap"><div class="pillars pillars-3">{pillars}</div></div>
</section>
{related(c, ["at-a-glance", "leadership", "governance", "team"])}'''
    return document(c, A["title"], body, A["intro"])


def related(c, slugs):
    labels = {}
    for item in C.NAV:
        for ch in item.get("children", [item]):
            labels[ch["page"]] = ch["label"]
    links = "".join(f'<a class="tile tile-light" href="{c.page(s)}"><span>{e(c.t(labels[s]))}</span>{icon("arrow", 18)}</a>'
                    for s in slugs)
    return f'<section class="section related"><div class="wrap"><div class="tiles">{links}</div></div></section>'


def p_glance(c):
    G = C.GLANCE
    tables = ""
    for title, rows in G["tables"]:
        trs = "".join(f'<tr><th scope="row">{e(c.t(k))}</th><td>{e(c.t(v))}</td></tr>' for k, v in rows)
        tables += f'<div class="table-card"><h2>{e(c.t(title))}</h2><table class="kv">{trs}</table></div>'
    body = page_hero(c, G["title"], G["intro"], [(C.NAV[1]["label"], None)]) + f'''
<section class="section"><div class="wrap table-grid">{tables}</div></section>
{related(c, ["about", "microfinance", "reports"])}'''
    return document(c, G["title"], body, G["intro"])


def p_leadership(c):
    L = C.LEADERSHIP
    blocks = ""
    for m in L["messages"]:
        blocks += f'''
<article class="message" id="{m["id"]}">
  <aside class="message-side">
    <img src="{c.thumb(m["image"])}" alt="{e(c.t(m["image_alt"]))}" loading="lazy">
    <p class="who"><strong>{e(c.t(m["name"]))}</strong><span>{e(c.t(m["role"]))}</span>
    <a href="mailto:{m["email"]}">{m["email"]}</a></p>
  </aside>
  <div class="message-body prose">
    <h2>{e(c.t(m["heading"]))}</h2>
    {prose(c, m["paragraphs"])}
  </div>
</article>'''
    body = page_hero(c, L["title"], L["intro"], [(C.NAV[1]["label"], None)]) + f'''
<section class="section"><div class="wrap messages">{blocks}</div></section>
{related(c, ["about", "governance", "team"])}'''
    return document(c, L["title"], body, L["intro"])


def person_cards(c, people, group):
    out = []
    for name, role, img, bio in people:
        b = c.t(bio)
        bio_html = (f'<p class="bio">{e(b)}</p>' if len(b) < 140 else
                    f'<details class="bio"><summary>{e(c.t(C.GOVERNANCE["read_more"]))}</summary><p>{e(b)}</p></details>')
        out.append(f'''
<article class="person">
  <img src="{c.avatar(img)}" alt="{e(c.t(name))}" loading="lazy" decoding="async" width="120" height="120">
  <div><h3>{e(c.t(name))}</h3><p class="role">{e(c.t(role))}</p>{bio_html}</div>
</article>''')
    return f'<div class="people" id="{group}">{"".join(out)}</div>'


def p_governance(c):
    G = C.GOVERNANCE
    body = page_hero(c, G["title"], G["intro"], [(C.NAV[1]["label"], None)]) + f'''
<section class="section">
  <div class="wrap">
    <nav class="pill-nav" aria-label="{e(c.t(C.UI["on_this_page"]))}">
      <a href="#governing-body">{e(c.t(G["gb_title"]))}</a><a href="#general-body">{e(c.t(G["gen_title"]))}</a>
    </nav>
    <h2 class="block-title" id="governing-body">{e(c.t(G["gb_title"]))}</h2>
    {person_cards(c, C.GOVERNING_BODY, "gb")}
    <h2 class="block-title" id="general-body">{e(c.t(G["gen_title"]))}</h2>
    {person_cards(c, C.GENERAL_BODY, "gen")}
  </div>
</section>
{related(c, ["leadership", "team", "legal-status"])}'''
    return document(c, G["title"], body, G["intro"])


def p_team(c):
    TM = C.TEAM
    cards = ""
    for p in TM["people"]:
        phones = " ".join(f'<a href="tel:{n}">{c.num(n)}</a>' for n in p["phones"])
        cards += f'''
<article class="staff">
  <img src="{c.avatar(p["image"])}" alt="{e(c.t(p["name"]))}" loading="lazy" decoding="async" width="96" height="96">
  <div>
    <h3>{e(c.t(p["name"]))}</h3>
    <p class="role">{e(c.t(p["role"]))}</p>
    <p class="contact-line">{icon("phone", 15)}{phones}</p>
    <p class="contact-line">{icon("mail", 15)}<a href="mailto:{p["email"]}">{p["email"]}</a></p>
    <p class="edu"><span>{e(c.t(C.UI["education_q"]))}:</span> {e(c.t(p["edu"]))}</p>
  </div>
</article>'''
    body = page_hero(c, TM["title"], TM["intro"], [(C.NAV[1]["label"], None)]) + f'''
<section class="section"><div class="wrap staff-grid">{cards}</div></section>
{related(c, ["governance", "contact"])}'''
    return document(c, TM["title"], body, TM["intro"])


def p_legal(c):
    L = C.LEGAL
    certs = "".join(f'''<figure class="cert"><a href="{c.media(p)}" data-lightbox="legal" data-caption="{e(c.t(t))}">
<img src="{c.thumb(p)}" alt="{e(c.t(t))}" loading="lazy"></a><figcaption>{e(c.t(t))}</figcaption></figure>''' for t, p in L["certificates"])
    body = page_hero(c, L["title"], L["intro"], [(C.NAV[1]["label"], None)]) + f'''
<section class="section"><div class="wrap certs">{certs}</div></section>
{related(c, ["reports", "governance"])}{lightbox(c)}'''
    return document(c, L["title"], body, L["intro"])


def p_microfinance(c):
    M = C.MICROFINANCE
    objectives = "".join(f'<li>{icon("check", 18)}<span>{e(c.t(o))}</span></li>' for o in M["objectives"])
    head = "".join(f'<th scope="col">{e(c.t(h))}</th>' for h in M["areas_head"])
    rows = "".join("<tr>" + "".join(f"<td>{e(c.t(x))}</td>" for x in r) + "</tr>" for r in M["areas"])
    tot = M["areas_total"]
    total = (f'<tr class="total"><th scope="row" colspan="4">{e(c.t(tot[0]))}</th>'
             + "".join(f"<td>{e(c.t(x))}</td>" for x in tot[1:]) + "</tr>")
    acts = "".join(f'<div class="pillar"><h3>{e(c.t(h))}</h3><p>{e(c.t(t))}</p></div>' for h, t in M["activities"])
    body = page_hero(c, M["title"], M["intro"], [(C.NAV[2]["label"], None)]) + f'''
<section class="section">
  <div class="wrap">
    {stats(c, M["stats"], "stats-4 stats-card")}
    <div class="split split-media mt">
      <div class="prose"><h2>{e(c.t(M["pwf_title"]))}</h2>{prose(c, M["pwf"])}</div>
      <figure class="media-fig"><img src="{c.medium(M["image"])}" alt="{e(c.t(M["image_alt"]))}" loading="lazy"><figcaption>{e(c.t(M["image_alt"]))}</figcaption></figure>
    </div>
  </div>
</section>
<section class="section tint">
  <div class="wrap split">
    <div class="prose"><h2>{e(c.t(M["goal_title"]))}</h2><p class="big">{e(c.t(M["goal"]))}</p></div>
    <div><h2 class="h-sm">{e(c.t(M["objectives_title"]))}</h2><ul class="checks">{objectives}</ul></div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <h2>{e(c.t(M["areas_title"]))}</h2>
    <div class="table-scroll" tabindex="0"><table class="data"><thead><tr>{head}</tr></thead><tbody>{rows}{total}</tbody></table></div>
    <h2 class="mt">{e(c.t(M["activities_title"]))}</h2>
    <div class="pillars pillars-2">{acts}</div>
    <h2 class="mt">{e(c.t(M["charts_title"]))}</h2>
    {photo_grid(c, M["charts"], M["charts_title"], "charts", cls="charts")}
  </div>
</section>
<section class="section tint">
  <div class="wrap narrow prose">
    <h2>{e(c.t(M["context_title"]))}</h2>
    {prose(c, M["context"])}
  </div>
</section>
{related(c, ["at-a-glance", "reports", "team"])}{lightbox(c)}'''
    return document(c, M["title"], body, M["intro"])


def p_simple_program(c, D, crumbs, related_slugs):
    body = page_hero(c, D["title"], D["intro"], crumbs) + f'''
<section class="section">
  <div class="wrap">
    {stats(c, D["stats"], "stats-card stats-" + str(len(D["stats"])))}
    <div class="narrow prose mt">{prose(c, D["paragraphs"])}</div>
    {photo_grid(c, D["images"], D["image_alt"], "program", cls="mt")}
  </div>
</section>
{related(c, related_slugs)}{lightbox(c)}'''
    return document(c, D["title"], body, D["intro"])


def p_completed(c):
    D = C.COMPLETED
    items = "".join(f'<div class="pillar"><h3>{icon("check", 20)}{e(c.t(h))}</h3><p>{e(c.t(t))}</p></div>' for h, t, _ in D["items"])
    body = page_hero(c, D["title"], D["intro"], [(C.NAV[2]["label"], None)]) + f'''
<section class="section">
  <div class="wrap">
    <div class="pillars pillars-3">{items}</div>
    {photo_grid(c, D["images"], D["image_alt"], "completed", cls="mt")}
  </div>
</section>
{related(c, ["water-sanitation", "education", "gallery"])}{lightbox(c)}'''
    return document(c, D["title"], body, D["intro"])


def p_reports(c):
    R = C.REPORTS
    pills = "".join(f'<a href="#{s["id"]}">{e(c.t(s["title"]))}</a>' for s in R["sections"])
    pills += f'<a href="{c.page("legal-status")}">{e(c.t(C.LEGAL["title"]))}</a>'
    secs = "".join(f'<section class="doc-section" id="{s["id"]}"><h2>{e(c.t(s["title"]))}</h2>{doc_list(c, s["docs"])}</section>'
                   for s in R["sections"])
    body = page_hero(c, R["title"], R["intro"]) + f'''
<section class="section">
  <div class="wrap">
    <nav class="pill-nav" aria-label="{e(c.t(C.UI["on_this_page"]))}">{pills}</nav>
    <div class="doc-sections">{secs}</div>
    <p class="note"><a href="{c.page("legal-status")}">{e(c.t(R["legal_link"]))}{icon("arrow", 14)}</a></p>
  </div>
</section>'''
    return document(c, R["title"], body, R["intro"])


def p_news(c):
    N = C.NEWS
    items = ""
    for i, (d, lbl, title, text, place, img) in enumerate(N["items"]):
        place_html = f'<span class="place">{icon("pin", 14)}{e(c.t(place))}</span>' if place else ""
        img_html = (f'<a class="news-img" href="{c.media(img)}" data-lightbox="news" data-caption="{e(c.t(title))}">'
                    f'<img src="{c.thumb(img)}" alt="{e(c.t(title))}" loading="lazy"></a>') if img else ""
        items += f'''
<article class="news-item{" has-img" if img else ""}" id="n-{i}">
  <div class="news-meta"><time datetime="{d}">{e(c.t(lbl))}</time>{place_html}</div>
  <div class="news-main"><h3>{e(c.t(title))}</h3><p>{e(c.t(text))}</p></div>
  {img_html}
</article>'''
    notices = ""
    for j, (title, imgs) in enumerate(N["notices"]):
        first = imgs[0]
        extra = "".join(f'<a href="{c.media(p)}" data-lightbox="notice-{j}" data-caption="{e(c.t(title))}" hidden></a>' for p in imgs[1:])
        count = f'<span class="count">{c.num(len(imgs))} {icon("doc", 14)}</span>' if len(imgs) > 1 else ""
        notices += f'''
<article class="notice">
  <a href="{c.media(first)}" data-lightbox="notice-{j}" data-caption="{e(c.t(title))}"><img src="{c.thumb(first)}" alt="" loading="lazy">{count}</a>
  <h3>{e(c.t(title))}</h3>{extra}
</article>'''
    body = page_hero(c, N["title"], N["intro"], [(C.NAV[4]["label"], None)]) + f'''
<section class="section">
  <div class="wrap">
    <nav class="pill-nav" aria-label="{e(c.t(C.UI["on_this_page"]))}"><a href="#news">{e(c.t(N["news_title"]))}</a><a href="#notices">{e(c.t(N["notices_title"]))}</a></nav>
    <h2 class="block-title" id="news">{e(c.t(N["news_title"]))}</h2>
    <div class="news-items">{items}</div>
    <h2 class="block-title" id="notices">{e(c.t(N["notices_title"]))}</h2>
    <div class="notices">{notices}</div>
  </div>
</section>{lightbox(c)}'''
    return document(c, N["title"], body, N["intro"])


def p_gallery(c):
    G = C.GALLERY
    filters = f'<button type="button" class="chip-btn" aria-pressed="true" data-filter="all">{e(c.t(C.UI["all"]))}</button>'
    filters += "".join(f'<button type="button" class="chip-btn" aria-pressed="false" data-filter="{a["id"]}">{e(c.t(a["title"]))}</button>'
                       for a in G["albums"])
    albums = "".join(f'''
<section class="album" data-album="{a["id"]}" id="{a["id"]}">
  <h2>{e(c.t(a["title"]))} <span class="count-text">({c.num(len(a["photos"]))})</span></h2>
  {photo_grid(c, a["photos"], a["title"], "gallery", a.get("captions"))}
</section>''' for a in G["albums"])
    body = page_hero(c, G["title"], G["intro"], [(C.NAV[4]["label"], None)]) + f'''
<section class="section">
  <div class="wrap">
    <div class="filters" role="group" aria-label="{e(c.t(G["title"]))}">{filters}</div>
    {albums}
  </div>
</section>{lightbox(c)}'''
    return document(c, G["title"], body, G["intro"])


def p_careers(c):
    K = C.CAREERS
    imgs = "".join(f'''<figure class="cert"><a href="{c.media(p)}" data-lightbox="careers" data-caption="{e(c.t(t))}">
<img src="{c.thumb(p)}" alt="{e(c.t(t))}" loading="lazy"></a><figcaption>{e(c.t(t))}</figcaption></figure>''' for t, p in K["images"])
    body = page_hero(c, K["title"], K["intro"]) + f'''
<section class="section">
  <div class="wrap narrow">
    {doc_list(c, K["docs"])}
    <div class="certs mt">{imgs}</div>
    <p class="callout">{icon("phone", 18)}<span>{e(c.t(K["apply"]))}</span></p>
  </div>
</section>{lightbox(c)}'''
    return document(c, K["title"], body, K["intro"])


def p_contact(c):
    K = C.CONTACT
    phones = "".join(f'<li><a href="tel:{p}">{icon("phone", 17)}{c.num(p)}</a></li>' for p in C.ORG["phones"])
    body = page_hero(c, K["title"], K["intro"]) + f'''
<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-card">
      <h2>{e(c.t(K["visit"]))}</h2>
      <p class="f-row">{icon("pin", 18)}<span>{e(c.t(C.ORG["address"]))}</span></p>
      <p class="f-row">{icon("clock", 18)}<span>{e(c.t(C.ORG["hours"]))}<br>{e(c.t(C.ORG["closed"]))}</span></p>
      <a class="btn btn-primary" href="{C.ORG["map_link"]}" target="_blank" rel="noopener">{e(c.t(K["directions"]))}{icon("external", 16)}</a>
    </div>
    <div class="contact-card">
      <h2>{e(c.t(K["call_write"]))}</h2>
      <ul class="big-links">{phones}<li><a href="mailto:{C.ORG["email"]}">{icon("mail", 17)}{C.ORG["email"]}</a></li></ul>
      <h3 class="h-sm mt-sm">{e(c.t(K["branches_title"]))}</h3>
      <p><a href="{c.page("team")}">{e(c.t(K["branches_text"]))}{icon("arrow", 14)}</a></p>
    </div>
    <div class="map-wrap">
      <iframe title="{e(c.t(C.UI["map_title"]))}" src="{C.ORG["map_embed"]}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
    </div>
  </div>
</section>'''
    return document(c, K["title"], body, K["intro"])


def p_donate(c):
    D = C.DONATE
    ways = []
    if C.DONATION.get("mobile_wallet"):
        ways.append(f'<div class="way"><h3>{e(c.t(D["mobile"]))}</h3><p>{e(C.DONATION["mobile_wallet"])}</p></div>')
    if C.DONATION.get("bank"):
        ways.append(f'<div class="way"><h3>{e(c.t(D["bank"]))}</h3><p>{e(C.DONATION["bank"])}</p></div>')
    phones = " · ".join(f'<a href="tel:{p}">{c.num(p)}</a>' for p in C.ORG["phones"])
    contact = f'''<p>{e(c.t(D["contact_first"]))}</p>
<p class="f-row">{icon("phone", 18)}<span>{phones}</span></p>
<p class="f-row">{icon("mail", 18)}<a href="mailto:{C.ORG["email"]}">{C.ORG["email"]}</a></p>'''
    uses = "".join(f'<li>{icon("check", 18)}<span>{e(c.t(u))}</span></li>' for u in D["uses"])
    body = page_hero(c, D["title"], D["intro"]) + f'''
<section class="section">
  <div class="wrap split">
    <div class="cta cta-warm">
      <h2>{e(c.t(D["how_title"]))}</h2>
      {"<div class='ways'>" + "".join(ways) + "</div>" if ways else ""}
      {contact}
    </div>
    <div>
      <h2 class="h-sm">{e(c.t(D["uses_title"]))}</h2>
      <ul class="checks">{uses}</ul>
      <h2 class="h-sm mt">{e(c.t(D["other_title"]))}</h2>
      <p>{e(c.t(D["other"]))}</p>
      <p><a href="{c.page("reports")}">{e(c.t(C.REPORTS["title"]))}{icon("arrow", 14)}</a></p>
    </div>
  </div>
</section>'''
    return document(c, D["title"], body, D["intro"])


def p_404(c):
    body = f'''
<section class="section"><div class="wrap narrow center-text">
  <h1>{e(c.t(C.UI["not_found_title"]))}</h1>
  <p class="big">{e(c.t(C.UI["not_found_text"]))}</p>
  <p><a class="btn btn-primary" href="{c.page("index")}">{e(c.t(C.UI["back_home"]))}</a></p>
</div></section>'''
    return document(c, C.UI["not_found_title"], body)


PAGES = {
    "index": p_home,
    "about": p_about,
    "at-a-glance": p_glance,
    "leadership": p_leadership,
    "governance": p_governance,
    "team": p_team,
    "legal-status": p_legal,
    "microfinance": p_microfinance,
    "education": lambda c: p_simple_program(c, C.EDUCATION, [(C.NAV[2]["label"], None)], ["microfinance", "water-sanitation", "gallery"]),
    "water-sanitation": lambda c: p_simple_program(c, C.WATER, [(C.NAV[2]["label"], None)], ["completed-programs", "education", "gallery"]),
    "completed-programs": p_completed,
    "reports": p_reports,
    "news": p_news,
    "gallery": p_gallery,
    "careers": p_careers,
    "contact": p_contact,
    "donate": p_donate,
}

# Old .php addresses -> new pages, so old links and search results keep working.
REDIRECTS = {
    "index.php": "index", "whoWeAre.php": "about", "atGlance.php": "at-a-glance", "founder.php": "leadership",
    "msgFrmCEO.php": "leadership", "governingBody.php": "governance", "generalBody.php": "governance",
    "employees.php": "team", "legalStatus.php": "legal-status", "microFinance.php": "microfinance",
    "educationProgram.php": "education", "waterSanitationProgram.php": "water-sanitation",
    "completedPrograms.php": "completed-programs", "annualReports.php": "reports", "auditReports.php": "reports",
    "creditReady.php": "reports", "circulars.php": "news", "jobCircular.php": "careers", "manualPolicy.php": "reports",
    "memorandumRulesRegulations.php": "reports", "events.php": "news", "photoGallery.php": "gallery", "contact.php": "contact",
}
REDIRECT_ANCHORS = {"auditReports.php": "audit", "creditReady.php": "credit-rating", "manualPolicy.php": "policies",
                    "memorandumRulesRegulations.php": "memorandum", "annualReports.php": "annual", "circulars.php": "notices",
                    "msgFrmCEO.php": "ceo", "founder.php": "founder", "generalBody.php": "general-body",
                    "governingBody.php": "governing-body"}


def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    os.makedirs(OUT, exist_ok=True)
    # static assets
    src_assets = os.path.join(ROOT, "src", "assets")
    shutil.copytree(src_assets, os.path.join(OUT, "assets"), dirs_exist_ok=True)

    for lang in LANGS:
        for slug, fn in PAGES.items():
            c = Ctx(lang, slug)
            name = "index.html" if slug == "index" else f"{slug}.html"
            write(name if lang == "en" else f"bn/{name}", fn(c))

    # 404 page (served at any depth, so it uses absolute paths from BASE_PATH)
    c = Ctx("en", "404")
    page = p_404(c)
    page = page.replace('href="index.html"', f'href="{BASE_PATH}"')
    page = page.replace('<head>', f'<head>\n<base href="{BASE_PATH}">', 1)
    write("404.html", page)

    # Old .php addresses: GitHub Pages shows 404.html for them, and this script
    # sends the visitor on to the matching new page.
    redirect_map = {}
    for old, slug in REDIRECTS.items():
        redirect_map[old.lower()] = ("" if slug == "index" else f"{slug}.html") + (
            "#" + REDIRECT_ANCHORS[old] if old in REDIRECT_ANCHORS else "")
    script = ("<script>(function(){var m=" + json.dumps(redirect_map) + ";"
              "var p=location.pathname.split('/').pop().toLowerCase();"
              f"if(Object.prototype.hasOwnProperty.call(m,p)){{location.replace('{BASE_PATH}'+m[p]);}}}})();</script>")
    page = page.replace("</head>", script + "\n</head>", 1)
    write("404.html", page)
    for old in REDIRECTS:  # remove files from earlier builds
        if os.path.exists(os.path.join(OUT, old)):
            os.remove(os.path.join(OUT, old))

    # sitemap + robots
    urls = []
    for slug in PAGES:
        name = "" if slug == "index" else f"{slug}.html"
        urls.append(f"{SITE_URL}/{name}")
        urls.append(f"{SITE_URL}/bn/{name}")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    write(".nojekyll", "")

    # list of files to copy from the old site
    with open(os.path.join(ROOT, "src", "media_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(dict(sorted(MANIFEST.items())), f, indent=1, ensure_ascii=False)

    with open(os.path.join(ROOT, "src", "media_variants.json"), "w", encoding="utf-8") as f:
        json.dump({k: sorted(v) for k, v in sorted(VARIANTS.items())}, f, indent=1, ensure_ascii=False)

    missing = [n for n in MANIFEST.values() if not os.path.exists(os.path.join(OUT, n))]
    print(f"Built {len(PAGES) * len(LANGS) + 1} pages into {OUT}")
    print(f"Media files referenced: {len(MANIFEST)}; not yet downloaded (linked from old site): {len(missing)}")


if __name__ == "__main__":
    main()
