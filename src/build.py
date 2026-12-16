#!/usr/bin/env python3
"""Build the WEB-U static website.

usage: python3 build.py OUTDIR [--preview] [--site-url https://www.your-domain.com]

--preview  writes relative links ending in index.html (works from a file system or any sub-folder).
default    writes clean root-relative URLs (/en/services/) for production hosting.
"""
import os, sys, json, html, shutil, datetime, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import SERVICES, INDUSTRIES, PROJECTS, PACKAGES, ADDONS, POSTS, RECURRING, PRICE_FACTORS

SRC = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[1:]
OUT = args[0] if args and not args[0].startswith("--") else os.path.join(SRC, "..", "dist")
PREVIEW = "--preview" in args
SITE_URL = "https://www.web-u.com"
if "--site-url" in args:
    SITE_URL = args[args.index("--site-url") + 1].rstrip("/")
from urllib.parse import urlparse
PREFIX = urlparse(SITE_URL).path.rstrip("/")  # e.g. "/web-u" on GitHub Pages project sites
LANG = "en"
LANGS = ["en"]  # add "fr", "es" when translated content files exist
TODAY = datetime.date.today().isoformat()
E = html.escape
PAGES = []

SVC = {s["slug"]: s for s in SERVICES}
IND = {i["slug"]: i for i in INDUSTRIES}
CATS = [("all", "All work")] + list(dict.fromkeys((p["cat"], p["catname"]) for p in PROJECTS))

I18N = {
 "required": "This field is required.", "badEmail": "Please enter a valid email address.", "badUrl": "Please enter a valid web address.",
 "copy": "Copy brief", "copied": "Copied", "sending": "Sending…", "emailIt": "Send by email",
 "sentOk": "Thank you! Your request has been sent. The WEB-U team will get back to you shortly.",
 "sentFail": "Sorry, the message could not be sent. Please copy the summary below and send it to us another way.",
 "notConnected": "Online sending is not connected yet. Copy your summary below to keep it.",
 "notConnectedEmail": "Online sending is not connected yet. Copy your summary or send it by email below.",
 "ctTitle": "WEB-U website enquiry", "briefTitle": "WEB-U project brief",
 "fName": "Name", "fEmail": "Email", "fPhone": "Phone", "fCompany": "Company", "fTopic": "Subject",
 "back": "Back", "next": "Continue", "getBrief": "Send my project brief", "optional": "optional",
 "pickOne": "Please choose at least one option.",
 "thanks": "Thank you {name}, your project brief has been received.", "yourRef": "Your reference:",
 "consent": "I agree that WEB-U may use this information to answer my request, as described in the privacy policy.",
}

# ---------------------------------------------------------------- helpers
def url(cur, target):
    """Link from page path `cur` (e.g. 'en/services/') to `target` (page path, asset path or '#id')."""
    if target.startswith(("http", "mailto:", "tel:", "#")):
        return target
    frag = ""
    if "#" in target:
        target, frag = target.split("#", 1); frag = "#" + frag
    if not PREVIEW:
        return PREFIX + "/" + target + frag
    t = target + ("index.html" if (target == "" or target.endswith("/")) else "")
    rel = os.path.relpath(t, os.path.dirname(cur + "index.html") or ".")
    return rel + frag

def resolve(cur, text):
    def rep(m):
        kind, slug = m.group(1), m.group(2)
        return url(cur, {"svc": f"en/services/{slug}/", "blog": f"en/blog/{slug}/", "ind": f"en/industries/{slug}/",
                         "work": f"en/work/{slug}/", "page": {"estimator": "en/start-a-project/", "contact": "en/contact/", "pricing": "en/pricing/"}.get(slug, "en/")}[kind])
    return re.sub(r"\{(svc|blog|ind|work|page):([a-z0-9-]+)\}", rep, text)

AR = '<span class="ar" aria-hidden="true">→</span>'

ICONS = {
 "web": '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 8h18M7 21h10M12 18v3"/>',
 "cart": '<path d="M3 4h2l2.4 11h10.2L20 8H7"/><circle cx="10" cy="19.5" r="1.5"/><circle cx="17" cy="19.5" r="1.5"/>',
 "code": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>',
 "brand": '<circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 0 0 18c1.5 0 2-1 2-2s-1-1.5-1-2.5S14 15 15 15h2a4 4 0 0 0 4-4c0-4.4-4-8-9-8z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7.5" r="1"/><circle cx="14.5" cy="7.5" r="1"/>',
 "search": '<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2M8.5 11h5M11 8.5v5"/>',
 "ai": '<rect x="5" y="7" width="14" height="11" rx="3"/><path d="M12 3v4M9 12h.01M15 12h.01M9.5 15.5h5M2.5 11.5v3M21.5 11.5v3"/>',
 "refresh": '<path d="M20 11a8 8 0 0 0-14.6-4.5M4 4v4h4M4 13a8 8 0 0 0 14.6 4.5M20 20v-4h-4"/>',
 "shield": '<path d="M12 3l8 3v5c0 5-3.4 8.6-8 10-4.6-1.4-8-5-8-10V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "store": '<path d="M4 9l1.5-5h13L20 9M4 9v11h16V9M4 9c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 2 3s2-1.3 2-3c0 1.7 1.3 3 3 3s3-1.3 3-3M10 20v-5h4v5"/>',
 "rocket": '<path d="M14 4c3.5 0 6 2.5 6 6-2 4-5 6.5-8 8l-6-6c1.5-3 4-6 8-8zM9 15l-3 3M6.5 13.5L4 13l2.5-3H9M10.5 17.5L11 20l3-2.5V15"/><circle cx="15" cy="9" r="1.5"/>',
 "bag": '<path d="M5 8h14l-1 12H6zM9 8V6a3 3 0 0 1 6 0v2"/>',
 "food": '<path d="M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10M17 3c-2 0-3 3-3 6s1 3 3 3v9"/>',
 "home": '<path d="M3 11l9-7 9 7M5 9.5V20h14V9.5M10 20v-6h4v6"/>',
 "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
 "building": '<path d="M4 21V5l8-2v18M12 8h8v13M2 21h20M7 8h2M7 12h2M7 16h2M15 12h2M15 16h2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "chat": '<path d="M20 12a8 8 0 0 1-11.7 7.1L4 20l1-4A8 8 0 1 1 20 12z"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
}
def icon(name, size=24, sw=1.8):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

SOC = {
 "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/>',
 "facebook": '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8z"/>',
 "linkedin": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
 "tiktok": '<path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5M14 3c.5 2.5 2.5 4.5 5 4.5"/>',
 "youtube": '<rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="M10 9.5v5l4.5-2.5z"/>',
}

def mock(p, extra=""):
    cls = "mock" + (" serif" if p.get("serif") else "") + (" center" if p.get("center") else "")
    st = f'--mbg:{p["bg"]};--mink:{p["ink"]};--macc:{p["acc"]};--mimg:{p["img"]};--mtile:{p["tile"]};--mcols:{p.get("cols",3)}'
    title = extra or "&nbsp;"
    return (f'<div class="{cls}" style="{st}" aria-hidden="true"><div class="mn"><b></b><i></i><i></i><i></i></div>'
            f'<div class="mh"><div><div class="t">{title}</div><div class="s"></div><div class="s"></div><span class="c"></span></div><div class="im"></div></div>'
            f'<div class="row">' + "<div></div>" * p.get("cols", 3) + '</div></div>')

SVC_PAL = {
 "corporate": dict(bg="#ffffff", ink="#202020", acc="#f4cc28", img="linear-gradient(135deg,#5ab8ff,#b9a6ff)", tile="#f2f2f0"),
 "shop": dict(bg="#ffffff", ink="#202020", acc="#ff7a59", img="linear-gradient(160deg,#ffe7a6,#ff7a59)", tile="#fff1e8", cols=4),
 "dashboard": dict(bg="#ffffff", ink="#1d1b3a", acc="#b9a6ff", img="linear-gradient(140deg,#efeaff,#5ab8ff)", tile="#f3f0ff", cols=4),
 "brand": dict(bg="#202020", ink="#ffffff", acc="#f4cc28", img="linear-gradient(140deg,#f4cc28,#ff7a59)", tile="#2d2d2d", center=True),
 "seo": dict(bg="#ffffff", ink="#202020", acc="#3dd6a0", img="linear-gradient(140deg,#d8fff0,#3dd6a0)", tile="#eefaf5"),
 "chat": dict(bg="#ffffff", ink="#202020", acc="#5ab8ff", img="linear-gradient(140deg,#e3f2ff,#5ab8ff)", tile="#eef6ff"),
 "redesign": dict(bg="#fffaf0", ink="#202020", acc="#f4cc28", img="linear-gradient(140deg,#fff1bd,#f4cc28)", tile="#f2f2f0"),
 "monitor": dict(bg="#ffffff", ink="#202020", acc="#3dd6a0", img="linear-gradient(140deg,#f2f2f0,#3dd6a0)", tile="#f2f2f0", cols=4),
}

