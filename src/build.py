#!/usr/bin/env python3
"""Build the WEB-U static website.

usage: python3 build.py OUTDIR [--preview] [--site-url https://www.your-domain.com]

--preview  writes relative links ending in index.html (works from a file system or any sub-folder).
default    writes clean root-relative URLs (/en/services/) for production hosting.
"""
import os, sys, json, html, shutil, datetime, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib
import hero_overlay
from content import SERVICES, INDUSTRIES, PROJECTS, PACKAGES, ADDONS, POSTS, RECURRING, PRICE_FACTORS
CONTENT_KEYS = ["SERVICES", "INDUSTRIES", "PROJECTS", "PACKAGES", "ADDONS", "POSTS", "RECURRING", "PRICE_FACTORS"]

SRC = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[1:]
OUT = args[0] if args and not args[0].startswith("--") else os.path.join(SRC, "..", "dist")
PREVIEW = "--preview" in args
SITE_URL = "https://www.web-u.com"
if "--site-url" in args:
    SITE_URL = args[args.index("--site-url") + 1].rstrip("/")
from urllib.parse import urlparse
PREFIX = urlparse(SITE_URL).path.rstrip("/")  # e.g. "/web-u" on GitHub Pages project sites
LANG = "en"          # language being built (set by the main loop)
LANGS = ["en", "fr", "es"]
HTML_LANG = {"en": "en", "fr": "fr-CA", "es": "es-MX"}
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

I18N_L = {"en": I18N,
 "fr": {"required": "Ce champ est obligatoire.", "badEmail": "Entrez une adresse courriel valide.", "badUrl": "Entrez une adresse web valide.",
  "copy": "Copier le résumé", "copied": "Copié", "sending": "Envoi…", "emailIt": "Envoyer par courriel",
  "sentOk": "Merci! Votre demande est envoyée. L'équipe WEB-U vous revient rapidement.",
  "sentFail": "Désolé, le message n'a pas pu partir. Copiez le résumé ci-dessous et envoyez-le-nous autrement.",
  "notConnected": "L'envoi en ligne n'est pas encore branché. Copiez votre résumé ci-dessous pour le garder.",
  "notConnectedEmail": "L'envoi en ligne n'est pas encore branché. Copiez votre résumé ou envoyez-le par courriel ci-dessous.",
  "ctTitle": "Demande sur le site WEB-U", "briefTitle": "Résumé de projet WEB-U",
  "fName": "Nom", "fEmail": "Courriel", "fPhone": "Téléphone", "fCompany": "Entreprise", "fTopic": "Sujet",
  "back": "Retour", "next": "Continuer", "getBrief": "Envoyer mon projet", "optional": "facultatif",
  "pickOne": "Choisissez au moins une option.",
  "thanks": "Merci {name}, on a bien reçu votre projet.", "yourRef": "Votre numéro de référence :",
  "consent": "J'accepte que WEB-U utilise ces renseignements pour répondre à ma demande, comme le décrit la politique de confidentialité."},
 "es": {"required": "Este campo es obligatorio.", "badEmail": "Escribe un correo electrónico válido.", "badUrl": "Escribe una dirección web válida.",
  "copy": "Copiar resumen", "copied": "Copiado", "sending": "Enviando…", "emailIt": "Enviar por correo",
  "sentOk": "¡Gracias! Tu solicitud fue enviada. El equipo de WEB-U te contactará pronto.",
  "sentFail": "Lo sentimos, el mensaje no se pudo enviar. Copia el resumen de abajo y mándanoslo por otro medio.",
  "notConnected": "El envío en línea todavía no está conectado. Copia tu resumen abajo para guardarlo.",
  "notConnectedEmail": "El envío en línea todavía no está conectado. Copia tu resumen o mándalo por correo abajo.",
  "ctTitle": "Consulta desde el sitio de WEB-U", "briefTitle": "Resumen de proyecto WEB-U",
  "fName": "Nombre", "fEmail": "Correo", "fPhone": "Teléfono", "fCompany": "Empresa", "fTopic": "Asunto",
  "back": "Atrás", "next": "Continuar", "getBrief": "Enviar mi proyecto", "optional": "opcional",
  "pickOne": "Elige al menos una opción.",
  "thanks": "Gracias {name}, recibimos tu proyecto.", "yourRef": "Tu número de referencia:",
  "consent": "Acepto que WEB-U use esta información para responder a mi solicitud, como se describe en el aviso de privacidad."}}

# ---------------------------------------------------------------- helpers
def lp(path):
    """Page path in the language being built: 'en/services/' -> 'fr/services/'."""
    return LANG + path[2:] if path.startswith("en/") and LANG != "en" else path

def url(cur, target, keep=False):
    """Link from page path `cur` (e.g. 'en/services/') to `target` (page path, asset path or '#id')."""
    if target.startswith(("http", "mailto:", "tel:", "#")):
        return target
    if not keep and target != "en/quote-builder/":
        target = lp(target)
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

ICONS_EXTRA = {
 "qr": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM18 18h3v3h-3zM14 20h1M20 14h1"/>',
 "img": '<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-9 9"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
}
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

PHOTOS = {
 "svc": {"website-design-development": "svc-web", "ecommerce-development": "svc-shop", "custom-web-development": "svc-custom", "branding-visual-identity": "svc-brand",
         "seo-google-visibility": "svc-seo", "ai-automation": "svc-ai", "website-redesign": "svc-redesign", "maintenance-support": "svc-support"},
 "ind": {"small-business": "ind-small", "startups": "ind-startup", "ecommerce": "ind-ecom", "restaurants-hospitality": "ind-resto", "real-estate": "ind-realty",
         "professional-services": "ind-pro", "retail": "ind-retail", "corporate-enterprise": "ind-corp"},
 "work": {"northfield-partners": "pj-corp", "peak-supply-co": "pj-shop", "maison-lumiere": "pj-lux", "casa-verde-trattoria": "pj-resto", "harbor-key-realty": "pj-realty",
          "clarity-law": "pj-law", "atelier-nord": "pj-studio", "bookflow": "pj-booking"},
 "blog": {"do-social-media-bring-customers": "bl-social", "visibility-takes-consistency": "bl-consist", "why-my-website-is-not-on-google": "bl-hidden", "facebook-page-is-not-a-website": "bl-facebook", "restaurant-online-menu-qr-code": "bl-qr", "what-is-a-domain-name": "bl-domain", "email-with-your-domain-name": "bl-email", "why-your-google-business-profile-matters": "bl-gbp", "a-website-nobody-finds-is-useless": "bl-found", "how-much-does-a-professional-website-cost": "bl-cost", "why-your-business-needs-a-website": "bl-why", "shopify-vs-woocommerce": "bl-shopify",
          "how-to-start-selling-online": "bl-sell", "how-to-improve-your-google-visibility": "bl-seo", "website-redesign-when-is-it-time": "bl-redesign",
          "how-ai-can-transform-your-business": "bl-ai", "how-to-convert-website-visitors-into-customers": "bl-convert"},
}
REVIEWS = "Recommended by 100% of reviewers · 26 Facebook reviews"

def strip_tags(h):
    return re.sub(r"<[^>]+>", "", h)

def photo(cur, key, alt, eager=False, cls=""):
    # A photo with text baked in has one file per language (key-fr.webp...).
    if os.path.exists(os.path.join(SRC, "assets/img/photos", f"{key}-{LANG}.webp")):
        key = f"{key}-{LANG}"
    return (f'<img class="ph {cls}" src="{url(cur, "assets/img/photos/" + key + ".webp")}" alt="{E(alt)}" width="1000" height="750"'
            + (' fetchpriority="high"' if eager else ' loading="lazy"') + ' decoding="async">')

