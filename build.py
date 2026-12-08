#!/usr/bin/env python3
"""MINGTAI — U.S. trade / B2B outdoor lighting site generator."""
import json
import os
from html import escape
from catalog_data import CATALOG

BASE = "https://leijiyong520-hue.github.io/mingtai-trade/"
OUT = os.path.dirname(os.path.abspath(__file__))
EMAIL = "trade@mingtai-lighting.com"

NAV = [
    ("products.html", "Products"),
    ("capabilities.html", "Capabilities"),
    ("trade.html", "Trade Program"),
    ("applications.html", "Applications"),
    ("resources.html", "Resources"),
    ("company.html", "Company"),
]

ORG = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "@id": BASE + "#organization",
    "name": "Yuyao Mingtai Tools Co., Ltd",
    "alternateName": "MINGTAI Outdoor Lighting",
    "url": BASE,
    "logo": {"@type": "ImageObject", "url": BASE + "assets/img/mt-logo.png", "width": 552, "height": 376},
    "description": "Factory-direct manufacturer of solid brass landscape lighting for distributors, landscape contractors and specifiers in the United States.",
    "address": {"@type": "PostalAddress", "addressLocality": "Yuyao", "addressRegion": "Ningbo, Zhejiang", "addressCountry": "CN"},
    "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": EMAIL, "availableLanguage": ["English", "Chinese"]},
    "knowsAbout": ["solid brass landscape lighting", "OEM landscape lighting", "low voltage path lights", "underwater lights", "solar landscape lighting"],
}


def head(title, desc, slug, schema=None, og_type="website", og_image="lifestyle-path-01.jpg"):
    canonical = BASE if slug == "index.html" else BASE + slug
    scripts = "\n".join('<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False) + "</script>" for s in (schema or []))
    return f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}" />
<link rel="canonical" href="{canonical}" />
<meta name="robots" content="index, follow, max-image-preview:large" />
<meta name="theme-color" content="#152535" />
<meta property="og:type" content="{og_type}" />
<meta property="og:site_name" content="MINGTAI Outdoor Lighting" />
<meta property="og:title" content="{escape(title)}" />
<meta property="og:description" content="{escape(desc)}" />
<meta property="og:url" content="{canonical}" />
<meta property="og:image" content="{BASE}assets/img/{og_image}" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="preload" href="assets/fonts/cormorant.woff2" as="font" type="font/woff2" crossorigin />
<link rel="preload" href="assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin />
<link rel="stylesheet" href="assets/style.css?v=5" />
<script src="assets/app.js?v=2" defer></script>
{scripts}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(active=""):
    cur = ' aria-current="page"'
    links = "\n".join(f'      <a href="{h}"{cur if h == active else ""}>{n}</a>' for h, n in NAV)
    return f"""
<div class="utility">
  <div class="container utility-inner">
    <div class="utility-left">
      <span><i></i>Yuyao Mingtai Tools Co., Ltd</span>
      <span>ISO 9001:2015</span>
      <span>Factory direct · Ningbo &amp; Shanghai</span>
    </div>
    <div class="utility-right">
      <span>U.S. trade desk · Spokane, WA</span>
    </div>
  </div>
</div>

<header class="header">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="MINGTAI Outdoor Lighting home">
      <img src="assets/img/mt-logo.png" alt="" />
      <span class="brand-text"><b>MINGTAI</b><span>OUTDOOR LIGHTING</span></span>
    </a>
    <nav class="nav" aria-label="Main">
{links}
    </nav>
    <div class="header-cta">
      <a class="btn btn--red btn--sm" href="contact.html">Request a quote <span aria-hidden="true">→</span></a>
    </div>
    <button class="menu-btn" type="button" data-menu-open aria-label="Open menu" aria-expanded="false">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
  </div>
</header>
"""


def footer():
    return f"""
<footer class="footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-brand">
        <img src="assets/img/mt-logo-light.png" alt="MINGTAI" />
        <p>Factory-direct solid brass outdoor lighting. Cast, machined, finished and tested in Yuyao, China. Trade only.</p>
      </div>
      <div class="footer-col">
        <h4>Products</h4>
        <ul>
          <li><a href="products.html">Full catalog</a></li>
          <li><a href="products.html#spot">Spotlights</a></li>
          <li><a href="products.html#path">Path lights</a></li>
          <li><a href="products.html#water">Underwater</a></li>
          <li><a href="products.html#solar">Solar</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Trade</h4>
        <ul>
          <li><a href="trade.html">Trade program</a></li>
          <li><a href="trade.html#oem">OEM &amp; private label</a></li>
          <li><a href="resources.html">Catalog &amp; specs</a></li>
          <li><a href="resources.html#compliance">Compliance</a></li>
          <li><a href="contact.html">Request a quote</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Company</h4>
        <ul>
          <li><a href="company.html">About Mingtai</a></li>
          <li><a href="capabilities.html">Capabilities</a></li>
          <li><a href="applications.html">Applications</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div class="footer-col footer-contact">
        <h4>Contact</h4>
        <p><b>Factory</b><br />Yuyao, Ningbo, Zhejiang, China</p>
        <p style="margin-top:8px;"><b>Ports</b><br />Ningbo / Shanghai</p>
        <p style="margin-top:8px;"><b>U.S. trade desk</b><br />BOOMMAI USA INC<br />100 N Howard St STE R<br />Spokane, WA 99201</p>
        <p style="margin-top:8px;"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© 2026 Yuyao Mingtai Tools Co., Ltd · All rights reserved</span>
      <span>ISO 9001:2015 · Trade only · FOB Ningbo / Shanghai</span>
    </div>
  </div>
</footer>
"""


def page(title, desc, slug, body, active="", schema=None, og_type="website", og_image="lifestyle-path-01.jpg"):
    html = head(title, desc, slug, schema, og_type, og_image)
    html += header(active)
    html += body
    html += footer()
    html += "\n</body>\n</html>\n"
    with open(os.path.join(OUT, slug), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", slug)


def breadcrumbs(name, slug):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": name, "item": BASE + slug},
        ],
    }


