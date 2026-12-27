# -*- coding: utf-8 -*-
"""Static site generator for andyaltahawi-losangeles.com (Render build).

Content carried over verbatim from the WordPress theme "Altahawi Los Angeles"
(inc/page-content.php, front-page.php, inc/seo.php), with image paths rewritten
to /img/ and the issuer-driven qualifier applied to every current-service
mention of an offering (per the standing instruction). The record and
longfin-statement pages are VERBATIM mirrors — do not redraft.

Design: "Golden Hour" — warm stone ink + porcelain, terracotta-to-gold accents,
Fraunces display serif + Figtree body. New logo: sun-over-horizon "A" monogram.

Run:  python build.py   (writes into ../site/)
"""
import html
import json
import os

from keywords import KEYWORDS

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", "site"))
BASE = "https://andyaltahawi-losangeles.com"
SITE_NAME = "Andy Altahawi — Los Angeles Capital Markets"
EMAIL = "info@directlylisted.com"
WA = "https://wa.me/19495292500?text=Hello%20Mr.%20Altahawi%20%E2%80%94%20I%20would%20like%20to%20discuss%20a%20listing%20matter."

# ---------------------------------------------------------------------------
# Meta descriptions (from inc/seo.php; issuer-driven qualifier applied to
# current-service offering language).
# ---------------------------------------------------------------------------
DESCRIPTIONS = {
    '': 'Andy Altahawi — Los Angeles capital markets advisory. Direct exchange listings on NASDAQ and NYSE without a traditional IPO, issuer-driven Regulation A+ mini-IPO offerings, and cross-border structuring for Southern California companies going public.',
    'about': 'About Andy Altahawi: law degree 1986, bar admission 1988, Ph.D. in Finance (University of Szeged). SVP of Investment Banking at Prudential Securities (1994–1998), founder of Adamson Brothers investment bank (1998–2007, CRD #46684). Series 3, 4, 6, 7, 24, 55, 63, 65, 79. Direct listing specialist serving Los Angeles.',
    'direct-exchange-listings': 'Direct exchange listings on NASDAQ and NYSE: going public without an IPO. Market-set pricing, no lock-up, no underwriting discount. NASDAQ and NYSE direct listing requirements, uplistings from OTC markets, listing advisory by Andy Altahawi in Los Angeles.',
    'regulation-a-going-public': 'Issuer-driven Regulation A+ Tier 2 offerings up to $75 million — the JOBS Act mini-IPO. Testing the waters, Form 1-A, SEC qualification, and pairing an issuer-driven public raise with a NASDAQ or NYSE listing. Plus S-1, Reg D 506(b)/506(c), and Reg S. Andy Altahawi, Los Angeles.',
    'los-angeles': 'Capital markets advisory for Southern California: entertainment and media, aerospace, biotech, consumer brands, and Silicon Beach technology companies going public through direct NASDAQ and NYSE listings and issuer-driven Regulation A+ offerings. Andy Altahawi, Los Angeles.',
    'sec-comments': 'Andy Altahawi public SEC comment letters on regulations in the public discourse: Regulation NMS trade-through rule (S7-2026-20), 24-hour trading roundtable (4-913), electronic delivery (S7-2026-25), and Regulation Crypto Assets (S7-2026-27) — each letter readable in full as a PDF on sec.gov.',
    'record': 'Record and Regulatory History of Andy Altahawi — the four-decade career record with primary sources, maintained on his official website andyaltahawi.com.',
    'longfin-statement': "Mr. Altahawi's statement concerning the Longfin matter is published on his official website, andyaltahawi.com.",
    'gallery': 'Photo gallery of Andy Altahawi — international attorney, listing advisor, and capital markets consultant — at the NYSE, the NASDAQ MarketSite, on Wall Street, and at the Dubai cross-border desk.',
    'sitemap': "Sitemap of andyaltahawi-losangeles.com — every page of Andy Altahawi's Los Angeles capital markets advisory site: direct exchange listings, Regulation A+, the Los Angeles practice, regulatory record, gallery, and contact.",
    'contact': 'Contact Andy Altahawi in Los Angeles for confidential consultations on NASDAQ and NYSE direct listings, issuer-driven Regulation A+ offerings, and cross-border matters. Email info@directlylisted.com or WhatsApp +1 949-529-2500.',
}