def stars():
    return '<span class="okb" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 20 20"><path d="M5 10.5l3 3 7-8" fill="none" stroke="#202020" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'

def logo_html(cur, lang="en"):
    return f'<a class="logo" href="{url(cur, lang + "/", keep=True)}" aria-label="WEB-U, agence web, home"><span class="lw">WEB-<span class="u">U</span></span><span class="ls">AGENCE WEB</span></a>'

def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"

def abs_url(path):
    return SITE_URL + "/" + path

def crumbs_html(cur, items):
    lis = "".join(f'<li><a href="{url(cur, p)}">{E(n)}</a></li>' if p is not None else f'<li aria-current="page">{E(n)}</li>' for n, p in items)
    schema = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, **({"item": abs_url(lp(p))} if p is not None else {"item": abs_url(cur)})} for i, (n, p) in enumerate(items)]}
    return f'<ol class="crumbs">{lis}</ol>', schema

NAV = [("Home", "en/"), ("Services", "en/services/"), ("Industries", "en/industries/"), ("Our Work", "en/work/"), ("About", "en/about/"), ("Blog", "en/blog/"), ("Contact", "en/contact/")]
NAV_T = {"en": ["Home", "Services", "Industries", "Our Work", "About", "Blog", "Contact"],
         "fr": ["Accueil", "Services", "Secteurs", "Réalisations", "À propos", "Blogue", "Contact"],
         "es": ["Inicio", "Servicios", "Industrias", "Proyectos", "Nosotros", "Blog", "Contacto"]}
START_T = {"en": "Start a project", "fr": "Démarrer un projet", "es": "Iniciar un proyecto"}
HOME_LANGS = ["en", "fr", "es"]

def header(cur, active, lang="en"):
    links = "".join(f'<a href="{url(cur, p)}"' + (' aria-current="page"' if active == p else "") + f'>{n}</a>' for n, (_, p) in zip(NAV_T[lang], NAV))
    sw = '<div class="lsw" aria-label="Language">' + "".join(
        f'<a href="{url(cur, (l + cur[2:]) if cur != "en/quote-builder/" else l + "/start-a-project/", keep=True)}" hreflang="{l}"' + (' aria-current="true"' if l == lang else "") + f'>{l.upper()}</a>' for l in HOME_LANGS) + "</div>"
    st = START_T[lang]
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap">
{logo_html(cur, lang)}
<nav class="nav" id="menu" aria-label="Main">{links}<a class="btn btn-y" href="{url(cur, "en/start-a-project/")}">{st} {AR}</a></nav>
{sw}
<a class="btn btn-d btn-sm" href="{url(cur, "en/start-a-project/")}">{st} {AR}</a>
<button class="burger" aria-label="Menu" aria-controls="menu" aria-expanded="false"><i></i></button>
</div></header>'''

FL = {"en": ["All services", "All industries", "Our Work", "About", "Pricing", "Blog", "Start a project", "Legal notice", "Privacy policy", "Contact", "web agency"],
      "fr": ["Tous les services", "Tous les secteurs", "Réalisations", "À propos", "Prix", "Blogue", "Démarrer un projet", "Avis légal", "Politique de confidentialité", "Contact", "agence web"],
      "es": ["Todos los servicios", "Todas las industrias", "Proyectos", "Nosotros", "Precios", "Blog", "Iniciar un proyecto", "Aviso legal", "Aviso de privacidad", "Contacto", "agencia web"]}
FT = {"en": ("WEB-U creates websites, online stores, brands and automations that help businesses of every size grow online.", "Contact the team", "Services", "Industries", "Agency", "Legal", "All rights reserved.", "Since 2009 · Your business. Our digital world."),
      "fr": ("WEB-U crée des sites web, des boutiques en ligne, des marques et des automatisations qui aident les entreprises de toutes tailles à grandir en ligne.", "Écrire à l'équipe", "Services", "Secteurs", "Agence", "Légal", "Tous droits réservés.", "Depuis 2009 · Votre entreprise. Notre univers numérique."),
      "es": ("WEB-U crea sitios web, tiendas en línea, marcas y automatizaciones que ayudan a empresas de todos los tamaños a crecer en internet.", "Contactar al equipo", "Servicios", "Industrias", "Agencia", "Legal", "Todos los derechos reservados.", "Desde 2009 · Tu negocio. Nuestro mundo digital.")}

def footer(cur, lang="en"):
    ft = FT[lang]
    mod = importlib.import_module("content" if lang == "en" else "content_" + lang)
    SERVICES, INDUSTRIES = mod.SERVICES, mod.INDUSTRIES
    col = lambda title, items: f'<div><h4>{title}</h4><ul>' + "".join(f'<li><a href="{url(cur, p)}">{E(n)}</a></li>' for n, p in items) + "</ul></div>"
    soc = "".join(f'<a data-cfg="social.{k}" href="#" target="_blank" rel="noopener" aria-label="{k.title()}"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{v}</svg></a>' for k, v in SOC.items())
    return f'''<footer class="ftr"><div class="wrap">
<div class="top">
<div class="about">{logo_html(cur)}
<p>{ft[0]}</p>
<ul>
<li><a data-cfg="email" href="#"><span data-cfg-text></span></a></li>
<li><a data-cfg="phone" href="#"><span data-cfg-text></span></a></li>
<li><a href="{url(cur, "en/contact/")}">{ft[1]}</a></li>
</ul>
<div class="soc" style="margin-top:14px">{soc}</div></div>
{col(ft[2], [(s["name"], f'en/services/{s["slug"]}/') for s in SERVICES[:6]] + [(FL[lang][0], "en/services/")])}
{col(ft[3], [(i["name"], f'en/industries/{i["slug"]}/') for i in INDUSTRIES[:6]] + [(FL[lang][1], "en/industries/")])}
{col(ft[4], [(FL[lang][2], "en/work/"), (FL[lang][3], "en/about/"), (FL[lang][4], "en/pricing/"), (FL[lang][5], "en/blog/"), (FL[lang][6], "en/start-a-project/")])}
{col(ft[5], [(FL[lang][7], "en/legal-notice/"), (FL[lang][8], "en/privacy-policy/"), (FL[lang][9], "en/contact/")])}
</div>
<div class="giant" aria-hidden="true">WEB-<span class="u">U</span></div>
<div class="bottom"><span>© <span data-year>{TODAY[:4]}</span> WEB-U, {FL[lang][10]}. {ft[6]}</span><span>{ft[7]}</span></div>
</div></footer>
<a class="wa" data-cfg="whatsapp" href="#" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><svg width="28" height="28" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8 0-1.3.7-2 1-2.3.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.4.6-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.4z"/></svg></a>'''

def page(path, title, desc, body, active=None, schema=None, og_type="website", noindex=False, lang=None, alts=None, raw=None):
    if path == "en/quote-builder/" and LANG != "en":
        return
    lang = LANG
    sub = path[2:] if path.startswith("en/") else path[2:]
    path = lang + sub
    if alts is None:
        alts = [(l, l + sub) for l in LANGS] if path[3:] not in ("404/", "quote-builder/") else [(lang, path)]
    if lang != "en":
        body, title, desc = tr(body), tr(title), tr(desc)
        schema = json.loads(tr(json.dumps(schema or [], ensure_ascii=False), json_safe=True))
    if raw:
        body = body.replace("<!--RAW-->", raw)
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, active=active, schema=schema or [], og_type=og_type, noindex=noindex, lang=lang, alts=alts))