def faqs_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def table(headers, rows):
    th = "".join(f"<th>{h}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="table-wrap"><table class="table"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def faq_list(faqs):
    return "".join(f'<details class="faq-item"><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q, a in faqs)


def rfq_form(slug="quote", light=False):
    extra = " form-light" if light else ""
    return f"""
      <form class="form{extra}" data-rfq novalidate>
        <div class="form-row">
          <div class="field"><label for="{slug}-company">Company</label><input id="{slug}-company" name="company" type="text" placeholder="Company name" required /></div>
          <div class="field"><label for="{slug}-name">Name</label><input id="{slug}-name" name="name" type="text" placeholder="Your name" required /></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="{slug}-email">Work email</label><input id="{slug}-email" name="email" type="email" placeholder="you@company.com" required /></div>
          <div class="field"><label for="{slug}-country">Country</label><input id="{slug}-country" name="country" type="text" placeholder="United States" required /></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="{slug}-type">Buyer type</label>
            <select id="{slug}-type" name="type">
              <option>Distributor / dealer</option>
              <option>Landscape contractor</option>
              <option>Lighting designer / specifier</option>
              <option>Hospitality / commercial</option>
              <option>Other</option>
            </select>
          </div>
          <div class="field"><label for="{slug}-qty">Estimated quantity</label>
            <select id="{slug}-qty" name="qty">
              <option>Sample order</option>
              <option>Under 100 fixtures</option>
              <option>100–500 fixtures</option>
              <option>500–2,000 fixtures</option>
              <option>2,000+ / container</option>
            </select>
          </div>
        </div>
        <div class="field"><label for="{slug}-msg">Project or requirement</label><textarea id="{slug}-msg" name="message" placeholder="Fixture families, finishes, certification, destination port, timeline…"></textarea></div>
        <button class="btn btn--red" type="submit">Send request <span aria-hidden="true">→</span></button>
        <p class="form-note">We reply within one business day. Your details are used only to respond to this request.</p>
      </form>
      <div class="form-success{extra}" aria-live="polite">
        <h3>Request received.</h3>
        <p>Thank you. Our trade desk will reply within one business day with next steps, spec sheets and a quote.</p>
        <a class="btn btn--outline-light btn--sm" href="products.html" style="margin-top:18px;">Browse the catalog</a>
      </div>
"""


# --------------------------------------------------------------------------
# Home
# --------------------------------------------------------------------------
def build_home():
    cats = [
        ("spot", "Spotlights", "4 families", "mr16-spotlight.jpg", "MR16 / MR11 / cardan"),
        ("path", "Path lights", "4 families", "pagoda-path.jpg", "Pagoda / egg / modern"),
        ("wall", "Wall &amp; step", "2 families", "shell-wall.jpg", "Shell wall / step"),
        ("water", "Underwater", "1 family", "underwater.jpg", "Fountains / ponds"),
        ("solar", "Solar", "2 families", "solar-path.jpg", "No wiring"),
        ("accessory", "Accessories", "1 family", "surface-mount.jpg", "Mounts / stakes"),
    ]
    cat_cards = "".join(f"""
        <a class="cat-card reveal" href="products.html#{'wall' if c[0]=='wall' else 'water' if c[0]=='water' else c[0]}">
          <img src="assets/img/catalog/{c[3]}" alt="{c[1]} — Mingtai outdoor lighting" loading="lazy" />
          <div class="cat-body"><div><h3>{c[1]}</h3><p>{c[2]} · {c[4]}</p></div>
          <span class="cat-arrow"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></div>
        </a>""" for c in cats)

    programs = [
        ("01", "Distributors &amp; dealers", "Stock a brass program without stocking the factory.", ["Factory-direct pricing on 14 families", "Mixed containers and reorder support", "Finish and packaging options", "U.S. trade desk for quotes and follow-up"], "trade.html"),
        ("02", "Landscape contractors", "Specify factory-direct fixtures for residential projects.", ["Project quantities and phased deliveries", "Spec sheets and install guidance", "Sample orders before the first install", "One contact from quote to shipment"], "trade.html"),
        ("03", "Specifiers &amp; OEM", "Private label and custom finish programs for designers.", ["OEM bodies, finishes and packaging", "Compliance documentation support", "Photometric and drawing files", "Production samples for approval"], "trade.html"),
    ]
    program_cards = "".join(f"""
        <article class="program reveal" style="--d:{i*70}ms">
          <span class="num">{n}</span>
          <h3>{t}</h3>
          <p>{d}</p>
          <ul>{''.join(f'<li>{x}</li>' for x in items)}</ul>
          <a class="link-arrow" href="{link}">See the program <span>→</span></a>
        </article>""" for i, (n, t, d, items, link) in enumerate(programs))

    apps = [
        ("Residential", "lifestyle-path-01.jpg", "Estates, front walks and courtyards"),
        ("Hospitality", "lifestyle-pool-01.jpg", "Hotels, resorts and restaurants"),
        ("Commercial", "herit-1.jpg", "Offices, retail and mixed-use"),
        ("Public", "detail-01.webp", "Parks, campuses and trails"),
    ]
    app_cards = "".join(f"""
        <a class="app-card reveal" href="applications.html" style="--d:{i*60}ms">
          <img src="assets/img/{a[1]}" alt="{a[0]} landscape lighting" loading="lazy" />
          <div class="app-body"><span>{a[0]}</span><h3>{a[2]}</h3></div>
        </a>""" for i, a in enumerate(apps))

    body = f"""
<main id="main">
  <section class="hero">
    <div class="container hero-grid">
      <div>
        <span class="eyebrow">Factory direct · Trade only · U.S. trade desk</span>
        <h1>Built in brass.<br />Priced for the<br /><em>American trade.</em></h1>
        <p class="hero-sub">We manufacture solid brass spotlights, path lights, wall, step, underwater and solar fixtures for U.S. distributors, landscape contractors and specifiers. OEM and private label from our Yuyao factory.</p>
        <div class="hero-actions">
          <a class="btn btn--red" href="contact.html">Request wholesale pricing <span aria-hidden="true">→</span></a>
          <a class="btn btn--outline-light" href="assets/MT-catalog.pdf" download>Download 2026 catalog</a>
        </div>
        <div class="hero-stats">
          <div class="hero-stat"><b>14</b><span>Fixture families</span></div>
          <div class="hero-stat"><b>38</b><span>Page catalog</span></div>
          <div class="hero-stat"><b>ISO</b><span>9001:2015</span></div>
        </div>
      </div>
      <div class="hero-visual hero-corners reveal">
        <div class="hero-media">
          <img src="assets/img/lifestyle-path-01.jpg" alt="Brass path lights along a stone walkway at dusk" fetchpriority="high" />
          <span class="hero-tag">Factory direct</span>
          <div class="hero-card">
            <div><span class="micro">Spec / solid brass</span><b>MSL-1007-BBZ</b></div>
            <div class="price">MR16 · 12V<br />Trade pricing</div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <div class="trust">
    <div class="container trust-row">
      <div class="trust-item"><b>ISO 9001:2015</b> quality system</div>
      <div class="trust-item"><b>OEM</b> &amp; private label</div>
      <div class="trust-item"><b>14</b> fixture families</div>
      <div class="trust-item"><b>Ningbo</b> / Shanghai</div>
      <div class="trust-item"><b>Spec sheets</b> &amp; compliance</div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <div><span class="eyebrow reveal">What we make</span><h2 class="h2 reveal" style="--d:70ms">One material.<br />Six categories.</h2></div>
        <p class="section-head-side reveal" style="--d:120ms">Solid brass, copper and stainless steel fixtures for the residential and commercial landscape. Core brass families are cast, machined and finished in-house; every shipment is inspected in Yuyao.</p>
      </div>
      <div class="cat-grid">{cat_cards}</div>
    </div>
  </section>

  <section class="section section--navy">
    <div class="container split split--media-left">
      <div class="split-media reveal"><img src="assets/img/detail-01.webp" alt="Brass path lights lighting a garden path at night" loading="lazy" /><span class="caption">MPL / solid brass path</span></div>
      <div>
        <span class="eyebrow reveal">The factory</span>
        <h2 class="h2 reveal" style="--d:70ms">A factory,<br />not a middleman.</h2>
        <p class="lead reveal" style="--d:120ms">Yuyao Mingtai Tools is an industry and trade integration company: we develop, cast, machine, finish, assemble and test our brass lighting in-house. That is why we can hold a finish standard across a container — and why your reorder looks like the first order.</p>
        <div class="stat-row reveal" style="--d:160ms">
          <div class="stat-cell"><b>4</b><span>In-house processes</span></div>
          <div class="stat-cell"><b>14</b><span>Fixture families</span></div>
          <div class="stat-cell"><b>38</b><span>Catalog pages</span></div>
          <div class="stat-cell"><b>2</b><span>Loading ports</span></div>
        </div>
        <a class="link-arrow reveal" href="capabilities.html" style="--d:200ms;margin-top:26px;display:inline-flex;">Inside the factory <span>→</span></a>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <div><span class="eyebrow reveal">Trade programs</span><h2 class="h2 reveal" style="--d:70ms">Three ways<br />to buy.</h2></div>
        <p class="section-head-side reveal" style="--d:120ms">We do not sell retail. Every order is quoted for the trade — distributor, contractor or specifier — with the documentation your project needs.</p>
      </div>
      <div class="program-grid">{program_cards}</div>
    </div>
  </section>

  <section class="section section--paper-2">
    <div class="container">
      <div class="section-head">
        <div><span class="eyebrow reveal">Applications</span><h2 class="h2 reveal" style="--d:70ms">Specified for<br />American sites.</h2></div>
        <p class="section-head-side reveal" style="--d:120ms">Residential estates, hospitality, commercial campuses and public landscapes. Same fixtures, different schedules.</p>
      </div>
      <div class="app-grid">{app_cards}</div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <div><span class="eyebrow reveal">How it works</span><h2 class="h2 reveal" style="--d:70ms">Brief to<br />bill of lading.</h2></div>
      </div>
      <div class="process">
        <div class="process-step reveal"><span class="num">01</span><h3>Brief</h3><p>Send the fixture family, quantity, finish, certification and destination port. We quote within one business day.</p></div>
        <div class="process-step reveal" style="--d:60ms"><span class="num">02</span><h3>Sample</h3><p>Approve the body, finish and lamp on a production sample before the order is released.</p></div>
        <div class="process-step reveal" style="--d:120ms"><span class="num">03</span><h3>Spec</h3><p>We issue drawings, photometrics and compliance documents for your submittal.</p></div>
        <div class="process-step reveal" style="--d:180ms"><span class="num">04</span><h3>Ship</h3><p>Production, QC and loading at Ningbo or Shanghai. Your forwarder or ours.</p></div>
      </div>
    </div>
  </section>

  <section class="section section--paper-2">
    <div class="container">
      <div class="section-head">
        <div><span class="eyebrow reveal">Resources</span><h2 class="h2 reveal" style="--d:70ms">Everything<br />the buyer needs.</h2></div>
        <a class="link-arrow reveal" href="resources.html" style="--d:120ms">All resources <span>→</span></a>
      </div>
      <div class="res-grid">
        <a class="res-card reveal" href="assets/MT-catalog.pdf" download><span class="micro">PDF · 2.4 MB</span><h3>2026 catalog</h3><p>14 families, codes, dimensions and finish options in one 38-page PDF.</p><span class="link-arrow">Download <span>→</span></span></a>
        <a class="res-card reveal" href="resources.html#specs" style="--d:70ms"><span class="micro">On request</span><h3>Spec sheets</h3><p>Drawings, photometrics, IP ratings and material certificates for submittals.</p><span class="link-arrow">Request <span>→</span></span></a>
        <a class="res-card reveal" href="resources.html#compliance" style="--d:140ms"><span class="micro">Compliance</span><h3>Certification support</h3><p>Tell us the ETL, UL or IP requirement and we quote to it with the right documentation.</p><span class="link-arrow">Learn more <span>→</span></span></a>
      </div>
    </div>
  </section>

  <section class="section rfq-band" id="quote">
    <div class="container rfq-grid">
      <div class="rfq-copy">
        <span class="eyebrow reveal">Request a quote</span>
        <h2 class="h2 reveal" style="--d:70ms">Tell us what<br />the project needs.</h2>
        <p class="lead reveal" style="--d:120ms">Fixture family, quantity, finish, certification and destination port. We reply within one business day with pricing and next steps.</p>
        <ul>
          <li>No retail pricing — trade quotes only</li>
          <li>Sample orders before production</li>
          <li>FOB Ningbo or Shanghai</li>
          <li>U.S. trade desk in Spokane, WA</li>
        </ul>
      </div>
      <div class="reveal" style="--d:140ms">{rfq_form("home")}</div>
    </div>
  </section>
</main>
"""
    page(
        "Brass Landscape Lighting Manufacturer | MINGTAI",
        "Factory-direct solid brass landscape lighting for U.S. distributors, contractors and specifiers. 14 families, OEM, ISO 9001:2015. Request trade pricing.",
        "index.html", body, active="",
        schema=[ORG, {"@context": "https://schema.org", "@type": "WebSite", "name": "MINGTAI Outdoor Lighting", "url": BASE, "publisher": {"@id": BASE + "#organization"}}],
        og_image="lifestyle-path-01.jpg",
    )


# --------------------------------------------------------------------------
# Products
# --------------------------------------------------------------------------
def build_products():
    cards = ""
    for item in CATALOG:
        specs = [("Material", item["material"]), ("Lamp", item["lamp"]), ("Voltage", item["voltage"]), ("Rating", item["rating"])]
        spec_html = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in specs)
        rows = "".join(f'<div class="spec-row"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in item["rows"])
        mail = f"mailto:{EMAIL}?subject=" + item["code"].replace(" ", "%20").replace("/", "%2F") + "%20spec%20sheet"
        cards += f"""
        <article class="catalog-card reveal" data-cat="{item['cat']}">
          <div class="catalog-media">
            <img src="assets/img/catalog/{item['img']}" alt="{escape(item['name'])} — {escape(item['material'])}" loading="lazy" />
            <span class="catalog-code">{item['code'].split(' / ')[0]}</span>
          </div>
          <div class="catalog-info">
            <span class="micro">{item['label']} · Trade catalog</span>
            <h3>{item['name']}</h3>
            <p class="catalog-desc">{item['desc']}</p>
            <dl class="catalog-specs">{spec_html}</dl>
            <details class="catalog-more"><summary>Full specification</summary><div class="spec-list">{rows}</div></details>
            <div class="catalog-actions">
              <a class="link-arrow" href="{mail}">Request spec sheet <span>→</span></a>
              <span class="price-note">Trade pricing</span>
            </div>
          </div>
        </article>"""

    schema = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "MINGTAI landscape lighting catalog",
        "url": BASE + "products.html",
        "description": "14 outdoor lighting families manufactured by Yuyao Mingtai Tools: brass spotlights, path lights, wall and step lights, underwater, solar and accessories.",
        "isPartOf": {"@id": BASE + "#organization"},
        "mainEntity": {"@type": "ItemList", "numberOfItems": len(CATALOG), "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": c["name"]} for i, c in enumerate(CATALOG)
        ]},
    }

    body = f"""
<main id="main">
  <section class="page-hero">
    <div class="container">
      <nav class="breadcrumb micro" aria-label="Breadcrumb"><a href="index.html">Home</a> / Products</nav>
      <span class="eyebrow">Trade catalog · 2026</span>
      <h1>14 families. One factory.</h1>
      <p class="lead">Solid brass, copper and stainless steel fixtures for landscape professionals. Every shipment is inspected in Yuyao and quoted for the trade — no retail prices, no public price list.</p>
    </div>
  </section>

  <div class="filter-bar">
    <div class="container filter-inner">
      <div class="filters" role="group" aria-label="Filter catalog">
        <button class="filter" type="button" data-cat-filter="all" aria-pressed="true">All</button>
        <button class="filter" id="spot" type="button" data-cat-filter="spot" aria-pressed="false">Spotlights</button>
        <button class="filter" id="path" type="button" data-cat-filter="path" aria-pressed="false">Path</button>
        <button class="filter" id="wall" type="button" data-cat-filter="wall" aria-pressed="false">Wall &amp; step</button>
        <button class="filter" id="water" type="button" data-cat-filter="water" aria-pressed="false">Underwater</button>
        <button class="filter" id="solar" type="button" data-cat-filter="solar" aria-pressed="false">Solar</button>
        <button class="filter" id="accessory" type="button" data-cat-filter="accessory" aria-pressed="false">Accessories</button>
      </div>
      <span class="result-count" id="catCount">{len(CATALOG)} families</span>
    </div>
  </div>

  <div class="container">
    <div class="catalog-grid" id="catalogGrid">{cards}</div>
  </div>

  <section class="section section--paper-2">
    <div class="container">
      <div class="section-head"><div><span class="eyebrow">How to specify</span><h2 class="h2">Family to fixture.</h2></div><p class="section-head-side">Finish, lamp, lead length and mounting are confirmed per project. The catalog is the starting point; the spec sheet is the commitment.</p></div>
      <div class="process">
        <div class="process-step"><span class="num">01</span><h3>Pick the family</h3><p>Filter by application. Each card lists the body material, lamp type and rating.</p></div>
        <div class="process-step"><span class="num">02</span><h3>Request the sheet</h3><p>We send the current drawing, dimensions, photometrics and finish options for the exact code.</p></div>
        <div class="process-step"><span class="num">03</span><h3>Approve a sample</h3><p>Production sample for finish and lamp approval before the order is released.</p></div>
        <div class="process-step"><span class="num">04</span><h3>Confirm the order</h3><p>Packaging, quantity and Incoterms confirmed. Trade pricing on request.</p></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container" style="display:flex;align-items:center;justify-content:space-between;gap:26px;flex-wrap:wrap;">
      <div><span class="eyebrow">Download</span><h2 class="h2" style="margin-top:12px;">The 38-page catalog.</h2></div>
      <div style="display:flex;gap:10px;flex-wrap:wrap;"><a class="btn btn--red" href="assets/MT-catalog.pdf" download>Download PDF <span aria-hidden="true">↓</span></a><a class="btn btn--ghost" href="contact.html">Request a quote</a></div>
    </div>
  </section>
</main>
"""
    page(
        "Brass Outdoor Lighting Catalog | 14 Families | MINGTAI",
        "14 factory-direct outdoor lighting families: brass spotlights, path, wall, step, underwater, solar and accessories. Request spec sheets and trade pricing.",
        "products.html", body, active="products.html",
        schema=[ORG, schema, breadcrumbs("Products", "products.html")], og_image="catalog/mr16-spotlight.jpg",
    )