def post_art(p, i):
    c1, c2, c3 = p["pal"]
    shapes = [
      f'<circle cx="460" cy="90" r="150" fill="{c2}" opacity=".9"/><rect x="60" y="150" width="300" height="190" rx="18" fill="{c3}"/><rect x="84" y="178" width="150" height="14" rx="7" fill="{c2}"/><rect x="84" y="206" width="220" height="10" rx="5" fill="{c2}" opacity=".3"/><rect x="84" y="226" width="180" height="10" rx="5" fill="{c2}" opacity=".3"/><rect x="84" y="268" width="96" height="34" rx="17" fill="{c1}"/>',
      f'<rect x="80" y="60" width="440" height="270" rx="22" fill="{c3}"/><rect x="80" y="60" width="440" height="40" rx="22" fill="{c2}" opacity=".12"/><circle cx="300" cy="215" r="80" fill="{c1}"/><path d="M262 215l26 26 52-52" stroke="{c2}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<rect x="70" y="90" width="210" height="230" rx="22" fill="{c3}"/><rect x="320" y="90" width="210" height="230" rx="22" fill="{c2}"/><circle cx="175" cy="170" r="44" fill="{c1}"/><circle cx="425" cy="170" r="44" fill="{c3}" opacity=".9"/><rect x="110" y="250" width="130" height="14" rx="7" fill="{c2}" opacity=".7"/><rect x="360" y="250" width="130" height="14" rx="7" fill="{c3}" opacity=".7"/>',
      f'<rect x="200" y="40" width="200" height="320" rx="34" fill="{c2}"/><rect x="214" y="56" width="172" height="288" rx="24" fill="{c3}"/><rect x="232" y="80" width="136" height="136" rx="16" fill="{c1}"/><rect x="232" y="232" width="100" height="12" rx="6" fill="{c2}"/><rect x="232" y="296" width="136" height="30" rx="15" fill="{c1}"/>',
      f'<circle cx="300" cy="200" r="150" fill="{c3}"/><circle cx="270" cy="180" r="70" fill="none" stroke="{c2}" stroke-width="18"/><path d="M322 232l60 60" stroke="{c2}" stroke-width="22" stroke-linecap="round"/><rect x="236" y="168" width="70" height="24" rx="12" fill="{c1}"/>',
      f'<rect x="60" y="80" width="220" height="240" rx="18" fill="{c3}" opacity=".35"/><rect x="320" y="60" width="240" height="280" rx="18" fill="{c3}"/><rect x="344" y="90" width="190" height="90" rx="12" fill="{c2}"/><rect x="344" y="200" width="120" height="12" rx="6" fill="{c1}"/><path d="M286 200h26" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
      f'<rect x="150" y="90" width="300" height="220" rx="60" fill="{c2}"/><circle cx="245" cy="190" r="22" fill="{c3}"/><circle cx="355" cy="190" r="22" fill="{c3}"/><rect x="250" y="250" width="100" height="14" rx="7" fill="{c3}"/><path d="M300 90V50" stroke="{c2}" stroke-width="10"/><circle cx="300" cy="44" r="14" fill="{c3}"/>',
      f'<path d="M80 320L220 200l90 60 200-170" stroke="{c2}" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="510" cy="90" r="30" fill="{c3}"/><rect x="80" y="340" width="440" height="10" rx="5" fill="{c2}" opacity=".25"/>',
    ]
    return f'<svg viewBox="0 0 600 400" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{E(p["title"])} illustration"><rect width="600" height="400" fill="{c1}"/>{shapes[i % len(shapes)]}</svg>'

def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"

def abs_url(path):
    return SITE_URL + "/" + path

def crumbs_html(cur, items):
    lis = "".join(f'<li><a href="{url(cur, p)}">{E(n)}</a></li>' if p is not None else f'<li aria-current="page">{E(n)}</li>' for n, p in items)
    schema = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, **({"item": abs_url(p)} if p is not None else {"item": abs_url(cur)})} for i, (n, p) in enumerate(items)]}
    return f'<ol class="crumbs">{lis}</ol>', schema

NAV = [("Home", "en/"), ("Services", "en/services/"), ("Industries", "en/industries/"), ("Our Work", "en/work/"), ("About", "en/about/"), ("Contact", "en/contact/")]

def header(cur, active):
    links = "".join(f'<a href="{url(cur, p)}"' + (' aria-current="page"' if active == p else "") + f'>{n}</a>' for n, p in NAV)
    lang = ""
    if len(LANGS) > 1:
        lang = '<details class="lang"><summary aria-label="Language">EN ▾</summary><ul>' + "".join(f'<li><a href="#" hreflang="{l}">{l.upper()}</a></li>' for l in LANGS) + "</ul></details>"
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap">
<a class="logo" href="{url(cur, "en/")}" aria-label="WEB-U home">WEB-<span class="u">U</span></a>
<nav class="nav" id="menu" aria-label="Main">{links}<a class="btn btn-y" href="{url(cur, "en/start-a-project/")}">Start a project {AR}</a></nav>
{lang}
<a class="btn btn-d btn-sm" href="{url(cur, "en/start-a-project/")}">Start a project {AR}</a>
<button class="burger" aria-label="Menu" aria-controls="menu" aria-expanded="false"><i></i></button>
</div></header>'''

def footer(cur):
    col = lambda title, items: f'<div><h4>{title}</h4><ul>' + "".join(f'<li><a href="{url(cur, p)}">{E(n)}</a></li>' for n, p in items) + "</ul></div>"
    soc = "".join(f'<a data-cfg="social.{k}" href="#" target="_blank" rel="noopener" aria-label="{k.title()}"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{v}</svg></a>' for k, v in SOC.items())
    return f'''<footer class="ftr"><div class="wrap">
<div class="top">
<div class="about"><a class="logo" href="{url(cur, "en/")}">WEB-<span class="u">U</span></a>
<p>WEB-U creates websites, online stores, brands and automations that help businesses of every size grow online.</p>
<ul>
<li><a data-cfg="email" href="#"><span data-cfg-text></span></a></li>
<li><a data-cfg="phone" href="#"><span data-cfg-text></span></a></li>
<li><a href="{url(cur, "en/contact/")}">Contact the team</a></li>
</ul>
<div class="soc" style="margin-top:14px">{soc}</div></div>
{col("Services", [(s["name"], f'en/services/{s["slug"]}/') for s in SERVICES[:6]] + [("All services", "en/services/")])}
{col("Industries", [(i["name"], f'en/industries/{i["slug"]}/') for i in INDUSTRIES[:6]] + [("All industries", "en/industries/")])}
{col("Agency", [("Our Work", "en/work/"), ("About", "en/about/"), ("Pricing", "en/pricing/"), ("Blog", "en/blog/"), ("Start a project", "en/start-a-project/")])}
{col("Legal", [("Legal notice", "en/legal-notice/"), ("Privacy policy", "en/privacy-policy/"), ("Contact", "en/contact/")])}
</div>
<div class="giant" aria-hidden="true">WEB-<span class="u">U</span></div>
<div class="bottom"><span>© <span data-year>{TODAY[:4]}</span> WEB-U. All rights reserved.</span><span>Your business. Our digital world.</span></div>
</div></footer>
<a class="wa" data-cfg="whatsapp" href="#" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><svg width="28" height="28" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8 0-1.3.7-2 1-2.3.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.4.6-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.4z"/></svg></a>'''

def page(path, title, desc, body, active=None, schema=None, og_type="website", noindex=False):
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, active=active, schema=schema or [], og_type=og_type, noindex=noindex))

def render(pg):
    cur = pg["path"]
    full_title = pg["title"] if "WEB-U" in pg["title"] else f'{pg["title"]} | WEB-U'
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{abs_url(cur.replace("en/", l + "/", 1))}">' for l in LANGS)
    alt += f'<link rel="alternate" hreflang="x-default" href="{abs_url(cur)}">'
    schemas = "".join(jsonld(s) for s in pg["schema"])
    body = resolve(cur, pg["body"])
    return f'''<!DOCTYPE html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(full_title)}</title>
<meta name="description" content="{E(pg["desc"])}">
{'<meta name="robots" content="noindex">' if pg["noindex"] else ""}
<link rel="canonical" href="{abs_url(cur)}">
{alt}
<meta property="og:type" content="{pg["og_type"]}">
<meta property="og:title" content="{E(full_title)}">
<meta property="og:description" content="{E(pg["desc"])}">
<meta property="og:url" content="{abs_url(cur)}">
<meta property="og:image" content="{SITE_URL}/assets/img/og.png">
<meta property="og:site_name" content="WEB-U">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f4cc28">
<link rel="icon" href="{url(cur, "assets/img/favicon.svg")}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600;700&family=Montserrat:wght@900&family=DM+Serif+Display&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{url(cur, "assets/css/site.css")}">
{schemas}
</head>
<body>
{header(cur, pg["active"])}
<main id="main">
{body}
</main>
{footer(cur)}
<script type="application/json" id="i18n">{json.dumps(I18N, ensure_ascii=False)}</script>
<script src="{url(cur, "assets/js/config.js")}"></script>
<script src="{url(cur, "assets/js/site.js")}" defer></script>
</body>
</html>
'''