UI = {}   # {"fr": {english: french}, "es": {...}} loaded from ui_fr.py / ui_es.py

def tr(text, json_safe=False):
    table = UI.get(LANG, {})
    for en in sorted(table, key=len, reverse=True):
        if en in text:
            val = table[en]
            if json_safe and '"' not in en:
                val = val.replace('"', "'")
            text = text.replace(en, val)
    return text

def render(pg):
    global LANG
    LANG = pg["lang"]  # header/footer links must point to the page's own language
    cur = pg["path"]
    full_title = pg["title"] if "WEB-U" in pg["title"] else f'{pg["title"]} | WEB-U'
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{abs_url(ap)}">' for l, ap in pg["alts"])
    alt += f'<link rel="alternate" hreflang="x-default" href="{abs_url(pg["alts"][0][1])}">'
    schemas = "".join(jsonld(s) for s in pg["schema"])
    body = resolve(cur, pg["body"])
    return f'''<!DOCTYPE html>
<html lang="{HTML_LANG[pg["lang"]]}">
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
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Oswald:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{url(cur, "assets/css/site.css")}">
{schemas}
</head>
<body>
{header(cur, pg["active"], pg["lang"])}
<main id="main">
{body}
</main>
{footer(cur, pg["lang"])}
<script type="application/json" id="i18n">{json.dumps(I18N_L.get(pg["lang"], I18N), ensure_ascii=False)}</script>
<script src="{url(cur, "assets/js/config.js")}"></script>
<script src="{url(cur, "assets/js/site.js")}" defer></script>
</body>
</html>
'''

def cta_band(title="Ready to grow online?", text="Tell us about your project. You will get a clear plan and a tailored quote, with no obligation."):
    return f'''<section class="sec"><div class="wrap"><div class="ctab rv">
<div><h2>{title}</h2><p>{text}</p></div>
<div class="cta-row"><a class="btn btn-d" href="{{page:estimator}}">Start your project {AR}</a></div>
</div></div></section>'''

def proj_card(p, i=0, cur="en/"):
    return f'''<a class="proj rv d{i % 3}" href="{{work:{p["slug"]}}}" data-cat="{p["cat"]}">
<div class="shot"><span class="demo">DEMO PROJECT</span>{photo(cur, PHOTOS["work"][p["slug"]], p["summary"])}</div>
<div class="meta"><h3>{E(p["name"])}</h3><span class="cat">{E(p["catname"])}</span></div></a>'''

def svc_card(s, i):
    return f'''<a class="scard rv d{i % 4}" href="{{svc:{s["slug"]}}}"><span class="num">{i + 1:02d}</span><span class="ico">{icon(s["icon"], 26)}</span>
<h3>{E(s["name"])}</h3><p>{E(s["short"])}</p><span class="more">Learn more {AR}</span></a>'''