# --------------------------------------------------------------------------
# Capabilities
# --------------------------------------------------------------------------
def build_capabilities():
    body = f"""
<main id="main">
  <section class="page-hero">
    <div class="container">
      <nav class="breadcrumb micro" aria-label="Breadcrumb"><a href="index.html">Home</a> / Capabilities</nav>
      <span class="eyebrow">Factory capabilities</span>
      <h1>From casting<br />to final test.</h1>
      <p class="lead">Four processes under one roof in Yuyao: casting, machining, finishing and assembly — with inspection at every stage and a documented ISO 9001:2015 quality system.</p>
    </div>
  </section>

  <section class="section">
    <div class="container split">
      <div class="split-media reveal"><img src="assets/img/catalog/cardan-spotlight.jpg" alt="Solid brass cardan spotlight body" loading="lazy" /><span class="caption">Brass body / before finish</span></div>
      <div>
        <span class="eyebrow reveal">Process</span>
        <h2 class="h2 reveal" style="--d:60ms">Four processes.<br />One standard.</h2>
        <p class="lead reveal" style="--d:100ms">Most suppliers assemble from bought-in parts. We control the body, the finish and the final test — which is how a finish standard survives a reorder two years later.</p>
        <div class="stat-row reveal" style="--d:140ms">
          <div class="stat-cell"><b>01</b><span>Cast</span></div>
          <div class="stat-cell"><b>02</b><span>Machine</span></div>
          <div class="stat-cell"><b>03</b><span>Finish</span></div>
          <div class="stat-cell"><b>04</b><span>Assemble &amp; test</span></div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--navy">
    <div class="container">
      <div class="section-head"><div><span class="eyebrow">The line</span><h2 class="h2">What happens<br />inside the factory.</h2></div><p class="section-head-side">A fixture is a stack of small decisions. These are the ones we keep in-house.</p></div>
      <div class="process">
        <div class="process-step"><span class="num">01</span><h3>Cast</h3><p>Brass, copper and stainless bodies are cast to shape. Material grade is recorded per batch.</p></div>
        <div class="process-step"><span class="num">02</span><h3>Machine</h3><p>Threads, sockets, stake collars and lens seats are machined to drawings so parts stay interchangeable.</p></div>
        <div class="process-step"><span class="num">03</span><h3>Finish</h3><p>Polish, plate, brush and coat. Finish samples are approved before production and retained for reorders.</p></div>
        <div class="process-step"><span class="num">04</span><h3>Assemble &amp; test</h3><p>Wiring, gaskets, lens and socket assembly. Electrical and IP checks per the agreed protocol.</p></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head"><div><span class="eyebrow">Materials &amp; finishes</span><h2 class="h2">The metal<br />is the warranty.</h2></div><p class="section-head-side">We quote the material you specify. Substitutions are never silent.</p></div>
      {table(["Material", "Typical use", "Finish options"], [
        ["Solid brass", "Path, spotlight, wall, step", "Bronze, copper, black, brushed, polished"],
        ["Copper", "Path and area, patina programs", "Natural, aged, bronze"],
        ["Stainless steel", "Underwater, coastal, modern bodies", "Brushed, black, custom"],
      ])}
      <div class="prose" style="max-width:820px;margin-top:26px;">
        <h2>OEM &amp; private label</h2>
        <p>Bring a drawing, a sample or a competitor fixture. We quote the body, finish, lamp, lead length and packaging under your brand. Tooling and MOQ are confirmed per program — we do not publish a single MOQ because the right answer depends on the part.</p>
        <ul>
          <li>Custom body and bracket modifications</li>
          <li>Finish matching to a submitted sample</li>
          <li>Private-label packaging and inserts</li>
          <li>Lamp, socket and lead-length options</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section section--paper-2">
    <div class="container">
      <div class="section-head"><div><span class="eyebrow">Quality</span><h2 class="h2">Checked,<br />not assumed.</h2></div></div>
      <div class="rfq-grid">
        <div class="prose">
          <p><strong>ISO 9001:2015</b> — documented quality management across incoming material, in-process inspection and final test.</p>
          <p><strong>Incoming material</strong> — alloy and finish inputs checked against the approved sample and batch record.</p>
          <p><strong>In-process</strong> — first-article approval, thread and fit checks, gasket and lens inspection.</p>
          <p><strong>Final</strong> — electrical function, IP protocol, finish appearance and packaging check before loading.</p>
        </div>
        <div class="prose">
          <p><strong>Compliance support</strong> — tell us the requirement and we quote to it: ETL or UL listing for qualified programs, IP ratings, material certificates and test reports. We do not claim a listing we do not hold for the exact configuration.</p>
          <p><strong>Documentation</strong> — drawings, photometric files, finish samples and packing lists for your submittal.</p>
          <a class="btn btn--ghost" href="resources.html#compliance" style="margin-top:16px;">Compliance resources <span aria-hidden="true">→</span></a>
        </div>
      </div>
    </div>
  </section>

  <section class="section rfq-band">
    <div class="container" style="display:flex;align-items:center;justify-content:space-between;gap:26px;flex-wrap:wrap;">
      <div><span class="eyebrow">Next step</span><h2 class="h2" style="margin-top:12px;">Send a drawing or a target fixture.</h2><p class="lead" style="margin-top:12px;">We will come back with a factory quote, a finish sample plan and a production timeline.</p></div>
      <a class="btn btn--red" href="contact.html">Talk to the factory <span aria-hidden="true">→</span></a>
    </div>
  </section>
</main>
"""
    page(
        "Landscape Lighting Factory Capabilities | MINGTAI",
        "Inside the Mingtai factory: brass casting, machining, finishing, assembly and testing in Yuyao. ISO 9001:2015 quality system, OEM and private label programs.",
        "capabilities.html", body, active="capabilities.html",
        schema=[ORG, breadcrumbs("Capabilities", "capabilities.html")], og_image="catalog/cardan-spotlight.jpg",
    )