PAGES = [
    # slug, url path, title, hero kicker
    ("about", "about", "About Andy Altahawi", "The Advisor · Four Decades"),
    ("direct-exchange-listings", "direct-exchange-listings", "Direct Exchange Listings — NASDAQ & NYSE", "Going Public Without an IPO"),
    ("regulation-a-going-public", "regulation-a-going-public", "Regulation A+ & Going Public", "The JOBS Act Mini-IPO · Issuer-Driven"),
    ("los-angeles", "los-angeles", "The Los Angeles Practice", "Southern California · National Exchanges"),
    ("record", "record", "Record and Regulatory History", "Regulatory · Primary Sources"),
    ("longfin-statement", "record/longfin-statement", "The Longfin Matter — Statement", "Regulatory · Statement"),
    ("sec-comments", "sec-comments", "Andy Altahawi Public SEC Comments on Certain Regulations in the Public Discourse", "Public Rulemaking Record"),
    ("gallery", "gallery", "Gallery — Andy Altahawi", "Photos · Andy Altahawi"),
    ("sitemap", "sitemap", "Sitemap", "Every Page on This Site"),
    ("contact", "contact", "Contact", "Confidential · Without Obligation"),
]

WIDE = {"gallery", "sec-comments"}


def load_content(slug):
    with open(os.path.join(HERE, "content", slug + ".html"), encoding="utf-8") as f:
        return f.read()


# ---------------------------------------------------------------------------
# Brand: sun-over-horizon "A" monogram (inline SVG; uid keeps gradient ids
# unique when the mark appears twice on one page).
# ---------------------------------------------------------------------------
def logo_mark(uid):
    return (
        '<svg class="logo-mark" viewBox="0 0 48 48" width="38" height="38" '
        'xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">'
        '<defs><linearGradient id="sun-%s" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#E2A94F"/><stop offset="1" stop-color="#C2502A"/>'
        '</linearGradient></defs>'
        '<circle cx="31.5" cy="16.5" r="10.5" fill="url(#sun-%s)"/>'
        '<path d="M5.5 41 L18.5 8.5 L31.5 41 H24.9 L18.5 24.2 L12.1 41 Z" fill="currentColor"/>'
        '<rect x="2" y="43.2" width="44" height="2.8" rx="1.4" fill="url(#sun-%s)"/>'
        "</svg>" % (uid, uid, uid)
    )


def brand(uid):
    return (
        '<a class="brand" href="/" aria-label="Andy Altahawi — Los Angeles, home">%s'
        '<span class="brand-text"><b>Andy Altahawi</b>'
        "<i>Los Angeles &middot; Capital Markets</i></span></a>" % logo_mark(uid)
    )


NAV = """
<nav id="site-nav" class="site-nav" aria-label="Primary">
<ul>
<li><a href="/">Home</a></li>
<li><a href="/about/">About</a></li>
<li class="has-sub"><a href="/direct-exchange-listings/">Direct Listings</a>
<ul>
<li><a href="/direct-exchange-listings/">Direct Exchange Listings — NASDAQ &amp; NYSE</a></li>
<li><a href="/regulation-a-going-public/">Regulation A+ &amp; Going Public</a></li>
</ul></li>
<li><a href="/los-angeles/">Los Angeles</a></li>
<li class="has-sub"><a href="/record/">Regulatory</a>
<ul>
<li><a href="/record/">Record &amp; Regulatory History</a></li>
<li><a href="/sec-comments/">Public SEC Comments</a></li>
</ul></li>
<li><a class="nav-cta" href="/contact/">Contact</a></li>
</ul>
</nav>"""

HEADER = """<a class="skip-link" href="#main">Skip to content</a>
<div class="scroll-progress" aria-hidden="true"></div>
<header class="site-header">
<div class="wrap">
%s
<button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">&#9776;<span class="sr-only">Menu</span></button>
%s
</div>
</header>
<main id="main">""" % (brand("h"), NAV)