def post_card(p, i, cur="en/"):
    return f'''<a class="post rv d{i % 3}" href="{{blog:{p["slug"]}}}"><div class="art">{photo(cur, PHOTOS["blog"][p["slug"]], p["title"])}</div>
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

ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "WEB-U", "alternateName": ["WEB-U agence web", "WEB-U web agency", "web-u.com"], "url": SITE_URL + "/",
       "logo": SITE_URL + "/assets/img/logo-web-u.png", "slogan": "Your business. Our digital world.",
       "foundingDate": "2009", "telephone": "+1-514-998-9328", "email": "info@web-u.com", "sameAs": ["https://www.facebook.com/agencewebu", "https://www.instagram.com/web_u", "https://www.linkedin.com/company/webtonentreprise.com/"],
       "description": "WEB-U is a digital agency creating websites, e-commerce stores, custom web platforms, branding, SEO and AI automation for businesses of every size."}

# ---------------------------------------------------------------- HOME
# Tools strip (Ruby asked for the logos, unmodified). To remove: drop `tools` from the home body.
# TOOL_LOGOS = True shows the product logos (files in assets/img/tools); False shows the names in text.
TOOL_LOGOS = False
TOOLS = [("google-icon", "Google Business Profile"), ("google-ads", "Google Ads"),
         ("google-workspace", "Google Workspace"), ("google-search-console", "Google Search Console")]

def bimg(cur, key, alt, w, h, eager=False, cls=""):
    return (f'<img class="{cls}" src="{url(cur, "assets/img/brand/" + key + ".webp")}" alt="{E(alt)}" width="{w}" height="{h}"'
            + (' fetchpriority="high"' if eager else ' loading="lazy"') + ' decoding="async">')

def bside(cur, key):
    """Surreal brand picture on the right of a page header."""
    return f'<div class="pbrand">{bimg(cur, key, IMGS[key][LANG], 800, 1000, eager=True)}</div>'

IMGS = {"giraffe-builder": {"en": "A giraffe in a yellow hard hat holding up a restaurant website", "fr": "Une girafe en casque jaune qui tient le site web d'un restaurant", "es": "Una jirafa con casco amarillo que sostiene el sitio web de un restaurante"},
        "elephant": {"en": "An elephant squeezed into a yellow phone booth", "fr": "Un éléphant coincé dans une cabine téléphonique jaune", "es": "Un elefante apretado en una cabina telefónica amarilla"},
        "whale": {"en": "A humpback whale squeezed into a small yellow bathtub", "fr": "Une baleine à bosse coincée dans une petite baignoire jaune", "es": "Una ballena jorobada apretada en una pequeña tina amarilla"},
        "giraffe": {"en": "A giraffe trying to hide behind a small yellow screen", "fr": "Une girafe qui essaie de se cacher derrière un petit paravent jaune", "es": "Una jirafa que intenta esconderse detrás de un pequeño biombo amarillo"},
        "octopus": {"en": "An octopus answering many yellow phones at once", "fr": "Une pieuvre qui répond à plusieurs téléphones jaunes à la fois", "es": "Un pulpo que contesta varios teléfonos amarillos a la vez"},
        "ostrich": {"en": "An ostrich with its head in a yellow bucket", "fr": "Une autruche la tête dans un seau jaune", "es": "Un avestruz con la cabeza metida en una cubeta amarilla"},
        "cat": {"en": "A cat wearing a yellow lion mane", "fr": "Un chat qui porte une crinière de lion jaune", "es": "Un gato con una melena de león amarilla"},
        "door": {"en": "A yellow door standing open in the middle of a desert road at sunset", "fr": "Une porte jaune ouverte au milieu d'une route du désert au coucher du soleil", "es": "Una puerta amarilla abierta en medio de una carretera del desierto al atardecer"}}

SVC_T = {"fr": ["Conception de sites web", "Boutiques en ligne", "Développement sur mesure", "Image de marque", "SEO et visibilité Google", "IA et automatisation", "Refonte de site web", "Entretien et soutien"],
         "es": ["Diseño de sitios web", "Tiendas en línea", "Desarrollo a la medida", "Identidad de marca", "SEO y visibilidad en Google", "IA y automatización", "Rediseño de sitio web", "Mantenimiento y soporte"]}
PKG_T = {"fr": ["Page d'atterrissage", "Site Démarrage", "Site Affaires", "Site Premium", "Boutique en ligne", "Entreprise"],
         "es": ["Landing page", "Sitio Inicial", "Sitio Negocio", "Sitio Premium", "Tienda en línea", "Empresarial"]}

HT = {
"en": dict(
  title="WEB-U, web agency | Websites that get found on Google",
  desc="WEB-U, web agency since 2009: websites, Google Business Profile and SEO, so customers find you. Websites from $499. Free quote in 30 seconds.",
  kick="Web agency since 2009", h1='Your business.<br><span class="u">Our</span> digital world.',
  lead="A beautiful website is good. A website people find on Google is better. We do both.",
  cta="Get my free quote", cta2="See prices", rev1="100% recommend", rev2="26 Facebook reviews", tools="The tools we work with",
  pk="What we fix", ph="Sound familiar?", allsvc="All services",
  probs=[("whale", "Your business grew.", "Your website didn't.", "Your products deserve better. We redo it.", "website-redesign", "Redesign my website"),
         ("giraffe", "Big business.", "Impossible to find.", "Customers search Google. We put you there.", "seo-google-visibility", "Get found on Google"),
         ("octopus", "What if your website", "answered for you?", "Bookings and replies, day and night.", "ai-automation", "Automate my replies"),
         ("ostrich", "Your customers are online.", "Are you?", "Show what you sell. Get the calls.", "website-design-development", "Build my website")],
  stat="of U.S. consumers say a local business needs a website to be credible.",
  src="DreamHost survey, 1,201 U.S. adults, November 2025.", scta="Get my website",
  hk="How it works", hh="Order your website. Delivered in one week.", hl="No meetings, no fuss.",
  steps=[("Choose", "Pick your package."), ("Order", "Answer a few questions. We write your texts."), ("Receive", "Your site is online in one week.")],
  hnote="One week for the Landing Page and Starter Website, once we have your answers and photos. Bigger sites: timeline in your quote.",
  prk="Pricing", prh="Clear starting prices.", prl="Final price confirmed in writing. No surprises.",
  from_="starting price", quote="Quote", custom="custom project", money=lambda v: v,
  dh="Your customers are looking for you.", dp="Order today. Online next week.", dcta="Order my website"),
"fr": dict(
  title="WEB-U, agence web | Des sites qu'on trouve sur Google",
  desc="WEB-U, agence web depuis 2009 : sites web, fiche Google et référencement, pour que vos clients vous trouvent. Sites à partir de 499 $. Soumission en 30 secondes.",
  kick="Agence web depuis 2009", h1='Votre entreprise.<br><span class="u">Notre</span> univers numérique.',
  lead="Un beau site, c'est bien. Un site qu'on trouve sur Google, c'est mieux. On s'occupe des deux.",
  cta="Ma soumission gratuite", cta2="Voir les prix", rev1="Recommandé à 100 %", rev2="26 avis Facebook", tools="Les outils avec lesquels on travaille",
  pk="Ce qu'on règle", ph="Ça vous dit quelque chose?", allsvc="Tous nos services",
  probs=[("whale", "Votre entreprise a grandi.", "Votre site, non.", "Vos produits méritent mieux. On le refait.", "website-redesign", "Refaire mon site"),
         ("giraffe", "Grande entreprise.", "Introuvable en ligne.", "Vos clients cherchent sur Google. On vous y met.", "seo-google-visibility", "Sortir sur Google"),
         ("octopus", "Et si votre site", "répondait à votre place?", "Rendez-vous et réponses, jour et nuit.", "ai-automation", "Automatiser mes réponses"),
         ("ostrich", "Vos clients sont en ligne.", "Et vous?", "Montrez ce que vous vendez. Recevez les appels.", "website-design-development", "Créer mon site")],
  stat="des consommateurs américains disent qu'une entreprise locale a besoin d'un site pour être crédible.",
  src="Sondage DreamHost, 1 201 adultes américains, novembre 2025.", scta="Avoir mon site",
  hk="Comment ça marche", hh="Commandez votre site. Livré en une semaine.", hl="Pas de fla-fla. Droit au but.",
  steps=[("Choisissez", "Votre forfait."), ("Commandez", "Répondez à quelques questions. On écrit vos textes."), ("Recevez", "Votre site en ligne en une semaine.")],
  hnote="Une semaine pour la page d'atterrissage et le site Démarrage, dès qu'on reçoit vos réponses et vos photos. Plus gros sites : délai dans votre soumission.",
  prk="Prix", prh="Des prix de départ clairs.", prl="Prix final confirmé par écrit. Pas de surprise.",
  from_="prix de départ", quote="Sur mesure", custom="soumission personnalisée", money=lambda v: v.replace("$", "").replace(",", " ") + " $",
  dh="Vos clients vous cherchent.", dp="Commandez aujourd'hui. En ligne la semaine prochaine.", dcta="Commander mon site"),
"es": dict(
  title="WEB-U, agencia web | Sitios que se encuentran en Google",
  desc="WEB-U, agencia web desde 2009: sitios web, perfil de Google y SEO, para que tus clientes te encuentren. Sitios desde $499 USD. Cotización en 30 segundos.",
  kick="Agencia web desde 2009", h1='Tu negocio.<br><span class="u">Nuestro</span> mundo digital.',
  lead="Un sitio bonito está bien. Un sitio que encuentran en Google, mejor. Nosotros hacemos las dos cosas.",
  cta="Quiero mi cotización gratis", cta2="Ver precios", rev1="100 % lo recomienda", rev2="26 reseñas en Facebook", tools="Las herramientas con las que trabajamos",
  pk="Lo que resolvemos", ph="¿Te suena?", allsvc="Todos los servicios",
  probs=[("whale", "Tu negocio creció.", "Tu sitio web, no.", "Tus productos merecen más. Lo rehacemos.", "website-redesign", "Rediseñar mi sitio"),
         ("giraffe", "Un gran negocio.", "Imposible de encontrar.", "Tus clientes buscan en Google. Te ponemos ahí.", "seo-google-visibility", "Aparecer en Google"),
         ("octopus", "¿Y si tu sitio web", "contestara por ti?", "Reservaciones y respuestas, de día y de noche.", "ai-automation", "Automatizar mis respuestas"),
         ("ostrich", "Tus clientes están en internet.", "¿Y tú?", "Muestra lo que vendes. Recibe las llamadas.", "website-design-development", "Crear mi sitio")],
  stat="de los consumidores en EE. UU. dicen que un negocio local necesita un sitio web para ser creíble.",
  src="Encuesta de DreamHost, 1,201 adultos de EE. UU., noviembre de 2025.", scta="Quiero mi sitio",
  hk="Cómo funciona", hh="Pide tu sitio web. Listo en una semana.", hl="Sin rodeos. Directo al grano.",
  steps=[("Elige", "Tu paquete."), ("Pide", "Responde unas preguntas. Nosotros escribimos tus textos."), ("Recibe", "Tu sitio en línea en una semana.")],
  hnote="Una semana para la landing page y el Sitio Inicial, en cuanto recibimos tus respuestas y fotos. Sitios más grandes: plazo en tu cotización.",
  prk="Precios", prh="Precios de inicio claros.", prl="Precio final confirmado por escrito. Sin sorpresas.",
  from_="precio desde (USD)", quote="A medida", custom="cotización personalizada", money=lambda v: v,
  dh="Tus clientes te están buscando.", dp="Pídelo hoy. En línea la próxima semana.", dcta="Pedir mi sitio"),
}

SEEN_T = {
 "en": dict(k="Being found", h='A website nobody finds <span class="hl">is useless.</span>', p="We build your website. And we help Google find it: SEO foundations, Google Business Profile, a fast site on phones.",
            stat="of American consumers started their latest search for a local business on Google.", src="BrightLocal, 2026, 1,227 consumers surveyed", cta="Get found", more="Read the article",
            pts=["Google Business Profile set up and complete", "SEO foundations on every page", "A fast site on phones"], next="A website is the start. Active social media and an up-to-date Google profile do the rest.", note="No one can honestly promise first place on Google. We build your site to be found."),
 "fr": dict(k="Être trouvé", h='Un site que personne ne trouve <span class="hl">ne sert à rien.</span>', p="On crée votre site. Et on aide Google à le trouver : bases SEO, fiche Google, site rapide sur cellulaire.",
            stat="des consommateurs américains ont commencé leur dernière recherche d'un commerce local sur Google.", src="BrightLocal, 2026, 1 227 consommateurs sondés", cta="Je veux être trouvé", more="Lire l'article",
            pts=["Fiche Google créée et complète", "Bases SEO sur chaque page", "Un site rapide sur cellulaire"], next="Un site, c'est le début. Des réseaux sociaux actifs et une fiche Google à jour font le reste.", note="Personne ne peut honnêtement promettre la première place sur Google. On bâtit votre site pour être trouvé."),
 "es": dict(k="Que te encuentren", h='Un sitio que nadie encuentra <span class="hl">no sirve de nada.</span>', p="Creamos tu sitio. Y ayudamos a Google a encontrarlo: bases de SEO, perfil de Google, un sitio rápido en el celular.",
            stat="de los consumidores estadounidenses empezaron su última búsqueda de un negocio local en Google.", src="BrightLocal, 2026, 1,227 consumidores encuestados", cta="Quiero que me encuentren", more="Leer el artículo",
            pts=["Perfil de Google creado y completo", "Bases de SEO en cada página", "Un sitio rápido en el celular"], next="Un sitio es el comienzo. Redes sociales activas y un perfil de Google al día hacen el resto.", note="Nadie puede prometer con honestidad el primer lugar en Google. Hacemos tu sitio para que lo encuentren."),
}
SEEN_SRC = "https://www.brightlocal.com/research/consumer-search-behavior-channels/"

def build_home():
    build_home_lang(LANG)

def build_home_lang(lang):
    cur = f"{lang}/"
    T = HT[lang]
    alt = lambda k: IMGS[k][lang]
    svc_names = [s["name"] for s in SERVICES] if lang == "en" else SVC_T[lang]
    pkg_names = [p["name"] for p in PACKAGES] if lang == "en" else PKG_T[lang]
    hero = f"""<section class="bhero"><div class="wrap">
<div class="bh-txt">
<p class="bkick">{T["kick"]}</p>
<h1>{T["h1"]}</h1>
<p class="lead">{E(T["lead"])}</p>
<div class="cta-row"><a class="btn btn-y" href="{{page:estimator}}">{E(T["cta"])} {AR}</a><a class="btn btn-o" href="{url(cur, "en/pricing/")}">{E(T["cta2"])}</a></div>
</div>
<figure class="bh-img">{hero_overlay.hero_svg(LANG, url(cur, "assets/img/brand/giraffe-builder.webp"), url(cur, "assets/img/brand/gerard-photo.webp"), E(alt("giraffe-builder")))}</figure>
</div></section>"""
    if TOOL_LOGOS:
        tl = "".join(f'<li class="lg"><img src="{url(cur, "assets/img/tools/" + f + ".svg")}" alt="" loading="lazy"><span>{E(n)}</span></li>' if f != "google-workspace"
                     else f'<li class="lg"><img class="wm" src="{url(cur, "assets/img/tools/" + f + ".svg")}" alt="{E(n)}" loading="lazy"></li>' for f, n in TOOLS)
    else:
        tl = "".join(f"<li>{E(n)}</li>" for f, n in TOOLS)
    tools = f"""<section class="btools" aria-label="{E(T["tools"])}"><div class="wrap">
<div class="bt-rev">{stars()}<b>{E(T["rev1"])}</b><span>{E(T["rev2"])}</span></div>
<div class="bt-tools"><span class="bt-l">{E(T["tools"])}</span><ul>{tl}</ul></div></div></section>"""
    cards = "".join(f"""<a class="bcardp rv d{i % 2}" href="{{svc:{slug}}}"><figure>{bimg(cur, key, alt(key), 800, 1000)}</figure>
<div><h3>{E(t1)} <span>{E(t2)}</span></h3><p>{E(txt)}</p><span class="more">{E(cta)} {AR}</span></div></a>""" for i, (key, t1, t2, txt, slug, cta) in enumerate(T["probs"]))
    svc_links = "".join(f'<a href="{{svc:{s["slug"]}}}">{E(n)}</a>' for s, n in zip(SERVICES, svc_names))
    problems = f"""<section class="sec bprob"><div class="wrap">
<div class="bsh"><p class="bkick">{E(T["pk"])}</p><h2>{E(T["ph"])}</h2></div>
<div class="bgrid">{cards}</div>
<div class="bsvc"><span>{E(T["allsvc"])}</span>{svc_links}</div>
</div></section>"""
    pct = '<span>%</span>' if lang == "en" else '<span>&nbsp;%</span>'
    stat = f"""<section class="bstat"><div class="wrap">
<figure>{bimg(cur, "cat", alt("cat"), 800, 1000)}</figure>
<div><p class="bnum">69{pct}</p>
<p class="bstx">{E(T["stat"])}</p>
<p class="bsrc">{E(T["src"])}</p>
<a class="btn btn-d" href="{{page:estimator}}">{E(T["scta"])} {AR}</a></div>
</div></section>"""
    prices = "".join(f'<a class="bprice{" pop" if p.get("pop") else ""}" href="{url(cur, "en/pricing/")}"><span>{E(n)}</span><b>{T["money"](p["price"]) if p["price"] else E(T["quote"])}</b><i>{E(T["from_"] if p["price"] else T["custom"])}</i></a>' for p, n in zip(PACKAGES, pkg_names))
    pricing = f"""<section class="sec"><div class="wrap">
<div class="bsh"><p class="bkick">{E(T["prk"])}</p><h2>{E(T["prh"])}</h2><p class="lead">{E(T["prl"])}</p></div>
<div class="bprices">{prices}</div></div></section>"""
    door = f"""<section class="bdoor"><div class="wrap"><h2>{E(T["dh"])}</h2><p>{E(T["dp"])}</p>
<div class="cta-row"><a class="btn btn-d" href="{{page:estimator}}">{E(T["dcta"])} {AR}</a><a class="btn btn-o" data-cfg="phone" href="#"><span data-cfg-text></span></a></div></div>
{bimg(cur, "door", alt("door"), 1800, 1000)}</section>"""
    steps = "".join(f'<li class="rv d{i}"><span class="bsn">{i + 1}</span><h3>{E(t)}</h3><p>{E(d)}</p></li>' for i, (t, d) in enumerate(T["steps"]))
    how = f"""<section class="sec bhow"><div class="wrap">
<div class="bsh"><p class="bkick">{E(T["hk"])}</p><h2>{E(T["hh"])}</h2><p class="lead">{E(T["hl"])}</p></div>
<ol class="bsteps">{steps}</ol>
<p class="bnote">{E(T["hnote"])}</p>
<a class="btn btn-y" href="{url(cur, "en/pricing/")}">{E(T["cta2"])} {AR}</a></div></section>"""
    pricing = pricing.replace('<div class="bprices">', f'<div class="bprices">', 1)
    S = SEEN_T[lang]
    chk = '<svg width="16" height="16" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 10.5l3 3 7-8" fill="none" stroke="#202020" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    seen = f"""<section class="sec bseen" id="visible"><div class="wrap"><div class="bseen-in">
<a class="bseen-img" href="{{blog:a-website-nobody-finds-is-useless}}">{photo(cur, "bl-found", strip_tags(S["h"]))}</a>
<div><p class="bkick">{E(S["k"])}</p><h2>{S["h"]}</h2><p class="lead">{E(S["p"])}</p>
<p class="bseen-stat"><b>52{pct}</b><span>{E(S["stat"])} <a href="{SEEN_SRC}" target="_blank" rel="noopener">{E(S["src"])}</a></span></p>
<ul class="bseen-pts">{"".join(f"<li>{chk}{E(x)}</li>" for x in S["pts"])}</ul>
<p class="bseen-next"><a href="{{blog:visibility-takes-consistency}}">{E(S["next"])} {AR}</a></p>
<div class="cta-row"><a class="btn btn-y" href="{{page:estimator}}">{E(S["cta"])} {AR}</a><a class="btn btn-o" href="{{blog:a-website-nobody-finds-is-useless}}">{E(S["more"])}</a></div>
<p class="bseen-note">{E(S["note"])}</p></div>
</div></div></section>"""
    body = hero + tools + seen + problems + stat + how + pricing + door
    page(cur, T["title"], T["desc"], body, "en/",
         [ORG, {"@context": "https://schema.org", "@type": "WebSite", "name": "WEB-U", "alternateName": ["WEB-U agence web", "web-u.com"], "url": SITE_URL + "/", "inLanguage": {"en": "en", "fr": "fr-CA", "es": "es-MX"}[lang]}],
         )

# ---------------------------------------------------------------- SERVICES
def build_services():
    cur = "en/services/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Services", None)])
    body = f'''<section class="phero"><div class="wrap">{cr}