def cta_band(title="Ready to grow online?", text="Tell us about your project. You will get a clear plan and a tailored quote, with no obligation."):
    return f'''<section class="sec"><div class="wrap"><div class="ctab rv">
<div><h2>{title}</h2><p>{text}</p></div>
<div class="cta-row"><a class="btn btn-d" href="{{page:estimator}}">Start your project {AR}</a><a class="btn btn-o" href="{{page:contact}}">Contact us</a></div>
</div></div></section>'''

def proj_card(p, i=0):
    return f'''<a class="proj rv d{i % 3}" href="{{work:{p["slug"]}}}" data-cat="{p["cat"]}">
<div class="shot" style="background:{p["pal"]["shot"]}"><span class="demo">DEMO PROJECT</span>{mock(p["pal"], E(p["name"]))}</div>
<div class="meta"><h3>{E(p["name"])}</h3><span class="cat">{E(p["catname"])}</span></div></a>'''

def svc_card(s, i):
    return f'''<a class="scard rv d{i % 4}" href="{{svc:{s["slug"]}}}"><span class="num">{i + 1:02d}</span><span class="ico">{icon(s["icon"], 26)}</span>
<h3>{E(s["name"])}</h3><p>{E(s["short"])}</p><span class="more">Learn more {AR}</span></a>'''

def post_card(p, i):
    return f'''<a class="post rv d{i % 3}" href="{{blog:{p["slug"]}}}"><div class="art">{post_art(p, POSTS.index(p))}</div>
<span class="cat">{E(p["cat"])}</span><h3>{E(p["title"])}</h3><p>{E(p["excerpt"])}</p></a>'''

def faq_html(faqs):
    return '<div class="faq">' + "".join(f'<details><summary>{E(q)}</summary><p>{a}</p></details>' for q, a in faqs) + "</div>"

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]}

PROCESS = [("Discover", "We learn about your business, your customers and your goals, then define the scope together."),
           ("Design", "You see and comment on real page designs before any development starts."),
           ("Build", "We develop, connect your tools, add content and test on every screen size."),
           ("Launch & grow", "We launch, track results and keep improving with you over time.")]

def process_html(steps=PROCESS):
    return f'<div class="steps" style="--n:{len(steps)}">' + "".join(
        f'<div class="step rv d{i % 4}"><span class="dot">{i + 1}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, (t, d) in enumerate(steps)) + "</div>"

ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "WEB-U", "url": SITE_URL + "/",
       "logo": SITE_URL + "/assets/img/logo.svg", "slogan": "Your business. Our digital world.",
       "description": "WEB-U is a digital agency creating websites, e-commerce stores, custom web platforms, branding, SEO and AI automation for businesses of every size."}

# ---------------------------------------------------------------- HOME
def build_home():
    cur = "en/"
    hero = f'''<section class="hero"><div class="wrap">
<div>
<p class="eyebrow">International digital agency</p>
<h1><span class="l2">Your business.</span><span class="l2">Our digital world.</span></h1>
<p class="lead">From your first website to a complete digital transformation, we create the digital tools that move your business forward.</p>
<div class="cta-row"><a class="btn btn-y" href="{{page:estimator}}">Start your project {AR}</a><a class="btn btn-o" href="{url(cur, "en/services/")}">Explore our services</a></div>
<div class="trust"><span class="chip"><b></b>Websites</span><span class="chip"><b style="background:var(--coral)"></b>E-commerce</span><span class="chip"><b style="background:var(--sky)"></b>SEO</span><span class="chip"><b style="background:var(--lilac)"></b>AI & automation</span></div>
</div>
<div class="stage" aria-label="Illustration: a website, an online store on a phone, sales, search and chatbot cards" role="img">
<div class="ring"></div><div class="disc"></div><div class="bigu">U</div>
<div class="win w-main float"><div class="bar"><i></i><i></i><i></i><s></s></div>
<div class="pg"><div><div class="ln k" style="width:90%"></div><div class="ln k" style="width:65%"></div><div class="ln" style="width:95%"></div><div class="ln" style="width:80%"></div><span class="pill"></span></div><div class="pic"></div></div>
<div class="tiles"><div></div><div></div><div></div></div></div>
<div class="phone float d2"><div class="scr"><div class="ln k" style="width:55%;height:8px;margin:2px 0 4px"></div><div class="prod"></div><div class="ln k" style="width:80%;height:8px"></div><div class="ln" style="width:50%;height:7px"></div><div class="buy">Add to cart</div></div></div>
<div class="card-f f-sales float d3"><span class="ic">{icon("cart", 20)}</span><span>New order<small>Online store</small></span><svg class="spark" viewBox="0 0 84 30" aria-hidden="true"><path d="M2 26l14-8 12 4 16-14 14 6 24-12" fill="none" stroke="#3dd6a0" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
<div class="card-f f-seo float"><span class="ic">{icon("search", 20)}</span><span>Found on Google<small>Local search</small></span></div>
<div class="card-f f-chat float d2"><span class="ic">{icon("ai", 20)}</span><span>“Hi! How can I help you today?”<small>AI assistant</small></span></div>
</div>
</div></section>'''
    words = ["Websites", "E-commerce", "Custom platforms", "Branding", "SEO", "AI & automation", "Redesign", "Support"]
    mq = '<div class="mq" aria-hidden="true"><div class="tr">' + ("<span>" + "</span><span>".join(words) + "</span>") * 2 + "</div></div>"
    pillars = [("web", "Build your presence", "A professional website and brand that make the right first impression."),
               ("target", "Attract customers", "Google visibility and clear messages that bring in qualified visitors."),
               ("cart", "Sell products", "Online stores with simple checkout, payments and shipping."),
               ("gear", "Automate operations", "AI assistants and workflows that save time every week.")]
    intro = f'''<section class="sec warm"><div class="wrap intro">
<div class="rv"><p class="eyebrow">Why WEB-U</p><h2>We make digital work <span class="hl">for you.</span></h2>
<p class="lead" style="margin-top:24px">WEB-U helps businesses build their online presence, attract customers, sell products and automate operations. We are not a one-off supplier: we are a long-term digital partner who grows with your business, from the first website to complete digital solutions.</p>
<a class="link" href="{url(cur, "en/about/")}">About our approach {AR}</a></div>
<div class="pillars">''' + "".join(f'<div class="pillar rv d{i}"><span class="n">{icon(ic, 22)}</span><h3>{t}</h3><p>{d}</p></div>' for i, (ic, t, d) in enumerate(pillars)) + '</div></div></section>'
    services = f'''<section class="sec" id="services"><div class="wrap">
<div class="shead"><div class="rv"><p class="eyebrow">Services</p><h2>Complete digital solutions.</h2></div><p class="lead rv d1">Everything your business needs online, designed and delivered by one team. Start with one service, add the next when you are ready.</p></div>
<div class="sgrid">{"".join(svc_card(s, i) for i, s in enumerate(SERVICES))}</div></div></section>'''
    tabs = "".join(f'<button class="tab" role="tab" id="tab-{d["slug"]}" aria-controls="pn-{d["slug"]}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{E(d["name"])}<span>{i + 1:02d}</span></button>' for i, d in enumerate(INDUSTRIES))
    panels = "".join(f'''<div class="panel" role="tabpanel" id="pn-{d["slug"]}" aria-labelledby="tab-{d["slug"]}"{"" if i == 0 else " hidden"}>
<span class="chip">{icon(d["icon"], 16)} {E(d["name"])}</span><h3 style="margin-top:18px">{E(d["h1"])}</h3><p style="color:var(--mute)">{E(d["short"])}</p>
<div class="cols"><div class="bad"><h4>Common challenges</h4><ul>{"".join(f"<li>{E(c)}</li>" for c in d["challenges"][:3])}</ul></div>
<div><h4>How we help</h4><ul>{"".join(f"<li>{E(c)}</li>" for c in d["solutions"][:3])}</ul></div></div>
<a class="btn btn-d btn-sm" href="{{ind:{d["slug"]}}}">Solutions for {E(d["name"].lower() if d["slug"] != "ecommerce" else "e-commerce")} {AR}</a></div>''' for i, d in enumerate(INDUSTRIES))
    industries = f'''<section class="sec yel" id="industries"><div class="wrap">
<div class="shead"><div class="rv"><p class="eyebrow">Industries</p><h2>Solutions for your industry.</h2></div><p class="lead rv d1" style="color:#3d3410">Every sector has its own challenges. Choose yours to see how we help.</p></div>
<div class="ind" data-tabs><div class="tabs" role="tablist" aria-label="Industries">{tabs}</div><div>{panels}</div></div></div></section>'''
    work = f'''<section class="sec"><div class="wrap">
<div class="shead"><div class="rv"><p class="eyebrow">Our work</p><h2>What WEB-U can build.</h2></div><p class="lead rv d1">Demo projects that show the range of what we design and develop, from corporate sites to booking platforms. Each one is a concept, clearly labelled.</p></div>
<div class="pgrid">{"".join(proj_card(p, i) for i, p in enumerate(PROJECTS[:4]))}</div>
<div style="margin-top:40px"><a class="btn btn-o" href="{url(cur, "en/work/")}">See all demo projects {AR}</a></div></div></section>'''
    process = f'''<section class="sec warm"><div class="wrap">
<div class="shead"><div class="rv"><p class="eyebrow">How we work</p><h2>A clear process, from idea to launch.</h2></div><p class="lead rv d1">No jargon and no surprises. You always know what is happening and what comes next.</p></div>
{process_html()}</div></section>'''
    pk = "".join(f'<a href="{url(cur, "en/pricing/")}" class="pillar rv d{i % 3}" style="text-decoration:none;{"background:var(--ink);color:#fff;border-color:var(--ink)" if p.get("pop") else ""}"><h3 style="{"color:#fff" if p.get("pop") else ""}">{p["name"]}</h3><p style="font:800 24px var(--head);color:{"var(--y)" if p.get("pop") else "var(--ink)"};margin:10px 0 4px">{"From " + p["price"] if p["price"] else "Custom quote"}</p><p style="{"color:#d7d7d0" if p.get("pop") else ""}">{E(p["forw"])}</p></a>' for i, p in enumerate(PACKAGES))
    packages = f'''<section class="sec"><div class="wrap">
<div class="shead"><div class="rv"><p class="eyebrow">Packages</p><h2>A package for every stage.</h2></div><div class="rv d1"><p class="lead">Transparent starting prices, from entrepreneurs to enterprise. Your final price is confirmed after we review your project.</p><a class="link" href="{url(cur, "en/pricing/")}" style="margin-top:14px">Compare packages {AR}</a></div></div>
<div class="sgrid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))">{pk}</div></div></section>'''
    blog = f'''<section class="sec soft"><div class="wrap">
<div class="shead"><div class="rv"><p class="eyebrow">Insights</p><h2>Ideas to grow online.</h2></div><div class="rv d1"><p class="lead">Practical guides on websites, e-commerce, Google visibility and AI.</p><a class="link" href="{url(cur, "en/blog/")}" style="margin-top:14px">Read the blog {AR}</a></div></div>
<div class="bposts">{"".join(post_card(p, i) for i, p in enumerate([POSTS[0], POSTS[2], POSTS[6]]))}</div></div></section>'''
    body = hero + mq + intro + services + industries + work + process + packages + blog + cta_band()
    page(cur, "WEB-U | Your business. Our digital world.",
         "WEB-U is an international digital agency creating websites, e-commerce stores, custom platforms, branding, SEO and AI automation for businesses of every size.",
         body, "en/", [ORG, {"@context": "https://schema.org", "@type": "WebSite", "name": "WEB-U", "url": SITE_URL + "/", "inLanguage": "en"}])