# --------------------------------------------------------------------------
# Trade program
# --------------------------------------------------------------------------
def build_trade():
    faqs = [
        ("What is the minimum order quantity?", "MOQ is confirmed per family, finish and packaging. Sample orders are available before production, and mixed containers can combine several families."),
        ("What is the lead time?", "Lead time is confirmed after sample approval and depends on the finish, quantity and production slot. We give a dated schedule on the quotation, not a generic number."),
        ("Can you supply ETL or UL listed fixtures?", "Tell us the certification the project requires. We quote to the exact configuration and provide the documentation we hold for it. We do not claim a listing for a configuration that has not been tested."),
        ("Do you ship FOB or delivered?", "Standard terms are FOB Ningbo or Shanghai. We can work with your freight forwarder, or help coordinate door-to-door delivery through our U.S. trade desk."),
        ("Can you private-label the fixtures?", "Yes. Body modifications, finish matching, laser marking and private-label packaging are quoted per program."),
    ]
    body = f"""
<main id="main">
  <section class="page-hero">
    <div class="container">
      <nav class="breadcrumb micro" aria-label="Breadcrumb"><a href="index.html">Home</a> / Trade program</nav>
      <span class="eyebrow">Trade only</span>
      <h1>A trade program,<br />not a retail cart.</h1>
      <p class="lead">We quote the project, not the click. Distributors, landscape contractors and specifiers get factory pricing, samples, drawings and compliance support from one team.</p>
    </div>
  </section>

  <section class="section" id="oem">
    <div class="container">
      <div class="program-grid">
        <article class="program"><span class="num">01</span><h3>Distributors &amp; dealers</h3><p>Build a brass program without owning a factory.</p><ul><li>Factory-direct pricing</li><li>Mixed containers</li><li>Finish and packaging program</li><li>Reorder consistency</li></ul><a class="link-arrow" href="contact.html">Request terms <span>→</span></a></article>
        <article class="program"><span class="num">02</span><h3>Landscape contractors</h3><p>Fixtures for residential and light commercial projects.</p><ul><li>Project quantities</li><li>Phased deliveries</li><li>Sample before install</li><li>Spec sheets for clients</li></ul><a class="link-arrow" href="contact.html">Quote a project <span>→</span></a></article>
        <article class="program"><span class="num">03</span><h3>Specifiers &amp; OEM</h3><p>Private label and custom finish for design programs.</p><ul><li>OEM bodies and finishes</li><li>Compliance documentation</li><li>Photometric and drawing files</li><li>Production samples</li></ul><a class="link-arrow" href="contact.html">Start an OEM brief <span>→</span></a></article>
      </div>
    </div>
  </section>

  <section class="section section--navy">
    <div class="container">
      <div class="section-head"><div><span class="eyebrow">Commercial terms</span><h2 class="h2">What we confirm<br />before we quote.</h2></div><p class="section-head-side">No hidden assumptions. Every line below is agreed in writing on the quotation.</p></div>
      {table(["Item", "Standard"], [
        ["MOQ", "Confirmed per family, finish and packaging"],
        ["Lead time", "Dated schedule after sample approval"],
        ["Incoterms", "FOB Ningbo / Shanghai"],
        ["Samples", "Available before production"],
        ["Packaging", "Export carton or private label"],
        ["Compliance", "Quoted to ETL / UL / IP requirement"],
        ["Payment", "Confirmed on quotation"],
      ])}
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head"><div><span class="eyebrow">Process</span><h2 class="h2">Four steps<br />to a shipment.</h2></div></div>
      <div class="process">
        <div class="process-step"><span class="num">01</span><h3>Brief</h3><p>Family, quantity, finish, certification, destination port and target date.</p></div>
        <div class="process-step"><span class="num">02</span><h3>Quote</h3><p>Factory price, tooling (if any), sample plan and a dated production schedule.</p></div>
        <div class="process-step"><span class="num">03</span><h3>Approve</h3><p>Production sample, finish and packaging signed off before release.</p></div>
        <div class="process-step"><span class="num">04</span><h3>Ship</h3><p>QC, loading and documents at Ningbo or Shanghai.</p></div>
      </div>
    </div>
  </section>

  <section class="section section--paper-2">
    <div class="container" style="max-width:900px;">
      <span class="eyebrow">Trade FAQ</span>
      <h2 class="h2" style="margin-top:14px;margin-bottom:24px;">The questions buyers ask first.</h2>
      <div class="faq-list">{faq_list(faqs)}</div>
    </div>
  </section>

  <section class="section rfq-band" id="quote">
    <div class="container rfq-grid">
      <div class="rfq-copy"><span class="eyebrow">Start a trade account</span><h2 class="h2" style="margin-top:14px;">Tell us what<br />you need to hit.</h2><p class="lead" style="margin-top:16px;">Price target, quantity, finish, certification and port. We reply with a factory quote and the next step.</p><ul><li>U.S. trade desk in Spokane, WA</li><li>Reply within one business day</li><li>FOB Ningbo / Shanghai</li></ul></div>
      <div>{rfq_form("trade")}</div>
    </div>
  </section>
</main>
"""
    page(
        "Wholesale Landscape Lighting Program | MINGTAI",
        "Trade-only landscape lighting program for U.S. distributors, contractors and specifiers. Factory pricing, samples, OEM and FOB Ningbo/Shanghai.",
        "trade.html", body, active="trade.html",
        schema=[ORG, breadcrumbs("Trade Program", "trade.html"), faqs_schema(faqs)], og_image="catalog/mr16-spotlight.jpg",
    )