<div class="grid"><div><p class="eyebrow">Services</p><h1>Complete digital solutions, <span class="hl">one team.</span></h1>
<p class="lead">Pick what you need today; we will be there for what comes next.</p></div>{bside(cur, "octopus")}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="sgrid">{"".join(svc_card(s, i) for i, s in enumerate(SERVICES))}</div></div></section>''' + cta_band()
    page(cur, "Digital Services: Websites, E-commerce, SEO & AI",
         "Website design, e-commerce, custom web development, branding, SEO, AI automation, redesign and maintenance: explore WEB-U's complete digital services.",
         body, "en/services/", [cs])
    for i, s in enumerate(SERVICES):
        cur = f'en/services/{s["slug"]}/'
        cr, cs = crumbs_html(cur, [("Home", "en/"), ("Services", "en/services/"), (s["name"], None)])
        others = [x for x in SERVICES if x["slug"] != s["slug"]][:4]
        body = f'''<section class="phero"><div class="wrap">{cr}<div class="grid">
<div><p class="eyebrow">{E(s["name"])}</p><h1>{E(s["h1"])}</h1><p class="lead">{E(s["lead"])}</p>
<div class="cta-row"><a class="btn btn-y" href="{{page:estimator}}">Start your project {AR}</a><a class="btn btn-o" href="{{page:pricing}}">See pricing</a></div></div>
<div class="pframe">{photo(cur, PHOTOS["svc"][s["slug"]], s["name"], eager=True)}</div>
</div></div></section>
<section class="sec warm"><div class="wrap split">
<div><h2>What you get.</h2><p class="lead" style="margin-top:18px">{E(s["intro"])}</p><p style="color:var(--mute)"><strong style="color:var(--ink)">Ideal for:</strong> {E(", ".join(s["for_whom"]))}.</p></div>
<ul class="feat" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));align-content:start">{"".join(f"<li>{E(f)}</li>" for f in s["features"])}</ul></div></section>
<section class="sec" id="faq"><div class="wrap split"><div><p class="eyebrow">FAQ</p><h2>Questions, answered.</h2><p class="lead" style="margin-top:18px">Something else? <a href="{{page:contact}}">Ask us directly</a>.</p></div>{faq_html(s["faqs"])}</div></section>
<section class="sec soft" style="padding-block:40px"><div class="wrap"><p class="eyebrow">Related services</p><div class="chips">{"".join(f'<a class="chip2" href="{{svc:{o["slug"]}}}">{E(o["name"])} {AR}</a>' for o in others)}</div></div></section>''' + cta_band(f"Let\'s talk about your project.")
        page(cur, s["name"], f'{s["short"]} {s["lead"]}'[:158].rsplit(" ", 1)[0] + ".", body, "en/services/",
             [cs, {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["lead"], "serviceType": s["name"], "provider": {"@type": "Organization", "name": "WEB-U", "url": SITE_URL + "/"}, "url": abs_url(cur)}, faq_schema(s["faqs"])])

# ---------------------------------------------------------------- INDUSTRIES
def build_industries():
    cur = "en/industries/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Industries", None)])
    inds = "".join(f'<a class="itile rv d{i % 4}" href="{{ind:{d["slug"]}}}">{photo(cur, PHOTOS["ind"][d["slug"]], d["name"])}<span>{E(d["name"])} {AR}</span></a>' for i, d in enumerate(INDUSTRIES))
    body = f'''<section class="phero"><div class="wrap">{cr}<div class="grid"><div><p class="eyebrow">Industries</p><h1>Solutions for <span class="hl">your industry.</span></h1>