# ---------------------------------------------------------------- SERVICES
def build_services():
    cur = "en/services/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Services", None)])
    body = f'''<section class="phero"><div class="wrap">{cr}
<p class="eyebrow">Services</p><h1>Complete digital solutions, <span class="hl">one team.</span></h1>
<p class="lead">WEB-U sells complete digital solutions, not just websites. Pick what you need today; we will be there for what comes next.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="sgrid">{"".join(svc_card(s, i) for i, s in enumerate(SERVICES))}</div></div></section>
<section class="sec warm"><div class="wrap"><div class="shead"><div><p class="eyebrow">Process</p><h2>How every project runs.</h2></div></div>{process_html()}</div></section>''' + cta_band()
    page(cur, "Digital Services: Websites, E-commerce, SEO & AI",
         "Website design, e-commerce, custom web development, branding, SEO, AI automation, redesign and maintenance: explore WEB-U's complete digital services.",
         body, "en/services/", [cs])
    for i, s in enumerate(SERVICES):
        cur = f'en/services/{s["slug"]}/'
        cr, cs = crumbs_html(cur, [("Home", "en/"), ("Services", "en/services/"), (s["name"], None)])
        pal = SVC_PAL[s["mock"]]
        examples = [p for p in PROJECTS if s["slug"] in p["services"]][:2] or PROJECTS[:2]
        others = [x for x in SERVICES if x["slug"] != s["slug"]][:3]
        body = f'''<section class="phero"><div class="wrap">{cr}<div class="grid">
<div><p class="eyebrow">{icon(s["icon"], 18)} {E(s["name"])}</p><h1>{E(s["h1"])}</h1><p class="lead">{E(s["lead"])}</p>
<div class="cta-row"><a class="btn btn-y" href="{{page:estimator}}">Start your project {AR}</a><a class="btn btn-o" href="#faq">Read the FAQ</a></div></div>
<div class="vis rv">{mock(pal, E(s["name"].split(" &")[0]))}<span class="tag">{icon(s["icon"], 16)} {E(s["name"])}</span></div>
</div></div></section>
<section class="sec warm"><div class="wrap split">
<div class="rv"><p class="eyebrow">The service</p><h2>What we do.</h2></div>
<div class="prose rv d1"><p class="lead" style="color:var(--ink)">{E(s["intro"])}</p>
<p><strong>Ideal for:</strong> {E(", ".join(s["for_whom"]))}.</p></div></div></section>
<section class="sec"><div class="wrap"><div class="shead"><div class="rv"><p class="eyebrow">Benefits</p><h2>What you get.</h2></div></div>
<div class="bgrid">{"".join(f'<div class="bcard rv d{j}"><span class="n">{j + 1}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for j, (t, d) in enumerate(s["benefits"]))}</div>
<h3 style="margin:56px 0 20px">Included and available</h3><ul class="feat">{"".join(f"<li>{E(f)}</li>" for f in s["features"])}</ul></div></section>
<section class="sec soft"><div class="wrap"><div class="shead"><div class="rv"><p class="eyebrow">Visual examples</p><h2>Examples of what we build.</h2></div><p class="lead rv d1">Demo projects showing this service in action. They are concepts, not client work.</p></div>
<div class="pgrid">{"".join(proj_card(p, j) for j, p in enumerate(examples))}</div></div></section>
<section class="sec"><div class="wrap"><div class="shead"><div class="rv"><p class="eyebrow">Process</p><h2>How it works.</h2></div></div>{process_html()}</div></section>
<section class="sec warm" id="faq"><div class="wrap split"><div class="rv"><p class="eyebrow">FAQ</p><h2>Questions, answered.</h2><p class="lead" style="margin-top:18px">Something else? <a href="{{page:contact}}">Ask us directly</a>.</p></div>{faq_html(s["faqs"])}</div></section>
<section class="sec" style="padding-bottom:0"><div class="wrap"><div class="shead"><div><p class="eyebrow">Related services</p><h2>Often combined with.</h2></div></div>
<div class="sgrid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr))">{"".join(svc_card(o, SERVICES.index(o)) for o in others)}</div></div></section>''' + cta_band(f"Let's talk about your {s['name'].split(' &')[0].lower()} project.")
        page(cur, s["name"], f'{s["short"]} {s["lead"]}'[:158].rsplit(" ", 1)[0] + ".", body, "en/services/",
             [cs, {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["lead"], "serviceType": s["name"], "provider": {"@type": "Organization", "name": "WEB-U", "url": SITE_URL + "/"}, "url": abs_url(cur)}, faq_schema(s["faqs"])])