FOOTER = """</main>
<footer class="site-footer">
<div class="footer-horizon" aria-hidden="true"></div>
<div class="wrap">
<div class="footer-grid">
<div class="footer-about">
<div class="footer-brand">{BRAND}</div>
<p>Listing advisory and consultancy for Southern California and cross-border issuers: direct exchange listings on NASDAQ and NYSE, issuer-driven Regulation A+ offerings, and listing readiness — an international legal practice working in co-counsel with U.S.-admitted securities attorneys.</p>
</div>
<div>
<h4>Advisory</h4>
<ul>
<li><a href="/direct-exchange-listings/">Direct Exchange Listings</a></li>
<li><a href="/regulation-a-going-public/">Regulation A+ &amp; Going Public</a></li>
<li><a href="/los-angeles/">Los Angeles Practice</a></li>
</ul>
</div>
<div>
<h4>Firm</h4>
<ul>
<li><a href="/about/">About</a></li>
<li><a href="/gallery/">Gallery — Andy Altahawi</a></li>
<li><a href="/record/">Record &amp; Regulatory History</a></li>
<li><a href="/sec-comments/">Public SEC Comments</a></li>
<li><a href="/contact/">Contact</a></li>
</ul>
</div>
<div>
<h4>Contact</h4>
<ul>
<li><a href="mailto:info@directlylisted.com">info@directlylisted.com</a></li>
<li><a href="{WA}" target="_blank" rel="noopener">WhatsApp +1 949-529-2500</a></li>
<li><a href="https://www.directlylisted.com" target="_blank" rel="noopener">directlylisted.com</a></li>
<li><a href="https://andyaltahawi.com" target="_blank" rel="noopener">andyaltahawi.com</a></li>
</ul>
</div>
</div>
<div class="footer-disclaimer">
<strong>Important message:</strong> Andy Altahawi is an international non-U.S. attorney and capital markets consultant. Neither he nor Adamson Brothers Corp. is a registered broker-dealer, investment adviser or funding portal. Any fundraising discussed on this site is issuer-driven and self-administered — the issuer conducts its own offering, and the practice acts solely as advisor. Matters requiring U.S. legal advice or legal opinions are handled by U.S.-admitted counsel. Nothing on this website constitutes legal, investment, or tax advice, an offer to sell securities, or a solicitation of an offer to buy securities. Visitors should consult their own qualified advisors before acting on any information presented here.
</div>
<div class="footer-copy">
<span>&copy; 2026 Andy Altahawi &middot; Adamson Brothers Corp. &middot; All rights reserved.</span>
<span><a href="/gallery/">Gallery</a> &nbsp;&middot;&nbsp; <a href="/sitemap/">Sitemap</a> &nbsp;&middot;&nbsp; <a href="/record/">Regulatory History</a></span>
</div>
</div>
</footer>
<div class="float-actions">
<a class="float-btn float-email" href="mailto:info@directlylisted.com" aria-label="Email info@directlylisted.com" title="Email info@directlylisted.com">
<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="1.5"/><path d="M3 6.5l9 6.5 9-6.5"/></svg>
</a>
<a class="float-btn float-whatsapp" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp +1 949-529-2500" title="WhatsApp +1 949-529-2500">
<svg viewBox="0 0 32 32" width="26" height="26" fill="currentColor" aria-hidden="true"><path d="M16.004 3.2c-7.06 0-12.8 5.74-12.8 12.8 0 2.26.59 4.46 1.71 6.4L3.2 28.8l6.58-1.67a12.74 12.74 0 0 0 6.22 1.6h.01c7.06 0 12.79-5.74 12.79-12.8 0-3.42-1.33-6.63-3.75-9.05a12.72 12.72 0 0 0-9.05-3.68zm0 23.36h-.01a10.6 10.6 0 0 1-5.4-1.48l-.39-.23-4.02 1.02 1.07-3.92-.25-.4a10.55 10.55 0 0 1-1.63-5.65c0-5.86 4.77-10.63 10.64-10.63 2.84 0 5.51 1.11 7.52 3.12a10.57 10.57 0 0 1 3.11 7.52c0 5.87-4.77 10.65-10.64 10.65zm5.83-7.97c-.32-.16-1.89-.93-2.18-1.04-.29-.11-.5-.16-.72.16-.21.32-.82 1.04-1.01 1.25-.19.21-.37.24-.69.08-.32-.16-1.35-.5-2.57-1.59-.95-.85-1.59-1.9-1.78-2.22-.19-.32-.02-.49.14-.65.14-.14.32-.37.48-.56.16-.19.21-.32.32-.53.11-.21.05-.4-.03-.56-.08-.16-.72-1.73-.98-2.37-.26-.62-.52-.54-.72-.55l-.61-.01c-.21 0-.56.08-.85.4-.29.32-1.12 1.09-1.12 2.66 0 1.57 1.14 3.08 1.3 3.29.16.21 2.25 3.44 5.45 4.82.76.33 1.36.53 1.82.67.77.24 1.46.21 2.01.13.61-.09 1.89-.77 2.16-1.52.27-.75.27-1.38.19-1.52-.08-.13-.29-.21-.61-.37z"/></svg>
</a>
</div>
<script src="/js/main.js" defer></script>
</body>
</html>""".replace("{WA}", WA).replace("{BRAND}", brand("f"))