<p class="lead">Every business has different customers and challenges. Choose yours.</p></div>{bside(cur, "giraffe")}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="itiles">{inds}</div></div></section>''' + cta_band()
    page(cur, "Digital Solutions by Industry", "Websites, e-commerce, SEO and automation tailored to small businesses, startups, restaurants, hotels, real estate, retail, professional services and enterprise.", body, "en/industries/", [cs])
    for d in INDUSTRIES:
        cur = f'en/industries/{d["slug"]}/'
        cr, cs = crumbs_html(cur, [("Home", "en/"), ("Industries", "en/industries/"), (d["name"], None)])
        svcs = [SVC[x] for x in d["services"]]
        body = f'''<section class="phero"><div class="wrap">{cr}<div class="grid">
<div><p class="eyebrow">{E(d["name"])}</p><h1>{E(d["h1"])}</h1><p class="lead">{E(d["lead"])}</p>
<div class="cta-row"><a class="btn btn-y" href="{{page:estimator}}">Start your project {AR}</a></div></div>
<div class="pframe">{photo(cur, PHOTOS["ind"][d["slug"]], d["name"], eager=True)}</div>
</div></div></section>
<section class="sec warm"><div class="wrap"><div class="cmp">
<div class="bcard bad"><h3>The challenges</h3><ul>{"".join(f"<li>{E(c)}</li>" for c in d["challenges"])}</ul></div>
<div class="bcard good"><h3>How WEB-U helps</h3><ul>{"".join(f"<li>{E(c)}</li>" for c in d["solutions"])}</ul></div></div>
<p class="eyebrow" style="margin-top:40px">Recommended services</p><div class="chips">{"".join(f'<a class="chip2" href="{{svc:{s["slug"]}}}">{E(s["name"])} {AR}</a>' for s in svcs)}</div></div></section>''' + cta_band(f"Let\'s build your online presence.")
        page(cur, f'{d["name"]}: Websites & Digital Solutions', (d["lead"])[:158].rsplit(" ", 1)[0] + ".", body, "en/industries/", [cs])

# ---------------------------------------------------------------- WORK
def build_work():
    cur = "en/work/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Our Work", None)])
    filt = "".join(f'<button type="button" data-cat="{k}" aria-pressed="{"true" if k == "all" else "false"}">{E(n)}</button>' for k, n in CATS)
    body = f'''<section class="phero"><div class="wrap">{cr}<div class="grid"><div><p class="eyebrow">Our work</p><h1>What WEB-U <span class="hl">can build.</span></h1>