# ---------------------------------------------------------------- INDUSTRIES
def build_industries():
    cur = "en/industries/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Industries", None)])
    cards = "".join(f'<a class="icard rv d{i % 4}" href="{{ind:{d["slug"]}}}"><span class="ico">{icon(d["icon"], 24)}</span><h3>{E(d["name"])}</h3><p>{E(d["short"])}</p></a>' for i, d in enumerate(INDUSTRIES))
    body = f'''<section class="phero"><div class="wrap">{cr}<p class="eyebrow">Industries</p><h1>Solutions for <span class="hl">your industry.</span></h1>
<p class="lead">From a neighbourhood café to an international group, every business has different customers and challenges. Here is how we help in each sector.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="igrid">{cards}</div></div></section>''' + cta_band()
    page(cur, "Digital Solutions by Industry", "Websites, e-commerce, SEO and automation tailored to small businesses, startups, restaurants, hotels, real estate, retail, professional services and enterprise.", body, "en/industries/", [cs])
    for d in INDUSTRIES:
        cur = f'en/industries/{d["slug"]}/'
        cr, cs = crumbs_html(cur, [("Home", "en/"), ("Industries", "en/industries/"), (d["name"], None)])
        svcs = [SVC[x] for x in d["services"]]
        body = f'''<section class="phero"><div class="wrap">{cr}<div class="grid">
<div><p class="eyebrow">{icon(d["icon"], 18)} {E(d["name"])}</p><h1>{E(d["h1"])}</h1><p class="lead">{E(d["lead"])}</p>
<div class="cta-row"><a class="btn btn-y" href="{{page:estimator}}">Start your project {AR}</a><a class="btn btn-o" href="#solutions">See our solutions</a></div></div>
<div class="vis rv" style="display:grid;place-items:center;padding:0"><span style="width:46%;aspect-ratio:1;border-radius:32px;background:#fff;display:grid;place-items:center;box-shadow:var(--sh)">{icon(d["icon"], 96, 1.4)}</span><span class="tag">{E(d["name"])}</span></div>
</div></div></section>
<section class="sec warm"><div class="wrap split"><div class="rv"><p class="eyebrow">The challenges</p><h2>What gets in the way.</h2></div>
<ul class="feat rv d1" style="grid-template-columns:minmax(0,1fr)">{"".join(f'<li style="padding-left:18px">{E(c)}</li>' for c in d["challenges"])}</ul></div></section>
<section class="sec" id="solutions"><div class="wrap split"><div class="rv"><p class="eyebrow">Our solutions</p><h2>How WEB-U helps.</h2></div>
<ul class="feat rv d1" style="grid-template-columns:minmax(0,1fr)">{"".join(f"<li>{E(c)}</li>" for c in d["solutions"])}</ul></div></section>
<section class="sec soft"><div class="wrap"><div class="shead"><div><p class="eyebrow">Recommended services</p><h2>The right tools for {E(d["name"].lower())}.</h2></div></div>
<div class="sgrid">{"".join(svc_card(s, SERVICES.index(s)) for s in svcs)}</div></div></section>''' + cta_band(f"Let's build your {d['name'].lower()} presence.")
        page(cur, f'{d["name"]}: Websites & Digital Solutions', (d["lead"])[:158].rsplit(" ", 1)[0] + ".", body, "en/industries/", [cs])

# ---------------------------------------------------------------- WORK
def build_work():
    cur = "en/work/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Our Work", None)])
    filt = "".join(f'<button type="button" data-cat="{k}" aria-pressed="{"true" if k == "all" else "false"}">{E(n)}</button>' for k, n in CATS)
    body = f'''<section class="phero"><div class="wrap">{cr}<p class="eyebrow">Our work</p><h1>What WEB-U <span class="hl">can build.</span></h1>
<p class="lead">A collection of demo projects that show the range of our design and development work across industries.</p>
<p class="disclaimer"><b>DEMO</b><span>These are concept projects created to demonstrate WEB-U's capabilities. The brands are fictional and are not WEB-U clients.</span></p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="filters" data-filters="pg" role="group" aria-label="Filter projects by category">{filt}</div>
<div class="pgrid three" id="pg">{"".join(proj_card(p, i) for i, p in enumerate(PROJECTS))}</div></div></section>''' + cta_band("Your project could be next.")
    page(cur, "Our Work: Demo Projects", "Explore WEB-U demo projects: corporate websites, e-commerce stores, luxury brands, restaurants, real estate, professional services and custom platforms.", body, "en/work/", [cs])
    for i, p in enumerate(PROJECTS):
        cur = f'en/work/{p["slug"]}/'
        cr, cs = crumbs_html(cur, [("Home", "en/"), ("Our Work", "en/work/"), (p["name"], None)])
        nxt = PROJECTS[(i + 1) % len(PROJECTS)]
        svcs = [SVC[x] for x in p["services"]]
        pal2 = dict(p["pal"]); pal2["cols"] = 4
        body = f'''<section class="phero"><div class="wrap">{cr}
<p class="eyebrow">{E(p["catname"])} · Demo project</p><h1>{E(p["name"])}</h1><p class="lead">{E(p["summary"])}</p>
<p class="disclaimer"><b>DEMO</b><span>{E(p["name"])} is a fictional brand. This concept demonstrates the kind of project WEB-U designs and develops; it is not client work.</span></p></div></section>
<section style="padding:0 0 clamp(56px,7vw,100px)"><div class="wrap"><div class="pd-shot rv" style="background:{p["pal"]["shot"]}">{mock(p["pal"], E(p["name"]))}</div></div></section>
<section class="sec warm"><div class="wrap"><div class="pd-grid">
<div class="bcard rv"><span class="n">{icon("target", 18)}</span><h3>The brief</h3><p>{E(p["goal"])}</p></div>
<div class="bcard rv d1"><span class="n">{icon("web", 18)}</span><h3>What we would build</h3><ul style="padding-left:18px;color:var(--mute);margin:8px 0 0">{"".join(f"<li>{E(b)}</li>" for b in p["build"])}</ul></div>
<div class="bcard rv d2"><span class="n">{icon("spark", 18)}</span><h3>Services involved</h3><ul style="padding-left:18px;margin:8px 0 0">{"".join(f'<li><a href="{{svc:{s["slug"]}}}">{E(s["name"])}</a></li>' for s in svcs)}</ul></div>
</div></div></section>
<section class="sec"><div class="wrap"><div class="shead"><div><p class="eyebrow">Responsive design</p><h2>Designed for every screen.</h2></div><p class="lead">Every WEB-U project is designed mobile-first, then refined for tablets and large screens.</p></div>
<div class="pgrid"><div class="shot" style="background:{p["pal"]["shot"]};border-radius:var(--r);aspect-ratio:16/11;padding:7% 7% 0">{mock(pal2)}</div>
<div class="shot" style="background:{p["pal"]["shot"]};border-radius:var(--r);aspect-ratio:16/11;display:grid;place-items:end center;padding-top:7%"><div style="width:42%;height:100%">{mock(dict(p["pal"], cols=2, center=True))}</div></div></div></div></section>
<section class="sec soft"><div class="wrap" style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:20px;align-items:center">
<div><p class="eyebrow">Next demo project</p><h2>{E(nxt["name"])}</h2></div><a class="btn btn-d" href="{{work:{nxt["slug"]}}}">View project {AR}</a></div></section>''' + cta_band("Want something like this?")
        page(cur, f'{p["name"]}: Demo Project', f'{p["summary"]} A WEB-U demo project ({p["catname"].lower()}).', body, "en/work/",
             [cs, {"@context": "https://schema.org", "@type": "CreativeWork", "name": f'{p["name"]} (demo project)', "description": p["summary"], "creator": {"@type": "Organization", "name": "WEB-U"}}])

# ---------------------------------------------------------------- PRICING
def price_html(p):
    if p["price"]:
        return f'<div class="price" data-price="{p["key"]}"><small>Starting from</small>{p["price"]}<small>Final price after project review</small></div>'
    return f'<div class="price" data-price="{p["key"]}"><small>Pricing</small>Custom quote<small>Based on discovery</small></div>'

QUOTE_FLOW = [("Questionnaire", "You describe your project in a few minutes with our project questionnaire."),
              ("Review", "Our team studies your brief, your industry and your goals."),
              ("Discovery call", "A short call to clarify details and answer your questions."),
              ("Personalized proposal", "You receive a detailed PDF proposal with scope, timeline and price."),
              ("Kick-off", "Once approved, we schedule the project and get started.")]