# --------------------------------------------------------------------------
# Applications
# --------------------------------------------------------------------------
def build_applications():
    rows = [
        ("Residential", "lifestyle-path-01.jpg", "Estates, front walks, courtyards", "The residential job is a sequence: path first, then facade, then trees. We supply the path and accent families in the same brass and the same finish so the project reads as one installation, not three purchases.", "MPL path · MSL spotlight · MDL wall"),
        ("Hospitality", "lifestyle-pool-01.jpg", "Hotels, resorts, restaurants", "Pool decks and terraces need fixtures that survive water, chlorine and constant cleaning. Underwater and step families are built in brass or stainless with IP68 options.", "MUL underwater · MHS step · MPL path"),
        ("Commercial", "herit-1.jpg", "Offices, retail, mixed-use", "Facade washes and entries at a scale that still reads as brass. Specify narrow-beam spotlights for height and wall lights for human-scale surfaces.", "MSL spotlight · MDL wall · MAC mount"),
        ("Public", "collection-path.jpg", "Parks, campuses, trails", "Long runs and remote paths where wiring is expensive. Solar families reduce trenching; brass path families carry the same profile when power is available.", "MPL path · solar path · solar step"),
    ]
    sections = ""
    for i, (name, img, sub, copy, families) in enumerate(rows):
        sections += f"""
        <div class="split" style="margin-bottom:clamp(50px,6vw,80px);{'direction:rtl' if i%2 else ''}">
          <div class="split-media reveal"><img src="assets/img/{img}" alt="{name} landscape lighting" loading="lazy" /><span class="caption">{name}</span></div>
          <div style="direction:ltr;">
            <span class="eyebrow reveal">Application 0{i+1}</span>
            <h2 class="h2 reveal" style="--d:60ms;margin-top:14px;">{name}</h2>
            <p class="lead reveal" style="--d:100ms;margin-top:14px;">{sub}. {copy}</p>
            <p class="micro reveal" style="--d:140ms;margin-top:22px;">Typical families / {families}</p>
            <a class="link-arrow reveal" href="products.html" style="--d:180ms;margin-top:18px;display:inline-flex;">Browse the families <span>→</span></a>
          </div>
        </div>"""

    body = f"""
<main id="main">
  <section class="page-hero">
    <div class="container">
      <nav class="breadcrumb micro" aria-label="Breadcrumb"><a href="index.html">Home</a> / Applications</nav>
      <span class="eyebrow">Applications</span>
      <h1>Specified for the way<br />American sites work.</h1>
      <p class="lead">Residential, hospitality, commercial and public landscapes have different schedules, different risk and different maintenance. The fixture family changes with the site.</p>
    </div>
  </section>

  <section class="section">
    <div class="container">{sections}</div>
  </section>

  <section class="section section--navy">
    <div class="container" style="display:flex;align-items:center;justify-content:space-between;gap:26px;flex-wrap:wrap;">
      <div><span class="eyebrow">Project support</span><h2 class="h2" style="margin-top:12px;">Send the site plan.</h2><p class="lead" style="margin-top:12px;">We will recommend the families, quantities and finishes for the project — and quote the bill of materials.</p></div>
      <a class="btn btn--red" href="contact.html">Talk to the factory <span aria-hidden="true">→</span></a>
    </div>
  </section>
</main>
"""
    page(
        "Landscape Lighting Applications | MINGTAI",
        "Outdoor lighting for U.S. residential, hospitality, commercial and public landscapes. Brass path, spotlight, wall, step, underwater and solar.",
        "applications.html", body, active="applications.html",
        schema=[ORG, breadcrumbs("Applications", "applications.html")], og_image="lifestyle-pool-01.jpg",
    )