<p class="disclaimer"><b>DEMO</b><span>These are concept projects created to demonstrate WEB-U\'s capabilities. The brands are fictional and are not WEB-U clients.</span></p></div>{bside(cur, "whale")}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="filters" data-filters="pg" role="group" aria-label="Filter projects by category">{filt}</div>
<div class="pgrid three" id="pg">{"".join(proj_card(p, i, cur) for i, p in enumerate(PROJECTS))}</div></div></section>''' + cta_band("Your project could be next.")
    page(cur, "Our Work: Demo Projects", "Explore WEB-U demo projects: corporate websites, e-commerce stores, luxury brands, restaurants, real estate, professional services and custom platforms.", body, "en/work/", [cs])
    for i, p in enumerate(PROJECTS):
        cur = f'en/work/{p["slug"]}/'
        cr, cs = crumbs_html(cur, [("Home", "en/"), ("Our Work", "en/work/"), (p["name"], None)])
        nxt = PROJECTS[(i + 1) % len(PROJECTS)]
        svcs = [SVC[x] for x in p["services"]]
        body = f'''<section class="phero"><div class="wrap">{cr}<div class="grid">
<div><p class="eyebrow">{E(p["catname"])} · Demo project</p><h1>{E(p["name"])}</h1><p class="lead">{E(p["summary"])}</p>
<p class="disclaimer"><b>DEMO</b><span>{E(p["name"])} is a fictional brand. This concept shows the kind of project WEB-U designs and develops; it is not client work.</span></p></div>
<div class="pframe">{photo(cur, PHOTOS["work"][p["slug"]], p["summary"], eager=True)}</div></div></div></section>
<section class="sec warm"><div class="wrap"><div class="pd-grid">
<div class="bcard"><h3>The brief</h3><p>{E(p["goal"])}</p></div>
<div class="bcard"><h3>What we would build</h3><ul>{"".join(f"<li>{E(b)}</li>" for b in p["build"])}</ul></div>
<div class="bcard"><h3>Services involved</h3><ul>{"".join(f'<li><a href="{{svc:{s["slug"]}}}">{E(s["name"])}</a></li>' for s in svcs)}</ul></div>
</div>
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px;align-items:center;margin-top:40px"><span style="color:var(--mute)">Next demo project: <b style="color:var(--ink)">{E(nxt["name"])}</b></span><a class="btn btn-d btn-sm" href="{{work:{nxt["slug"]}}}">View project {AR}</a></div>
</div></section>''' + cta_band("Want something like this?")
        page(cur, f'{p["name"]}: Demo Project', f'{p["summary"]} A WEB-U demo project ({p["catname"].lower()}).', body, "en/work/",
             [cs, {"@context": "https://schema.org", "@type": "CreativeWork", "name": f'{p["name"]} (demo project)', "description": p["summary"], "creator": {"@type": "Organization", "name": "WEB-U"}}])

# ---------------------------------------------------------------- PRICING
def money(v):
    """'$1,499' in the format of the language being built."""
    return v.replace("$", "").replace(",", "\u00a0") + "\u00a0$" if LANG == "fr" and v else v

def price_html(p):
    if p["price"]:
        return f'<div class="price" data-price="{p["key"]}"><small>Starting from</small>{money(p["price"])}<small>Final price after project review</small></div>'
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
<p style="color:var(--mute);font-size:14.5px;margin-top:18px">Prices in USD, before applicable taxes. Starting prices apply to a standard scope. Website copywriting is included.</p></div></section>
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
    """The 'magic' project form: one question at a time, the visitor's website builds itself live."""
    from magic_text import MT
    cur = "en/start-a-project/"
    T = MT[LANG]
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Start a project", None)])
    pets = {k: url(cur, f"assets/img/brand/{k}.webp") for k in IMGS}
    used = {n for st in (T.get("steps") if isinstance(T.get("steps"), list) else []) if isinstance(st, dict) for n in st.get("icons", {}).values()}
    data = {"t": T, "pets": pets, "privacy": url(cur, "en/privacy-policy/"), "lang": LANG,
            "icons": {n: f'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS.get(n) or ICONS_EXTRA[n]}</svg>' for n in used}}
    body = f'''<section class="phero mhero"><div class="wrap">{cr}<p class="eyebrow">{T["kick"]}</p><h1>{T["h1"]}</h1>
<p class="lead">{E(T["lead"])}</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap">{(f'<p class="mg-preview"><b>APERÇU</b> <a href="{url(cur, "en/questionnaire/")}">Questionnaire détaillé envoyé par courriel →</a></p>' if PREVIEW else "")}<div class="mg" id="magic"><noscript><p>{E(T["noscript"])} <a href="{url(cur, "en/contact/")}">{E(T["contact"])}</a>.</p></noscript></div></div></section>
<!--RAW-->'''
    raw = f'<script type="application/json" id="magic-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>\n<script src="{url(cur, "assets/js/magic.js")}" defer></script>'
    page(cur, T["title"], T["desc"], body, None, [cs], raw=raw)

def build_questionnaire():
    """Detailed questionnaire sent by email to clients who want to go ahead (not in the menu, not indexed)."""
    from quest_text import QT
    cur = "en/questionnaire/"
    T = QT[LANG]
    pets = {k: url(cur, f"assets/img/brand/{k}.webp") for k in IMGS}
    used = {n for st in (T.get("steps") if isinstance(T.get("steps"), list) else []) if isinstance(st, dict) for n in st.get("icons", {}).values()}
    data = {"t": T, "pets": pets, "privacy": url(cur, "en/privacy-policy/"), "lang": LANG,
            "icons": {n: f'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS.get(n) or ICONS_EXTRA[n]}</svg>' for n in used}}
    body = f'''<section class="phero mhero"><div class="wrap"><p class="eyebrow">{T["kick"]}</p><h1>{T["h1"]}</h1>
<p class="lead">{E(T["lead"])}</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="mg" id="quest"><noscript><p>{E(T["noscript"])} <a href="{url(cur, "en/contact/")}">{E(T["contact"])}</a>.</p></noscript></div></div></section>
<!--RAW-->'''
    raw = f'<script type="application/json" id="quest-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>\n<script src="{url(cur, "assets/js/quest.js")}" defer></script>'
    page(cur, T["title"], T["desc"], body, None, [], noindex=True, raw=raw)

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
<div class="fld"><label for="qb-time">Estimated timeline</label><input id="qb-time" placeholder="1 week"></div>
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
    body = f'''<section class="phero"><div class="wrap">{cr}<div class="grid"><div><p class="eyebrow">About WEB-U · Since 2009</p><h1>Built around <span class="hl">your ambition.</span></h1>