def json_ld(slug, path):
    portrait = BASE + "/img/gallery/andy-altahawi-boardroom-portrait.jpg"
    graph = [
        {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/",
         "name": SITE_NAME, "keywords": ", ".join(KEYWORDS)},
        {"@type": "Person", "@id": "https://andyaltahawi.com/#andy-altahawi",
         "name": "Andy Altahawi",
         "jobTitle": "International Attorney, Listing Advisor, Capital Markets Consultant",
         "worksFor": {"@type": "Organization", "name": "Adamson Brothers Corp.",
                      "address": {"@type": "PostalAddress", "streetAddress": "1621 Central Avenue",
                                  "addressLocality": "Cheyenne", "addressRegion": "WY",
                                  "postalCode": "82001", "addressCountry": "US"}},
         "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Cairo University Law School"},
                      {"@type": "CollegeOrUniversity", "name": "University of Szeged"}],
         "hasCredential": [{"@type": "EducationalOccupationalCredential",
                            "credentialCategory": "Ph.D. in Finance",
                            "recognizedBy": {"@type": "CollegeOrUniversity", "name": "University of Szeged"}}],
         "image": portrait,
         "knowsAbout": ["NASDAQ direct listing", "NYSE direct listing", "Direct exchange listing",
                        "Issuer-driven Regulation A+ offerings", "Mini-IPO", "Going public without an IPO",
                        "Regulation D", "Regulation S", "S-1 registration",
                        "cross-border corporate structuring", "international commercial arbitration"],
         "url": BASE + "/about/",
         "sameAs": ["https://www.linkedin.com/company/directly-listed"]},
        {"@type": "ProfessionalService", "@id": BASE + "/#service",
         "name": "Andy Altahawi — Los Angeles Capital Markets Advisory",
         "url": BASE + "/", "email": EMAIL, "telephone": "+1-949-529-2500",
         "image": portrait,
         "founder": {"@id": "https://andyaltahawi.com/#andy-altahawi"},
         "areaServed": [{"@type": "City", "name": "Los Angeles"},
                        {"@type": "State", "name": "California"}, "Worldwide"],
         "address": {"@type": "PostalAddress", "addressLocality": "Los Angeles",
                     "addressRegion": "CA", "addressCountry": "US"},
         "serviceType": ["Direct NASDAQ Listings", "Direct NYSE Listings", "Direct Exchange Listings",
                         "Issuer-Driven Regulation A+ Offerings", "Mini-IPO Advisory",
                         "S-1 Registration Support", "Cross-Border Structuring",
                         "Listing Readiness Assessment"]},
    ]
    if path:
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}]
        titles = {p: t for s, p, t, k in PAGES}
        acc = ""
        for i, part in enumerate(path.split("/")):
            acc = (acc + "/" + part) if acc else part
            crumbs.append({"@type": "ListItem", "position": i + 2,
                           "name": titles.get(acc, part.replace("-", " ").title()),
                           "item": BASE + "/" + acc + "/"})
        graph.append({"@type": "BreadcrumbList", "itemListElement": crumbs})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def head(title, slug, path):
    desc = DESCRIPTIONS.get(slug if slug else "", DESCRIPTIONS[""])
    url = BASE + "/" + (path + "/" if path else "")
    canonical = url
    if slug == "record":
        canonical = "https://andyaltahawi.com/record/"
    elif slug == "longfin-statement":
        canonical = "https://andyaltahawi.com/record/longfin-statement/"
    full_title = title if not path else "%s | Andy Altahawi — Los Angeles" % title
    e = lambda s: html.escape(s, quote=True)
    return """<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="keywords" content="%s">
<link rel="canonical" href="%s">
<meta name="theme-color" content="#1C1917">
<meta name="geo.region" content="US-CA">
<meta name="geo.placename" content="Los Angeles">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%s/img/og-card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%s">
<meta name="twitter:description" content="%s">
<meta name="twitter:image" content="%s/img/og-card.png">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/img/favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/img/favicon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Figtree:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css">
<script type="application/ld+json">%s</script>
</head>
<body>
""" % (e(full_title), e(desc), e(", ".join(KEYWORDS)), e(canonical), e(SITE_NAME), e(full_title),
       e(desc), e(url), BASE, e(full_title), e(desc), BASE, json_ld(slug, path))