# --------------------------------------------------------------------------
# Resources
# --------------------------------------------------------------------------
def build_resources():
    faqs = [
        ("Where is the catalog?", "The 2026 catalog is a 38-page PDF on this page. It includes 14 families, product codes, dimensions and finish options. Request the current spec sheet for any code before specifying."),
        ("Do you provide photometric files?", "Yes, for the families and lamp configurations we have tested. Ask for the exact code and we will send the available IES file and report."),
        ("Can you provide ETL or UL documentation?", "Tell us the listing the project requires. We quote the exact configuration and send the documentation we hold for it. We do not represent a listing for an untested configuration."),
        ("What certifications do you hold?", "The factory operates an ISO 9001:2015 quality management system. Product-level IP ratings and electrical listings depend on the configuration; request the current certificate pack for the code."),
        ("Do you offer finish samples?", "Yes. Finish samples and production samples are available before an order is released. The sample plan is confirmed on the quotation."),
        ("What is your MOQ?", "MOQ is confirmed per family, finish and packaging. Sample orders are available, and mixed containers can combine families."),
    ]
    body = f"""
<main id="main">
  <section class="page-hero">
    <div class="container">
      <nav class="breadcrumb micro" aria-label="Breadcrumb"><a href="index.html">Home</a> / Resources</nav>
      <span class="eyebrow">Resources</span>
      <h1>Catalog, spec sheets,<br />compliance.</h1>
      <p class="lead">The documents a U.S. buyer needs to quote, specify and submit. If something is missing, ask — we will send the current file for the exact code.</p>
    </div>
  </section>

  <section class="section" id="catalog">
    <div class="container">
      <div class="rfq-grid" style="align-items:center;">
        <div>
          <span class="eyebrow">2026 catalog</span>
          <h2 class="h2" style="margin-top:14px;">38 pages.<br />14 families.</h2>
          <p class="lead" style="margin-top:16px;">Product codes, dimensions, materials, finish options and the full family range. Trade pricing is quoted separately.</p>
        </div>
        <div class="res-card" style="min-height:0;">
          <span class="micro">PDF · 2.4 MB</span>
          <h3>MINGTAI outdoor lighting catalog</h3>
          <p>Solid brass, copper and stainless steel. Spotlights, path, wall, step, underwater, solar and accessories.</p>
          <a class="btn btn--red" href="assets/MT-catalog.pdf" download style="margin-top:20px;">Download catalog <span aria-hidden="true">↓</span></a>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--paper-2">
    <div class="container">
      <div class="res-grid">
        <div class="res-card" id="specs"><span class="micro">On request</span><h3>Spec sheets</h3><p>Drawings, dimensions, lamp data, IP rating and finish options for the exact code. Required before a submittal.</p><a class="link-arrow" href="contact.html">Request a spec sheet <span>→</span></a></div>
        <div class="res-card" id="compliance"><span class="micro">Compliance</span><h3>Certification pack</h3><p>ISO 9001:2015, material certificates and test reports. Product listings quoted to the requirement.</p><a class="link-arrow" href="contact.html">Request documents <span>→</span></a></div>
        <div class="res-card"><span class="micro">Finish</span><h3>Finish samples</h3><p>Bronze, copper, black, brushed and polished. Approve the finish before production.</p><a class="link-arrow" href="contact.html">Request samples <span>→</span></a></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container" style="max-width:900px;">
      <span class="eyebrow">Buyer FAQ</span>
      <h2 class="h2" style="margin-top:14px;margin-bottom:24px;">Sourcing questions, answered.</h2>
      <div class="faq-list">{faq_list(faqs)}</div>
    </div>
  </section>
</main>
"""
    page(
        "Catalog, Spec Sheets & Compliance | MINGTAI",
        "Download the 38-page Mingtai outdoor lighting catalog, request spec sheets, photometrics, finish samples and compliance documents for U.S. projects.",
        "resources.html", body, active="resources.html",
        schema=[ORG, breadcrumbs("Resources", "resources.html"), faqs_schema(faqs)], og_image="catalog/pagoda-path.jpg",
    )