<p class="lead">Since 2009, WEB-U has been creating websites, online stores, brands and automations for businesses of every size: accessible enough for a first project, sophisticated enough for major companies.</p><p class="proof">{stars()} {REVIEWS}</p></div>
{bside(cur, "cat")}</div></div></section>
<section class="sec warm"><div class="wrap"><div class="shead"><div><p class="eyebrow">Our philosophy</p><h2>What we believe.</h2></div></div>
<div class="values">{"".join(f'<div class="val rv d{i % 2}"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, (t, d) in enumerate(vals))}</div></div></section>
<section class="sec"><div class="wrap split"><div class="rv"><p class="eyebrow">Our approach</p><p class="big-quote">A long-term partner, not a one-off supplier.</p></div>
<div class="prose rv d1"><p class="lead" style="color:var(--ink)">We take the time to understand your business before proposing anything. Then we design, build and launch with you, and stay by your side to improve and grow.</p>
<ul class="feat" style="grid-template-columns:minmax(0,1fr);margin-top:24px"><li>Clear communication, no technical jargon</li><li>Transparent quotes and timelines</li><li>Designs you approve before development</li><li>Websites you can update yourself</li><li>Support after launch</li></ul></div></div></section>
''' + cta_band("Let's build something together.")
    page(cur, "About WEB-U: Built Around Your Ambition", "WEB-U is a digital agency creating accessible, high-quality websites, e-commerce, branding, SEO and automation. Discover our philosophy and approach.", body, "en/about/", [cs, ORG])

# ---------------------------------------------------------------- CONTACT
def build_contact():
    cur = "en/contact/"
    cr, cs = crumbs_html(cur, [("Home", "en/"), ("Contact", None)])
    body = f'''<section class="phero" style="padding-bottom:40px"><div class="wrap">{cr}<div class="grid"><div><p class="eyebrow">Contact</p><h1>Let's talk about <span class="hl">your project.</span></h1>
<p class="lead">Request a free consultation, ask a question or tell us about your idea. We reply to every message.</p><p class="proof">{stars()} {REVIEWS}</p></div>{bside(cur, "door")}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap cgrid">
<div class="cways">
<a class="cway" href="{url(cur, "en/start-a-project/")}"><span class="ic">{icon("spark", 22)}</span><span><small>Fastest way to a quote</small><b>Use the project estimator</b></span></a>
<a class="cway" data-cfg="email" href="#"><span class="ic">{icon("mail", 22)}</span><span><small>Email</small><b data-cfg-text></b></span></a>
<a class="cway" data-cfg="phone" href="#"><span class="ic">{icon("phone", 22)}</span><span><small>Phone</small><b data-cfg-text></b></span></a>
<a class="cway" data-cfg="social.facebook" href="#" target="_blank" rel="noopener"><span class="ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{SOC["facebook"]}</svg></span><span><small>Facebook & Messenger</small><b>WEB-U on Facebook</b></span></a>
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
    body = f'''<section class="phero"><div class="wrap">{cr}<div class="grid"><div><p class="eyebrow">Blog</p><h1>Ideas to <span class="hl">grow online.</span></h1>
<p class="lead">Practical, jargon-free guides on websites, e-commerce, Google visibility, conversion and AI.</p></div>{bside(cur, "ostrich")}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="bposts">{"".join(post_card(p, i, cur) for i, p in enumerate(POSTS))}</div></div></section>''' + cta_band()
    page(cur, "Blog: Websites, E-commerce, SEO & AI Guides", "Practical guides from WEB-U on website costs, e-commerce platforms, Google visibility, website redesign, AI and conversion.", body, "en/blog/", [cs])
    for i, p in enumerate(POSTS):
        cur = f'en/blog/{p["slug"]}/'
        cr, cs = crumbs_html(cur, [("Home", "en/"), ("Blog", "en/blog/"), (p["title"], None)])
        words = len(re.sub(r"<[^>]+>", " ", p["body"]).split())
        rel = [POSTS[(i + 1) % len(POSTS)], POSTS[(i + 2) % len(POSTS)], POSTS[(i + 3) % len(POSTS)]]
        body = f'''<section class="phero" style="padding-bottom:32px"><div class="wrap"><div class="article">{cr}<p class="eyebrow">{E(p["cat"])}</p><h1 style="font-size:clamp(36px,4.8vw,64px)">{E(p["title"])}</h1>
<p class="lead" style="margin:20px 0 0">{E(p["excerpt"])}</p><div class="ameta"><span>WEB-U team</span><span>{max(2, round(words / 220))} min read</span></div></div></div></section>
<section style="padding-bottom:clamp(56px,7vw,100px)"><div class="wrap"><article class="article"><div class="art">{photo(cur, PHOTOS["blog"][p["slug"]], p["title"], eager=True)}</div>{p["body"]}
<div class="ctab" style="margin-top:56px;grid-template-columns:minmax(0,1fr)"><div><h2 style="font-size:clamp(26px,3vw,38px)">Have a project in mind?</h2><p>Describe it in a few minutes and get a tailored proposal from WEB-U.</p></div><div class="cta-row" style="justify-content:flex-start"><a class="btn btn-d" href="{{page:estimator}}">Start your project {AR}</a></div></div>
</article></div></section>
<section class="sec soft"><div class="wrap"><div class="shead"><div><p class="eyebrow">Keep reading</p><h2>Related articles.</h2></div></div><div class="bposts">{"".join(post_card(r, j, cur) for j, r in enumerate(rel))}</div></div></section>'''
        page(cur, p["title"], p["desc"], body, "en/blog/",
             [cs, {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "inLanguage": HTML_LANG[LANG], "datePublished": TODAY, "dateModified": TODAY,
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
<div class="cta-row" style="justify-content:center"><a class="btn btn-y" href="{{page:home}}">Back to home</a><a class="btn btn-o" href="{{page:contact}}">Contact us</a></div></div></section>\n<!--RAW-->'''
    raw = """<script>(function(){var p=location.pathname;if(/^\\/(en|fr|es|assets)\\//.test(p))return;
var t=/^\\/es-mx/.test(p)?"/es/":/^\\/(post|blog)\\b/.test(p)?"/fr/blog/":/^\\/(contact|soumission)/.test(p)?"/fr/start-a-project/":"/fr/";location.replace(t);})();</script>"""
    page("en/404/", "Page not found", "The page you are looking for does not exist.", body, None, noindex=True, raw=raw)

# Addresses of the old site (Wix) that search engines still show: send them to the new pages.
OLD_URLS = {
    "contact": "fr/contact/", "soumission": "fr/start-a-project/", "es-mx": "es/", "es-mx/contact": "es/contact/",
    "blog": "fr/blog/", "post/comment-lier-votre-instagram-professionnel-avec-facebook": "fr/blog/",
    "blog/top-5-les-pires-sites-web-du-monde-selon-web-u": "fr/blog/",
}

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
    for old, new in OLD_URLS.items():
        d = os.path.join(OUT, old); os.makedirs(d, exist_ok=True)
        target = (url(old + "/", new) if PREVIEW else PREFIX + "/" + new)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>WEB-U</title><link rel="canonical" href="{SITE_URL}/{new}"><meta http-equiv="refresh" content="0; url={target}"><script>location.replace("{target}")</script></head><body><a href="{target}">WEB-U</a></body></html>')
    urls = [pg for pg in PAGES if not pg["noindex"]]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for pg in urls:
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{abs_url(ap)}"/>' for l, ap in pg["alts"]) if len(pg["alts"]) > 1 else ""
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
        text = text.replace("{page:home}", url(cur, "en/"))  # url() maps to the page language
        return old(cur, text)
    resolve = r2

if __name__ == "__main__":
    resolve_extra()
    for LANG in LANGS:
        mod = importlib.import_module("content" if LANG == "en" else "content_" + LANG)
        globals().update({k: getattr(mod, k) for k in CONTENT_KEYS})
        if LANG != "en":
            UI[LANG] = importlib.import_module("ui_" + LANG).UI
        SVC = {s["slug"]: s for s in SERVICES}
        IND = {i["slug"]: i for i in INDUSTRIES}
        CATS = [("all", UI.get(LANG, {}).get("All work", "All work"))] + list(dict.fromkeys((p["cat"], p["catname"]) for p in PROJECTS))
        build_home(); build_services(); build_industries(); build_work(); build_pricing(); build_estimator(); build_questionnaire()
        build_about(); build_contact(); build_blog(); build_legal(); build_404(); build_quote_builder()
    write()