def inner_page(slug, path, title, kicker):
    content = load_content(slug)
    entry_class = "entry entry-wide" if slug in WIDE else "entry"
    if slug == "contact":
        body = contact_body(content, title, kicker)
    else:
        body = """%s
<section class="page-hero">
<div class="hero-glow hero-glow-a" aria-hidden="true"></div>
<div class="hero-glow hero-glow-b" aria-hidden="true"></div>
<div class="wrap">
<span class="kicker kicker-light">%s</span>
<h1>%s</h1>
</div>
</section>
<section class="page-body">
<div class="wrap">
<div class="%s">
%s
</div>
</div>
</section>
""" % (HEADER, html.escape(kicker), html.escape(title), entry_class, content)
    return head(title, slug, path) + body + FOOTER


def contact_body(content, title, kicker):
    tpl = """%s
<section class="page-hero">
<div class="hero-glow hero-glow-a" aria-hidden="true"></div>
<div class="hero-glow hero-glow-b" aria-hidden="true"></div>
<div class="wrap">
<span class="kicker kicker-light">%s</span>
<h1>%s</h1>
</div>
</section>
<section class="page-body">
<div class="wrap">
<div class="contact-grid">
<div class="contact-form">
<div class="form-sent" id="form-note" style="display:none;">Your email draft has been opened in your mail app — press send there, and the practice will respond promptly. You can also write directly to info@directlylisted.com.</div>
<div class="entry" style="margin-bottom:6px;">%s</div>
<form id="contact-form" method="post" action="#">
<p class="hp-field" aria-hidden="true"><label>Website<input type="text" name="aa_website" tabindex="-1" autocomplete="off"></label></p>
<div class="row">
<div><label for="aa-first">First name *</label><input id="aa-first" type="text" name="aa_first" required></div>
<div><label for="aa-last">Last name</label><input id="aa-last" type="text" name="aa_last"></div>
</div>
<div class="row">
<div><label for="aa-email">Email *</label><input id="aa-email" type="email" name="aa_email" required></div>
<div><label for="aa-phone">Phone / WhatsApp</label><input id="aa-phone" type="tel" name="aa_phone"></div>
</div>
<label for="aa-company">Company</label><input id="aa-company" type="text" name="aa_company">
<label for="aa-message">How can we help? *</label><textarea id="aa-message" name="aa_message" rows="6" required></textarea>
<button type="submit" class="btn btn-gold">Send Message</button>
</form>
</div>
<aside class="contact-aside">
<div class="card"><h3>Direct lines</h3><p><strong>Email:</strong> <a href="mailto:info@directlylisted.com">info@directlylisted.com</a><br><strong>WhatsApp:</strong> <a href="{WA}" target="_blank" rel="noopener">+1 949-529-2500</a></p></div>
<div class="card"><h3>For issuers</h3><p>A sentence or two about your company, its sector, whether financials are audited, and the objective — a NASDAQ or NYSE direct listing, an issuer-driven Regulation A+ raise, or an uplisting. That is enough for a first conversation.</p></div>
<div class="card"><h3>Southern California</h3><p>The practice serves greater Los Angeles — from Silicon Beach to the aerospace corridor — and cross-border issuers entering the U.S. markets from anywhere in the world.</p></div>
</aside>
</div>
</div>
</section>
""" % (HEADER, html.escape(kicker), html.escape(title), content)
    return tpl.replace("{WA}", WA)


def home_page():
    body = HEADER + load_content("home")
    return head(SITE_NAME + " | NASDAQ & NYSE Direct Listings", "", "") + body + FOOTER


def write(rel, text):
    dest = os.path.join(SITE, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", rel)


def main():
    write("index.html", home_page())
    for slug, path, title, kicker in PAGES:
        write(path + "/index.html", inner_page(slug, path, title, kicker))

    body = """%s
<section class="page-hero">
<div class="hero-glow hero-glow-a" aria-hidden="true"></div>
<div class="wrap"><span class="kicker kicker-light">404</span><h1>Page not found</h1></div>
</section>
<section class="page-body"><div class="wrap"><div class="entry">
<p>The page you are looking for does not exist or has moved. Start again from the <a href="/">home page</a>, browse the <a href="/sitemap/">sitemap</a>, or <a href="/contact/">contact the practice</a>.</p>
</div></div></section>
""" % HEADER
    write("404.html", head("Page Not Found", "", "404") + body + FOOTER)

    # sitemap.xml + wp-sitemap.xml alias (old WordPress submissions in GSC)
    urls = [BASE + "/"] + [BASE + "/" + p + "/" for _, p, _, _ in PAGES]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append("<url><loc>%s</loc></url>" % u)
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("wp-sitemap.xml", "\n".join(sm) + "\n")

    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)
    print("done:", 1 + len(PAGES) + 4, "files")


if __name__ == "__main__":
    main()