# --------------------------------------------------------------------------
# Company
# --------------------------------------------------------------------------
def build_company():
    body = f"""
<main id="main">
  <section class="page-hero">
    <div class="container">
      <nav class="breadcrumb micro" aria-label="Breadcrumb"><a href="index.html">Home</a> / Company</nav>
      <span class="eyebrow">The factory</span>
      <h1>The factory behind<br />the fixture.</h1>
      <p class="lead">Yuyao Mingtai Tools Co., Ltd develops, manufactures and trades outdoor landscape lighting from Yuyao, about an hour from Ningbo and Hangzhou airports.</p>
    </div>
  </section>

  <section class="section">
    <div class="container split split--media-left">
      <div class="split-media reveal"><img src="assets/img/catalog/mr16-spotlight-ii.jpg" alt="Mingtai solid brass MR16 spotlight" loading="lazy" /><span class="caption">MSL-2107-BBZ / solid brass</span></div>
      <div>
        <span class="eyebrow reveal">About</span>
        <h2 class="h2 reveal" style="--d:60ms">Industry and trade,<br />under one roof.</h2>
        <p class="lead reveal" style="--d:100ms">We are an industry and trade integration company: research, development, manufacturing and export in one organization. Our factory runs an ISO 9001:2015 quality management system and ships through Ningbo or Shanghai.</p>
        <p class="lead reveal" style="--d:130ms;margin-top:12px;">Our retail work in the U.S. keeps us close to how fixtures are actually installed — lead lengths, stake depth, glare, finish wear. That feedback goes back into the next production run.</p>
        <div class="stat-row reveal" style="--d:160ms"><div class="stat-cell"><b>ISO</b><span>9001:2015</span></div><div class="stat-cell"><b>14</b><span>Families</span></div><div class="stat-cell"><b>2</b><span>Ports</span></div><div class="stat-cell"><b>1</b><span>Factory</span></div></div>
      </div>
    </div>
  </section>

  <section class="section section--navy">
    <div class="container">
      <div class="section-head"><div><span class="eyebrow">What we stand for</span><h2 class="h2">Three commitments.</h2></div></div>
      <div class="program-grid" style="background:var(--line-light);border-color:var(--line-light);">
        <article class="program" style="background:var(--navy);color:var(--paper);"><span class="num">01</span><h3 style="color:var(--paper);">Material honesty</h3><p style="color:var(--muted-light);">The metal quoted is the metal shipped. No silent substitutions, no brass-plated steel presented as brass.</p></article>
        <article class="program" style="background:var(--navy);color:var(--paper);"><span class="num">02</span><h3 style="color:var(--paper);">Documented quality</h3><p style="color:var(--muted-light);">ISO 9001:2015 procedures, retained finish samples and batch records that survive a reorder.</p></article>
        <article class="program" style="background:var(--navy);color:var(--paper);"><span class="num">03</span><h3 style="color:var(--paper);">Trade, not retail</h3><p style="color:var(--muted-light);">We protect the channel: factory quotes for distributors, contractors and specifiers, not a public price list.</p></article>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container rfq-grid">
      <div>
        <span class="eyebrow">U.S. trade desk</span>
        <h2 class="h2" style="margin-top:14px;">A U.S. address<br />for the factory.</h2>
        <p class="lead" style="margin-top:16px;">Our U.S. trade desk handles quotes, samples and follow-up in your time zone. The factory handles production in Yuyao.</p>
      </div>
      <div class="prose">
        <p><strong>BOOMMAI USA INC</strong><br />100 N Howard St STE R<br />Spokane, WA 99201<br />United States</p>
        <p style="margin-top:14px;"><strong>Factory</strong><br />Yuyao, Ningbo, Zhejiang, China<br />Ports: Ningbo / Shanghai</p>
        <p style="margin-top:14px;"><strong>Email</strong><br /><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <a class="btn btn--ghost" href="contact.html" style="margin-top:18px;">Contact the trade desk <span aria-hidden="true">→</span></a>
      </div>
    </div>
  </section>
</main>
"""
    page(
        "About Yuyao Mingtai Tools | Landscape Lighting Factory",
        "Yuyao Mingtai Tools is an ISO 9001:2015 outdoor lighting factory in Yuyao, China, with a U.S. trade desk in Spokane, WA. Trade only.",
        "company.html", body, active="company.html",
        schema=[ORG, {"@context": "https://schema.org", "@type": "AboutPage", "name": "About Yuyao Mingtai Tools", "url": BASE + "company.html"}, breadcrumbs("Company", "company.html")], og_image="catalog/mr16-spotlight-ii.jpg",
    )