def build_pricing():
    cur = "en/pricing/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Pricing", None)])
    plans = "".join(f'''<div class="plan{" pop" if p.get("pop") else ""} rv d{i % 3}">{'<span class="badge">MOST CHOSEN</span>' if p.get("pop") else ""}
<h3>{p["name"]}</h3><p class="for">{E(p["forw"])}</p>{price_html(p)}
<ul>{"".join(f"<li>{E(x)}</li>" for x in p["inc"])}</ul>
<a class="btn {"btn-y" if p.get("pop") else "btn-o"}" href="{{page:estimator}}">{"Request a custom quote" if not p["price"] else "Get my quote"}</a></div>''' for i, p in enumerate(PACKAGES))
    faqs = [("Is the starting price the final price?", "No. Starting prices show where each package begins for a standard scope. Your final price is confirmed in a personalized proposal after we review your project."),
            ("What affects the final price?", "The number of pages, the design level, features and integrations, e-commerce scope, content, languages and timeline. See the list above."),
            ("Can I combine packages and optional services?", "Yes. Packages are starting points: add any optional or recurring service, or start small and expand later."),
            ("How do I get my personalized quote?", "Fill in the project questionnaire. We review your brief and send a detailed PDF proposal."),
            ("Do you offer monthly services after launch?", "Yes: maintenance, hosting, SEO, technical support, content management and AI automation are available as recurring services.")]
    factors = "".join(f'<div class="bcard rv d{i % 4}"><span class="n">{i + 1}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, (t, d) in enumerate(PRICE_FACTORS))
    rec = "".join(f'<div class="bcard rv d{i % 3}"><span class="n">{icon(ic, 18)}</span><h3>{E(t)}</h3><p>{E(d)}</p><p style="margin-top:12px;color:var(--ink);font-weight:700;font-size:14px">Monthly plan · quoted with your project</p></div>' for i, (ic, t, d) in enumerate(RECURRING))
    body = f'''<section class="phero"><div class="wrap">{cr}<p class="eyebrow">Pricing & packages</p><h1>Transparent starting prices. <span class="hl">Tailored quotes.</span></h1>
<p class="lead">Every package shows where it starts. Your final price is confirmed in a personalized proposal once we have reviewed your project, never before.</p>
<div class="cta-row"><a class="btn btn-y" href="{{page:estimator}}">Start the project questionnaire {AR}</a></div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="prgrid">{plans}</div>
<p style="color:var(--mute);font-size:14.5px;margin-top:18px">Prices in USD, before applicable taxes. Starting prices apply to a standard scope with your content provided.</p></div></section>
<section class="sec warm"><div class="wrap"><div class="shead"><div class="rv"><p class="eyebrow">What affects the price</p><h2>What shapes your final quote.</h2></div><p class="lead rv d1">Two projects in the same package can differ a lot. These are the factors we look at.</p></div>
<div class="bgrid">{factors}</div></div></section>
<section class="sec"><div class="wrap"><div class="shead"><div class="rv"><p class="eyebrow">Recurring services</p><h2>Keep growing after launch.</h2></div><p class="lead rv d1">Optional monthly services to keep your website secure, visible and up to date.</p></div>
<div class="bgrid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))">{rec}</div>
<h3 style="margin:64px 0 18px">Optional one-time services</h3><div class="addons">{"".join(f"<span>{E(a)}</span>" for a in ADDONS)}</div></div></section>
<section class="sec soft"><div class="wrap"><div class="shead"><div class="rv"><p class="eyebrow">How quotes work</p><h2>From questionnaire to proposal.</h2></div></div>{process_html(QUOTE_FLOW)}</div></section>
<section class="sec warm"><div class="wrap split"><div><p class="eyebrow">FAQ</p><h2>About pricing.</h2></div>{faq_html(faqs)}</div></section>''' + cta_band("Get your personalized quote.", "Answer a few questions about your project and receive a detailed proposal from the WEB-U team.")
    offers = [{"@type": "Offer", "name": p["name"], "description": p["forw"], **({"priceSpecification": {"@type": "PriceSpecification", "minPrice": p["price"].replace("$", "").replace(",", ""), "priceCurrency": "USD"}} if p["price"] else {})} for p in PACKAGES]
    page(cur, "Pricing: Websites from $499", "Transparent starting prices: landing pages from $499, websites from $799, e-commerce from $1,899. Enterprise on custom quote. Get a personalized proposal.", body, "en/pricing/",
         [cs, faq_schema(faqs), {"@context": "https://schema.org", "@type": "OfferCatalog", "name": "WEB-U packages", "itemListElement": offers}])

# ---------------------------------------------------------------- ESTIMATOR / QUESTIONNAIRE
def build_estimator():
    cur = "en/start-a-project/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Start a project", None)])
    ch = lambda key, title, short, hint, opts, multi=False, required=True: {"key": key, "title": title, "short": short, "hint": hint, "kind": "choice", "multi": multi, "required": required, "options": opts}
    data = {
        "steps": [
            ch("business", "What type of business do you have?", "Business type", "Choose the option closest to your business.",
               [d["name"] for d in INDUSTRIES] + ["Hotel", "Non-profit", "Other"]),
            ch("category", "What kind of project is it?", "Project category", "Pick the closest match. Not sure? We will advise you.",
               [f'{p["name"]}' + (f' (from {p["price"]})' if p["price"] else " (custom quote)") for p in PACKAGES] + ["Website redesign", "Branding only", "SEO only", "AI & automation only", "Not sure yet"]),
            ch("requirements", "What does your website need?", "Website requirements", "Select everything that applies.",
               ["Contact & quote forms", "Online booking / appointments", "Blog or news", "Multiple languages", "Member / client area", "Photo or video gallery", "AI chatbot", "Copywriting", "Logo & branding", "Not sure yet"], True, False),
            ch("pages", "How many pages do you expect?", "Number of pages", "A rough idea is enough.",
               ["1 page", "2 to 5 pages", "6 to 10 pages", "11 to 20 pages", "More than 20", "Not sure"]),
            ch("ecommerce", "Do you need e-commerce features?", "E-commerce", "Select all that apply, or the first option if you do not sell online.",
               ["No online sales", "Fewer than 20 products", "20 to 200 products", "More than 200 products", "Online payments", "Shipping & delivery", "Inventory management", "Subscriptions", "Multi-currency / international sales"], True, False),
            ch("integrations", "Which tools should we connect?", "Integrations", "Select the tools you use or want to use.",
               ["CRM", "Email marketing", "Booking calendar", "Payment provider", "Accounting software", "WhatsApp", "Google Analytics", "Social media", "None / not sure"], True, False),
            ch("design", "What design style do you prefer?", "Design preferences", "Choose one or more.",
               ["Minimal & elegant", "Bold & colourful", "Corporate & professional", "Luxury & refined", "Warm & friendly", "I already have brand guidelines", "Not sure, I need advice"], True, False),
            ch("budget", "What is your approximate budget?", "Budget range", "This helps us recommend the right scope. It stays confidential.", []),
            ch("timeline", "When would you like to launch?", "Launch date", "An approximate date is fine.",
               ["As soon as possible", "Within 1 month", "In 1 to 3 months", "In 3 to 6 months", "Flexible / not sure"]),
            ch("recurring", "Any ongoing services after launch?", "Ongoing services", "Optional monthly services. You can decide later.",
               [r[1] for r in RECURRING] + ["Not now"], True, False),
            {"key": "contact", "title": "How can we reach you?", "short": "Contact details", "hint": "We will review your brief and come back to you with next steps.", "kind": "contact"},
        ],
        "budgetsFallback": ["To be discussed"],
        "contactFields": [
            {"name": "name", "label": "Full name", "type": "text", "auto": "name", "required": True},
            {"name": "email", "label": "Email", "type": "email", "auto": "email", "required": True},
            {"name": "phone", "label": "Phone", "type": "tel", "auto": "tel"},
            {"name": "company", "label": "Company", "type": "text", "auto": "organization"},
            {"name": "website", "label": "Current website", "type": "url", "auto": "url"},
            {"name": "country", "label": "Country", "type": "text", "auto": "country-name"},
            {"name": "references", "label": "Websites you like (links)", "type": "textarea", "full": True},
            {"name": "message", "label": "Anything else we should know?", "type": "textarea", "full": True},
        ],
        "next": ["We review your brief and your goals.", "We may contact you to clarify a few details.", "You receive a personalized proposal by email, with scope, timeline and price."],
    }
    steps_li = "".join(f'<li><b>{i + 1}</b><span>{E(s["short"])}</span></li>' for i, s in enumerate(data["steps"]))
    body = f'''<section class="phero" style="padding-bottom:40px"><div class="wrap">{cr}<p class="eyebrow">Project questionnaire</p><h1>Start your <span class="hl">project.</span></h1>
<p class="lead">A few quick questions. We turn your answers into a structured brief and prepare a personalized quote. No automatic price: every proposal is reviewed by our team.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
<div class="est" id="estimator"><aside><h3>Your project brief</h3><p>About 4 minutes. Your answers stay in this browser until you send them.</p><ol>{steps_li}</ol></aside>
<div class="body"><div class="prog"><i></i></div><noscript><p>The questionnaire needs JavaScript. You can also <a href="{url(cur, "en/contact/")}">contact us directly</a>.</p></noscript></div></div>
<script type="application/json" id="est-data">{json.dumps(data, ensure_ascii=False)}</script>
<p style="color:var(--mute);font-size:14.5px;margin-top:20px">Prefer to talk first? <a href="{url(cur, "en/contact/")}">Request a free consultation</a><span data-cfg="bookingUrl" style="display:inline"> or <a data-cfg="bookingUrl" href="#" target="_blank" rel="noopener">book a call</a></span>.</p>
</div></section>'''
    page(cur, "Start a Project: Free Project Questionnaire", "Describe your project in a few steps: business, project type, pages, e-commerce, integrations, design, budget and launch date. Get a personalized WEB-U proposal.", body, None, [cs])