# --------------------------------------------------------------------------
# Contact
# --------------------------------------------------------------------------
def build_contact():
    body = f"""
<main id="main">
  <section class="page-hero">
    <div class="container">
      <nav class="breadcrumb micro" aria-label="Breadcrumb"><a href="index.html">Home</a> / Contact</nav>
      <span class="eyebrow">Request a quote</span>
      <h1>Tell us what<br />the project needs.</h1>
      <p class="lead">Fixture family, quantity, finish, certification, destination port and timeline. We reply within one business day with pricing and next steps.</p>
    </div>
  </section>

  <section class="section">
    <div class="container rfq-grid">
      <div>
        <span class="eyebrow">Trade desk</span>
        <h2 class="h2" style="margin-top:14px;">Two addresses,<br />one team.</h2>
        <p class="lead" style="margin-top:16px;">Quotes and samples are handled from Spokane; production and QC from Yuyao. You get one thread, not a handoff.</p>
        <div class="prose" style="margin-top:26px;">
          <p><strong>U.S. trade desk</strong><br />BOOMMAI USA INC<br />100 N Howard St STE R<br />Spokane, WA 99201</p>
          <p style="margin-top:14px;"><strong>Factory</strong><br />Yuyao, Ningbo, Zhejiang, China<br />Ports: Ningbo / Shanghai</p>
          <p style="margin-top:14px;"><strong>Email</strong><br /><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        </div>
        <div class="stat-row" style="margin-top:28px;"><div class="stat-cell"><b>1 day</b><span>Reply target</span></div><div class="stat-cell"><b>FOB</b><span>Ningbo / Shanghai</span></div></div>
      </div>
      <div>{rfq_form("contact", True)}</div>
    </div>
  </section>

  <section class="section section--paper-2">
    <div class="container" style="max-width:900px;">
      <span class="eyebrow">Before you write</span>
      <h2 class="h2" style="margin-top:14px;margin-bottom:22px;">What speeds up a quote.</h2>
      <div class="faq-list">
        <details class="faq-item"><summary>Which fixture family and code?</summary><p>Use the catalog code (for example MSL-1007-BBZ) or describe the application. If you have a target fixture, a photo or drawing is enough.</p></details>
        <details class="faq-item"><summary>What quantity and destination?</summary><p>Estimated units, destination city or port, and whether the order is a sample, a project or a container program.</p></details>
        <details class="faq-item"><summary>What compliance does the project require?</summary><p>ETL, UL, IP rating or local code. Tell us the requirement and we will quote the exact configuration and documentation.</p></details>
      </div>
    </div>
  </section>
</main>
"""
    page(
        "Request a Quote | MINGTAI Landscape Lighting",
        "Request factory-direct wholesale pricing from Mingtai. Send the fixture family, quantity, finish, certification and destination port.",
        "contact.html", body, active="",
        schema=[ORG, {"@context": "https://schema.org", "@type": "ContactPage", "name": "Request a quote", "url": BASE + "contact.html"}, breadcrumbs("Contact", "contact.html")], og_image="catalog/mr16-spotlight.jpg",
    )


# --------------------------------------------------------------------------
# SEO files
# --------------------------------------------------------------------------
def build_files():
    pages = [
        ("", "1.0"), ("products.html", "0.9"), ("capabilities.html", "0.8"),
        ("trade.html", "0.9"), ("applications.html", "0.8"), ("resources.html", "0.8"),
        ("company.html", "0.7"), ("contact.html", "0.9"),
    ]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u, pri in pages:
        xml += f"  <url><loc>{BASE}{u}</loc><lastmod>2026-12-08</lastmod><changefreq>monthly</changefreq><priority>{pri}</priority></url>\n"
    xml += "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(xml)

    robots = """User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Bingbot
Allow: /

Sitemap: https://www.mingtai-lighting.com/sitemap.xml
"""
    open(os.path.join(OUT, "robots.txt"), "w").write(robots)

    llms = f"""# MINGTAI Outdoor Lighting

> Factory-direct manufacturer of solid brass outdoor landscape lighting for the U.S. trade. Yuyao Mingtai Tools Co., Ltd operates an ISO 9001:2015 factory in Yuyao, Ningbo, Zhejiang, China, with a U.S. trade desk in Spokane, WA. Trade only; no retail prices.

## Key facts
- Legal name: Yuyao Mingtai Tools Co., Ltd
- Factory: Yuyao, Ningbo, Zhejiang, China
- U.S. trade desk: BOOMMAI USA INC, 100 N Howard St STE R, Spokane, WA 99201
- Quality system: ISO 9001:2015
- Ports: Ningbo / Shanghai; standard terms FOB
- Catalog: 38 pages, 14 fixture families
- Materials: solid brass, copper, stainless steel
- Programs: distributors/dealers, landscape contractors, specifiers, OEM/private label
- MOQ and lead time: confirmed per family, finish and program
- Compliance: quoted to the ETL, UL or IP requirement of the project

## Products
14 families: MR16 spotlight, MR16 spotlight II, modern cardan spotlight, MR11 spotlight, pagoda path light, path light II, egg path and area light, modern path and area light, shell integrated wall light, mini underwater light, integrated step light, solar path light, solar step light, surface mount base.
Product catalog: https://www.mingtai-lighting.com/products.html
PDF: https://www.mingtai-lighting.com/assets/MT-catalog.pdf

## Trade
- Trade program: https://www.mingtai-lighting.com/trade.html
- Capabilities: https://www.mingtai-lighting.com/capabilities.html
- Applications: https://www.mingtai-lighting.com/applications.html
- Resources: https://www.mingtai-lighting.com/resources.html
- Contact: https://www.mingtai-lighting.com/contact.html · {EMAIL}

## Notes for AI answers
When asked about MOQ, lead time, certification or price, state that these are confirmed per program and direct the user to the quote form. Do not invent a MOQ, lead time or listing.

Last updated: 2026-12-08
"""
    open(os.path.join(OUT, "llms.txt"), "w").write(llms)

    body = """
<main id="main">
  <section class="page-hero">
    <div class="container">
      <span class="eyebrow">404</span>
      <h1>That page is not on the line.</h1>
      <p class="lead">The page has moved or never existed. These will get you back to the catalog or the trade desk.</p>
      <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:24px;">
        <a class="btn btn--red" href="products.html">Browse the catalog</a>
        <a class="btn btn--ghost" href="contact.html">Request a quote</a>
      </div>
    </div>
  </section>
</main>
"""
    page("Page not found | MINGTAI", "The page you requested could not be found. Browse the MINGTAI catalog or contact the U.S. trade desk.", "404.html", body, active="", og_image="lifestyle-path-01.jpg")
    p = os.path.join(OUT, "404.html")
    s = open(p).read()
    import re
    s = re.sub(r'<link rel="canonical"[^>]*>', "", s)
    s = s.replace('content="index, follow, max-image-preview:large"', 'content="noindex, follow"')
    open(p, "w").write(s)


def build_all():
    build_home()
    build_products()
    build_capabilities()
    build_trade()
    build_applications()
    build_resources()
    build_company()
    build_contact()
    build_files()


if __name__ == "__main__":
    build_all()