# ---------------------------------------------------------------- QUOTE BUILDER (internal)
def build_quote_builder():
    cur = "en/quote-builder/"
    presets = {"packages": [{"name": f'{p["name"]} package', "price": p["price"].replace("$", "").replace(",", "") if p["price"] else ""} for p in PACKAGES],
               "addons": ADDONS, "recurring": [r[1] for r in RECURRING]}
    body = f'''<section class="phero" style="padding-bottom:32px"><div class="wrap"><p class="eyebrow">Internal tool · not indexed</p><h1 style="font-size:clamp(36px,4.6vw,60px)">Quote builder</h1>
<p class="lead">Paste a project brief from the questionnaire, add line items and export a branded PDF proposal with your browser's "Save as PDF".</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap qb" id="qb">
<div class="qb-ed">
<details class="qb-box" open><summary>1. Import a project brief</summary>
<div class="fld"><label for="qb-json">Paste the brief JSON received from the form (optional)</label><textarea id="qb-json" rows="4" placeholder='{{"type":"project-brief", ...}}'></textarea></div>
<button class="btn btn-o btn-sm" type="button" id="qb-import">Import brief</button><p class="qb-msg" id="qb-imsg" role="status"></p></details>
<details class="qb-box" open><summary>2. Client & proposal</summary><div class="fgrid">
<div class="fld"><label for="qb-client">Client name</label><input id="qb-client"></div>
<div class="fld"><label for="qb-company">Company</label><input id="qb-company"></div>
<div class="fld"><label for="qb-email">Client email</label><input id="qb-email" type="email"></div>
<div class="fld"><label for="qb-ref">Proposal number</label><input id="qb-ref"></div>
<div class="fld"><label for="qb-date">Date</label><input id="qb-date" type="date"></div>
<div class="fld"><label for="qb-valid">Valid for (days)</label><input id="qb-valid" type="number" min="1" value="30"></div>
<div class="fld"><label for="qb-cur">Currency</label><input id="qb-cur" value="USD"></div>
<div class="fld"><label for="qb-tax">Tax rate (%)</label><input id="qb-tax" type="number" min="0" step="0.001" value="0"></div>
<div class="fld full"><label for="qb-title">Project title</label><input id="qb-title" placeholder="New business website"></div>
<div class="fld full"><label for="qb-summary">Project summary</label><textarea id="qb-summary" rows="4"></textarea></div>
</div></details>
<details class="qb-box" open><summary>3. Line items</summary>
<div class="qb-presets"><label for="qb-preset" class="sr">Add a preset</label><select id="qb-preset"></select><button class="btn btn-d btn-sm" type="button" id="qb-addp">Add</button><button class="btn btn-o btn-sm" type="button" id="qb-add">Blank line</button></div>
<div class="qb-lines" id="qb-lines"></div>
<div class="fgrid" style="margin-top:14px"><div class="fld"><label for="qb-disc">Discount (%)</label><input id="qb-disc" type="number" min="0" max="100" value="0"></div>
<div class="fld"><label for="qb-dep">Deposit to start (%)</label><input id="qb-dep" type="number" min="0" max="100" value="50"></div></div></details>
<details class="qb-box"><summary>4. Timeline & terms</summary>
<div class="fld"><label for="qb-time">Estimated timeline</label><input id="qb-time" placeholder="4 to 6 weeks"></div>
<div class="fld" style="margin-top:12px"><label for="qb-terms">Terms & notes</label><textarea id="qb-terms" rows="5">Prices exclude applicable taxes unless stated. A deposit is due to schedule the project; the balance is due at launch. Content (text, images) to be provided by the client unless included above. Recurring services are billed monthly and can be cancelled with 30 days notice.</textarea></div></details>
<div class="cta-row" style="margin-top:18px"><button class="btn btn-y" type="button" id="qb-print">Save as PDF / Print</button><button class="btn btn-o" type="button" id="qb-save">Save draft</button><button class="btn btn-o" type="button" id="qb-new">New proposal</button></div>
<p class="qb-msg" id="qb-smsg" role="status"></p>
</div>
<div class="qb-pv"><div class="doc" id="qb-doc" aria-label="Proposal preview"></div></div>
</div></section>
<script type="application/json" id="qb-data">{json.dumps(presets, ensure_ascii=False)}</script>
<script src="{url(cur, "assets/js/quote.js")}" defer></script>'''
    page(cur, "Quote Builder (internal)", "Internal WEB-U tool to prepare personalized PDF proposals.", body, None, noindex=True)

# ---------------------------------------------------------------- ABOUT
def build_about():
    cur = "en/about/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("About", None)])
    vals = [("Digital should be accessible.", "Great digital tools should not be reserved for big budgets. We scale solutions to each business, from a first website to a complete platform."),
            ("Every business deserves a strong presence.", "A neighbourhood restaurant and an international group both deserve to be found, understood and chosen online."),
            ("Design and technology must create value.", "Beautiful is not enough. Every page, feature and automation should help you win customers or save time."),
            ("Every project needs a clear purpose.", "We start with your goals and measure what matters, so you always know why something is built.")]
    body = f'''<section class="phero"><div class="wrap">{cr}<p class="eyebrow">About WEB-U</p><h1>Built around <span class="hl">your ambition.</span></h1>
<p class="lead">WEB-U is a digital agency that creates websites, online stores, brands and automations for businesses of every size: accessible enough for a first project, sophisticated enough for major companies.</p></div></section>
<section class="sec warm"><div class="wrap"><div class="shead"><div><p class="eyebrow">Our philosophy</p><h2>What we believe.</h2></div></div>
<div class="values">{"".join(f'<div class="val rv d{i % 2}"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, (t, d) in enumerate(vals))}</div></div></section>
<section class="sec"><div class="wrap split"><div class="rv"><p class="eyebrow">Our approach</p><p class="big-quote">A long-term partner, not a one-off supplier.</p></div>
<div class="prose rv d1"><p class="lead" style="color:var(--ink)">We take the time to understand your business before proposing anything. Then we design, build and launch with you, and stay by your side to improve and grow.</p>
<ul class="feat" style="grid-template-columns:minmax(0,1fr);margin-top:24px"><li>Clear communication, no technical jargon</li><li>Transparent quotes and timelines</li><li>Designs you approve before development</li><li>Websites you can update yourself</li><li>Support after launch</li></ul></div></div></section>
<section class="sec soft"><div class="wrap"><div class="shead"><div><p class="eyebrow">Development process</p><h2>From first call to launch.</h2></div></div>{process_html()}</div></section>''' + cta_band("Let's build something together.")
    page(cur, "About WEB-U: Built Around Your Ambition", "WEB-U is a digital agency creating accessible, high-quality websites, e-commerce, branding, SEO and automation. Discover our philosophy and approach.", body, "en/about/", [cs, ORG])

# ---------------------------------------------------------------- CONTACT
def build_contact():
    cur = "en/contact/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Contact", None)])
    body = f'''<section class="phero" style="padding-bottom:40px"><div class="wrap">{cr}<p class="eyebrow">Contact</p><h1>Let's talk about <span class="hl">your project.</span></h1>
<p class="lead">Request a free consultation, ask a question or tell us about your idea. We reply to every message.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap cgrid">
<div class="cways">
<a class="cway" href="{url(cur, "en/start-a-project/")}"><span class="ic">{icon("spark", 22)}</span><span><small>Fastest way to a quote</small><b>Use the project estimator</b></span></a>
<a class="cway" data-cfg="email" href="#"><span class="ic">{icon("mail", 22)}</span><span><small>Email</small><b data-cfg-text></b></span></a>
<a class="cway" data-cfg="phone" href="#"><span class="ic">{icon("phone", 22)}</span><span><small>Phone</small><b data-cfg-text></b></span></a>
<a class="cway" data-cfg="whatsapp" href="#" target="_blank" rel="noopener"><span class="ic">{icon("chat", 22)}</span><span><small>WhatsApp</small><b>Chat with us</b></span></a>
<a class="cway" data-cfg="bookingUrl" href="#" target="_blank" rel="noopener"><span class="ic">{icon("cal", 22)}</span><span><small>Appointment</small><b>Book a free consultation call</b></span></a>
</div>
<div class="fbox">
<h2 style="font-size:clamp(26px,2.6vw,34px);margin-bottom:8px">Free project consultation</h2><p style="color:var(--mute)">Fields marked optional can be left empty.</p>
<form data-contact novalidate class="fgrid" style="margin-top:22px">
<div class="fld"><label for="c-name">Full name</label><input id="c-name" name="name" autocomplete="name" required></div>
<div class="fld"><label for="c-email">Email</label><input id="c-email" name="email" type="email" autocomplete="email" required></div>
<div class="fld"><label for="c-phone">Phone <i>(optional)</i></label><input id="c-phone" name="phone" type="tel" autocomplete="tel"></div>
<div class="fld"><label for="c-company">Company <i>(optional)</i></label><input id="c-company" name="company" autocomplete="organization"></div>
<div class="fld full"><label for="c-topic">Subject</label><select id="c-topic" name="topic"><option>Free project consultation</option><option>New website</option><option>Online store</option><option>Website redesign</option><option>Branding</option><option>SEO & Google visibility</option><option>AI & automation</option><option>Maintenance & support</option><option>Other question</option></select></div>
<div class="fld full"><label for="c-msg">Your message</label><textarea id="c-msg" name="message" required></textarea></div>
<div class="hp" aria-hidden="true"><label>Leave empty<input name="website2" tabindex="-1" autocomplete="off"></label></div>
<label class="chk full"><input type="checkbox" name="consent" required><span>I agree that WEB-U may use this information to answer my request, as described in the <a href="{url(cur, "en/privacy-policy/")}">privacy policy</a>.</span></label>
<div class="full"><button class="btn btn-y" type="submit">Send message {AR}</button></div>
</form>
<div data-out style="margin-top:18px" aria-live="polite"></div>
</div></div></section>'''
    page(cur, "Contact WEB-U: Free Project Consultation", "Contact WEB-U for a free project consultation about your website, online store, branding, SEO or automation project.", body, "en/contact/", [cs])

# ---------------------------------------------------------------- BLOG
def build_blog():
    cur = "en/blog/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Blog", None)])
    body = f'''<section class="phero"><div class="wrap">{cr}<p class="eyebrow">Blog</p><h1>Ideas to <span class="hl">grow online.</span></h1>
<p class="lead">Practical, jargon-free guides on websites, e-commerce, Google visibility, conversion and AI.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="bposts">{"".join(post_card(p, i) for i, p in enumerate(POSTS))}</div></div></section>''' + cta_band()
    page(cur, "Blog: Websites, E-commerce, SEO & AI Guides", "Practical guides from WEB-U on website costs, e-commerce platforms, Google visibility, website redesign, AI and conversion.", body, "en/blog/", [cs])
    for i, p in enumerate(POSTS):
        cur = f'en/blog/{p["slug"]}/'
        cr, cs = crumbs_html(cur, [("Home", "en/"), ("Blog", "en/blog/"), (p["title"], None)])
        words = len(re.sub(r"<[^>]+>", " ", p["body"]).split())
        rel = [POSTS[(i + 1) % len(POSTS)], POSTS[(i + 2) % len(POSTS)], POSTS[(i + 3) % len(POSTS)]]
        body = f'''<section class="phero" style="padding-bottom:32px"><div class="wrap"><div class="article">{cr}<p class="eyebrow">{E(p["cat"])}</p><h1 style="font-size:clamp(36px,4.8vw,64px)">{E(p["title"])}</h1>
<p class="lead" style="margin:20px 0 0">{E(p["excerpt"])}</p><div class="ameta"><span>WEB-U team</span><span>{max(2, round(words / 220))} min read</span></div></div></div></section>
<section style="padding-bottom:clamp(56px,7vw,100px)"><div class="wrap"><article class="article"><div class="art">{post_art(p, i)}</div>{p["body"]}
<div class="ctab" style="margin-top:56px;grid-template-columns:minmax(0,1fr)"><div><h2 style="font-size:clamp(26px,3vw,38px)">Have a project in mind?</h2><p>Describe it in a few minutes and get a tailored proposal from WEB-U.</p></div><div class="cta-row" style="justify-content:flex-start"><a class="btn btn-d" href="{{page:estimator}}">Start your project {AR}</a></div></div>
</article></div></section>
<section class="sec soft"><div class="wrap"><div class="shead"><div><p class="eyebrow">Keep reading</p><h2>Related articles.</h2></div></div><div class="bposts">{"".join(post_card(r, j) for j, r in enumerate(rel))}</div></div></section>'''
        page(cur, p["title"], p["desc"], body, "en/blog/",
             [cs, {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "inLanguage": "en", "datePublished": TODAY, "dateModified": TODAY,
                   "author": {"@type": "Organization", "name": "WEB-U"}, "publisher": {"@type": "Organization", "name": "WEB-U", "logo": {"@type": "ImageObject", "url": SITE_URL + "/assets/img/logo.svg"}}, "mainEntityOfPage": abs_url(cur)}], og_type="article")

# ---------------------------------------------------------------- LEGAL
def build_legal():
    cur = "en/legal-notice/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Legal notice", None)])
    body = f'''<section class="phero"><div class="wrap legal">{cr}<h1 style="font-size:clamp(36px,4.6vw,60px)">Legal notice</h1></div></section>
<section class="sec" style="padding-top:0"><div class="wrap legal">
<h2>Website publisher</h2><p>This website is published by WEB-U. You can reach the publisher through the <a href="{url(cur, "en/contact/")}">contact page</a><span data-cfg="email" style="display:inline"> or by email at <a data-cfg="email" href="#"><span data-cfg-text></span></a></span>.</p>
<h2>Intellectual property</h2><p>The content of this website (text, layouts, graphics, logo and code) is protected by intellectual property law. Any reproduction without prior written permission from WEB-U is prohibited.</p>
<h2>Demo projects</h2><p>Projects presented as "demo projects" are fictional concepts created to illustrate WEB-U's capabilities. The brand names used in them are invented and do not refer to WEB-U clients.</p>
<h2>Liability</h2><p>WEB-U makes every effort to keep the information on this website accurate and up to date, but cannot guarantee that it is complete or free of errors. Articles are provided for general information and do not constitute professional advice.</p>
<h2>External links</h2><p>This website may contain links to third-party websites. WEB-U is not responsible for their content.</p>
</div></section>'''
    page(cur, "Legal Notice", "Legal notice for the WEB-U website: publisher, intellectual property, demo projects and liability.", body, None, [cs])
    cur = "en/privacy-policy/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Privacy policy", None)])
    body = f'''<section class="phero"><div class="wrap legal">{cr}<h1 style="font-size:clamp(36px,4.6vw,60px)">Privacy policy</h1><p class="lead">How WEB-U collects and uses the information you share through this website.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap legal">
<h2>Information we collect</h2><p>We only collect the information you choose to send us through our contact form and project estimator: your name, email address and, if you provide them, your phone number, company, website, country, project details and budget range.</p>
<h2>How we use it</h2><ul><li>To answer your request and prepare a proposal</li><li>To follow up on your project</li><li>To improve our services</li></ul><p>We do not sell your personal information.</p>
<h2>Storage and service providers</h2><p>Form submissions may be processed by service providers that help us receive and manage requests (for example a form-handling service or a customer relationship management tool). They may only use your data to provide that service.</p>
<h2>Cookies and analytics</h2><p>If analytics are enabled on this website, they help us understand how pages are used. The project estimator stores your answers temporarily in your browser session so you do not lose them while filling it in; they are removed when the session ends.</p>
<h2>How long we keep your data</h2><p>We keep your information for as long as needed to handle your request and any resulting business relationship, then delete or anonymize it.</p>
<h2>Your rights</h2><p>You can ask to access, correct or delete your personal information at any time through the <a href="{url(cur, "en/contact/")}">contact page</a>.</p>
<h2>Updates</h2><p>We may update this policy. The latest version is always available on this page.</p>
</div></section>'''
    page(cur, "Privacy Policy", "How WEB-U collects, uses and protects the information you share through its website forms and project estimator.", body, None, [cs])

def build_404():
    body = f'''<section class="phero" style="min-height:60vh;display:grid;place-items:center;text-align:center"><div class="wrap">
<p class="eyebrow" style="justify-content:center">Error 404</p><h1>This page took a <span class="hl">wrong turn.</span></h1>
<p class="lead" style="margin:22px auto 32px">The page you are looking for does not exist or has moved.</p>
<div class="cta-row" style="justify-content:center"><a class="btn btn-y" href="{{page:home}}">Back to home</a><a class="btn btn-o" href="{{page:contact}}">Contact us</a></div></div></section>'''
    page("en/404/", "Page not found", "The page you are looking for does not exist.", body, None, noindex=True)

# ---------------------------------------------------------------- WRITE
def write():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(SRC, "assets"), os.path.join(OUT, "assets"))
    for pg in PAGES:
        d = os.path.join(OUT, pg["path"]); os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(render(pg))
    # 404 at root for hosts that look for it
    shutil.copy(os.path.join(OUT, "en/404/index.html"), os.path.join(OUT, "404.html")) if not PREVIEW else None
    # root redirect to default language
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        target = "en/index.html" if PREVIEW else PREFIX + "/en/"
        f.write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>WEB-U</title><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="claude:search" content="WEB-U digital agency website: websites, e-commerce, branding, SEO and AI automation. Bright white and yellow design with services, industries, demo portfolio, pricing packages, project estimator and blog."><link rel="canonical" href="{SITE_URL}/en/"><link rel="alternate" hreflang="x-default" href="{SITE_URL}/en/"><meta http-equiv="refresh" content="0; url={target}"><script>location.replace("{target}")</script></head><body><a href="{target}">WEB-U, English</a></body></html>')
    urls = [pg for pg in PAGES if not pg["noindex"]]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for pg in urls:
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{abs_url(pg["path"].replace("en/", l + "/", 1))}"/>' for l in LANGS)
        sm.append(f'<url><loc>{abs_url(pg["path"])}</loc><lastmod>{TODAY}</lastmod>{alts}</url>')
    sm.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(sm))
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: {PREFIX}/en/404/\nDisallow: {PREFIX}/en/quote-builder/\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    if not PREVIEW and not PREFIX:
        open(os.path.join(OUT, "CNAME"), "w").write(urlparse(SITE_URL).netloc + "\n")
        open(os.path.join(OUT, ".nojekyll"), "w").write("")
    print(f"{len(PAGES)} pages -> {OUT} ({'preview' if PREVIEW else 'production'})")

def resolve_extra():
    # {page:home} used by 404
    global resolve
    old = resolve
    def r2(cur, text):
        text = text.replace("{page:home}", url(cur, "en/"))
        return old(cur, text)
    resolve = r2

if __name__ == "__main__":
    resolve_extra()
    build_home(); build_services(); build_industries(); build_work(); build_pricing(); build_estimator()
    build_about(); build_contact(); build_blog(); build_legal(); build_404(); build_quote_builder()
    write()
