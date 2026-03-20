#!/usr/bin/env python3
"""Shared template module for the BCS website build system.

Provides reusable HTML templates, page scaffolding, SEO utilities,
and sitemap generation for all BCS site generators.
"""

import os
import json
import datetime

try:
    from translations import t as _t
except ImportError:
    def _t(key, lang="en"):
        return f"[{key}]"


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

SITE_URL = "https://www.businesscoresolutions.com"
OG_DEFAULT_IMAGE = f"{SITE_URL}/images/og-default.png"

LOCALE_MAP = {"en": "en_US", "de": "de_DE", "nl": "nl_NL"}


# ---------------------------------------------------------------------------
# Utility functions
# ---------------------------------------------------------------------------

def slugify(text):
    """Convert text to a URL-friendly slug."""
    return (
        text.lower()
        .strip()
        .replace(",", "")
        .replace("&", "and")
        .replace("(", "")
        .replace(")", "")
        .replace("/", "-")
        .replace("  ", " ")
        .replace(" ", "-")
        .replace("--", "-")
        .strip("-")
    )


def truncate_description(text, max_len=160):
    """Truncate text at a word boundary, not mid-word."""
    if len(text) <= max_len:
        return text
    truncated = text[:max_len]
    last_space = truncated.rfind(" ")
    if last_space > max_len * 0.6:
        truncated = truncated[:last_space]
    return truncated.rstrip(".,;:- ")


def _resolve_breadcrumb_url(href, canonical_path):
    """Convert a relative breadcrumb href to an absolute URL."""
    if not href:
        return None
    if href.startswith("http"):
        return href
    if canonical_path:
        from posixpath import normpath, dirname
        base = dirname(canonical_path)
        resolved = normpath(base + "/" + href)
        return f"{SITE_URL}/{resolved}"
    return f"{SITE_URL}/{href}"


def generate_breadcrumb_jsonld(breadcrumbs, canonical_path=None):
    """Generate JSON-LD structured data for a breadcrumb trail.

    Args:
        breadcrumbs: List of (label, href) tuples.
        canonical_path: The canonical path of the current page (for resolving relative URLs).

    Returns:
        JSON string of BreadcrumbList schema.
    """
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL}]
    for i, (label, href) in enumerate(breadcrumbs):
        item = {"@type": "ListItem", "position": i + 2, "name": label}
        if href:
            resolved = _resolve_breadcrumb_url(href, canonical_path)
            if resolved:
                item["item"] = resolved
        items.append(item)
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": items,
    })


# ---------------------------------------------------------------------------
# Page template (full HTML scaffold)
# ---------------------------------------------------------------------------

def page_template(title, description, keywords, breadcrumbs, content_html, depth=2,
                  canonical_path=None, og_image=None, og_type="website",
                  article_meta=None, json_ld=None, extra_css=None,
                  geo_meta=None, hreflang_paths=None,
                  cta_title="Ready for Near-Zero Touch Enterprise Operations?",
                  cta_desc="See how BCS \u2014 the World's First Agentic System Integrator \u2014 delivers autonomous operations through Symphony, deKorvai, and Anugal.",
                  lang="en"):
    """Generate a full HTML page with SEO enhancements.

    Args:
        title:          Page title (appended with ' | Business Core Solutions').
        description:    Meta description.
        keywords:       Meta keywords string.
        breadcrumbs:    List of (label, href) tuples for breadcrumb trail.
        content_html:   Inner HTML placed inside <main>.
        depth:          Directory depth from site root (for relative paths).
        canonical_path: Optional path fragment for canonical URL (e.g. 'solutions/enterprise-transformation/index.html').
        og_image:       Optional Open Graph image URL.
        og_type:        Open Graph type (default 'website').
        article_meta:   Optional dict with 'published_time', 'modified_time', 'author', 'section' for article pages.
        json_ld:        Optional JSON-LD string to inject (in addition to auto-generated breadcrumb schema).
        extra_css:      Optional list of CSS file paths to include after pages.css.
        cta_title:      CTA section heading.
        cta_desc:       CTA section description text.
        lang:           Language code ('en', 'de', 'nl'). Default 'en'.

    Returns:
        Complete HTML string.
    """
    css_path = "../" * depth + "css/style.css?v=3"
    home_path = "../" * depth + "index.html"
    logo_path = "../" * depth + "BCS Logo_White.png"

    # --- Language-aware labels ---
    lbl_home = _t("tpl_home", lang)
    lbl_solutions = _t("nav_solutions", lang)
    lbl_platforms = _t("nav_platforms", lang)
    lbl_services = _t("nav_services", lang)
    lbl_insights = _t("nav_insights", lang)
    lbl_about = _t("nav_about", lang)
    lbl_book_demo = _t("nav_book_demo", lang)
    lbl_explore = _t("tpl_explore_platforms", lang)
    lbl_footer_rights = _t("footer_rights", lang)
    lbl_footer_tagline = _t("footer_tagline", lang)

    # --- Language switcher HTML ---
    lang_switcher = ""
    if lang != "en":
        lang_prefix = "../" * depth
        lang_switcher = f'''
      <div class="lang-switcher">
        <a href="{lang_prefix}index.html" class="lang-link">EN</a>
        <a href="{lang_prefix}de/index.html" class="lang-link{"" if lang != "de" else " active"}">DE</a>
        <a href="{lang_prefix}nl/index.html" class="lang-link{"" if lang != "nl" else " active"}">NL</a>
      </div>'''
    else:
        lang_switcher = f'''
      <div class="lang-switcher">
        <a href="{home_path}" class="lang-link active">EN</a>
        <a href="{"../" * depth}de/index.html" class="lang-link">DE</a>
        <a href="{"../" * depth}nl/index.html" class="lang-link">NL</a>
      </div>'''

    # --- Breadcrumb navigation HTML ---
    bc_html = f'<a href="{home_path}">{lbl_home}</a>'
    for i, (label, href) in enumerate(breadcrumbs):
        if href:
            bc_html += f' <span class="bc-sep">/</span> <a href="{href}">{label}</a>'
        else:
            bc_html += f' <span class="bc-sep">/</span> <span class="bc-current">{label}</span>'

    # --- Canonical URL ---
    canonical_html = ""
    if canonical_path:
        canonical_html = f'\n  <link rel="canonical" href="{SITE_URL}/{canonical_path}">'

    # --- hreflang tags ---
    hreflang_html = ""
    if hreflang_paths:
        for hl_lang, hl_path in hreflang_paths.items():
            hreflang_html += f'\n  <link rel="alternate" hreflang="{hl_lang}" href="{SITE_URL}/{hl_path}">'
        if "x-default" not in hreflang_paths and "en" in hreflang_paths:
            hreflang_html += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE_URL}/{hreflang_paths["en"]}">'
    canonical_html += hreflang_html

    # --- Resolved OG image (always present) ---
    resolved_og_image = og_image or OG_DEFAULT_IMAGE

    # --- Open Graph tags ---
    og_html = f'''
  <meta property="og:title" content="{title} | Business Core Solutions">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="{og_type}">'''
    if canonical_path:
        og_html += f'\n  <meta property="og:url" content="{SITE_URL}/{canonical_path}">'
    og_html += f'\n  <meta property="og:image" content="{resolved_og_image}">'
    og_html += f'\n  <meta property="og:site_name" content="Business Core Solutions">'
    og_html += f'\n  <meta property="og:locale" content="{LOCALE_MAP.get(lang, "en_US")}">'

    # --- Twitter Card tags ---
    twitter_html = f'''
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title} | Business Core Solutions">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{resolved_og_image}">'''

    # --- Article meta (for blog posts / articles) ---
    article_html = ""
    if article_meta:
        if article_meta.get("published_time"):
            article_html += f'\n  <meta property="article:published_time" content="{article_meta["published_time"]}">'
        if article_meta.get("modified_time"):
            article_html += f'\n  <meta property="article:modified_time" content="{article_meta["modified_time"]}">'
        if article_meta.get("author"):
            article_html += f'\n  <meta property="article:author" content="{article_meta["author"]}">'
        if article_meta.get("section"):
            article_html += f'\n  <meta property="article:section" content="{article_meta["section"]}">'

    # --- GEO meta tags ---
    geo_html = ""
    if geo_meta:
        if geo_meta.get("region"):
            geo_html += f'\n  <meta name="geo.region" content="{geo_meta["region"]}">'
        if geo_meta.get("placename"):
            geo_html += f'\n  <meta name="geo.placename" content="{geo_meta["placename"]}">'
        if geo_meta.get("position"):
            geo_html += f'\n  <meta name="geo.position" content="{geo_meta["position"]}">'
            geo_html += f'\n  <meta name="ICBM" content="{geo_meta["position"].replace(";", ", ")}">'

    # --- Extra CSS links ---
    extra_css_html = ""
    if extra_css:
        for css_file in extra_css:
            extra_css_html += f'\n  <link rel="stylesheet" href="{"../" * depth}css/{css_file}">'

    # --- Favicon ---
    favicon_path = "../" * depth + "favicon.png"

    # --- JSON-LD structured data ---
    breadcrumb_ld = generate_breadcrumb_jsonld(breadcrumbs, canonical_path=canonical_path)
    jsonld_html = f'''
  <script type="application/ld+json">
{breadcrumb_ld}
  </script>'''
    if json_ld:
        jsonld_html += f'''
  <script type="application/ld+json">
{json_ld}
  </script>'''

    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | Business Core Solutions</title>
  <meta name="description" content="{description}">
  <meta name="keywords" content="{keywords}">
  <meta name="author" content="Business Core Solutions">
  <meta name="robots" content="index, follow">
  <link rel="icon" type="image/png" href="{favicon_path}">{canonical_html}{og_html}{twitter_html}{article_html}{geo_html}
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{css_path}">
  <link rel="stylesheet" href="{"../" * depth}css/pages.css">{extra_css_html}{jsonld_html}
  <!-- Calendly popup widget -->
  <link href="https://assets.calendly.com/assets/external/widget.css" rel="stylesheet">
  <script src="https://assets.calendly.com/assets/external/widget.js" type="text/javascript" async></script>
</head>
<body>
  <header class="nav-header" id="navbar">
    <nav class="nav-container">
      <a href="{home_path}" class="nav-logo" aria-label="Business Core Solutions Home">
        <img src="{logo_path}" alt="BCS" class="logo-img" style="height:32px;width:auto;">
        <span class="logo-text">Business Core Solutions</span>
      </a>
      <ul class="nav-links" id="navLinks">
        <li class="nav-item has-dropdown">
          <button class="nav-link" aria-expanded="false" aria-haspopup="true">Platforms <svg width="10" height="6" viewBox="0 0 10 6" fill="none"><path d="M1 1L5 5L9 1" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg></button>
          <div class="dropdown-menu">
            <a href="{home_path}#symphony" class="dropdown-item">
              <span class="dropdown-icon symphony-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M12 1v4M12 19v4M4.22 4.22l2.83 2.83M16.95 16.95l2.83 2.83M1 12h4M19 12h4M4.22 19.78l2.83-2.83M16.95 7.05l2.83-2.83"/></svg>
              </span>
              <div>
                <strong>Symphony</strong>
                <span>Orchestration Control Plane</span>
              </div>
            </a>
            <a href="{home_path}#anugal" class="dropdown-item">
              <span class="dropdown-icon anugal-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
              </span>
              <div>
                <strong>Anugal</strong>
                <span>Identity Governance &amp; Administration</span>
              </div>
            </a>
            <a href="{home_path}#dekorvai" class="dropdown-item">
              <span class="dropdown-icon dekorvai-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 16V8a2 2 0 00-1-1.73l-7-4a2 2 0 00-2 0l-7 4A2 2 0 003 8v8a2 2 0 001 1.73l7 4a2 2 0 002 0l7-4A2 2 0 0021 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>
              </span>
              <div>
                <strong>deKorvai</strong>
                <span>Data Quality, Scrambling &amp; ETL</span>
              </div>
            </a>
          </div>
        </li>
        <li class="nav-item has-dropdown">
          <button class="nav-link" aria-expanded="false" aria-haspopup="true">Solutions <svg width="10" height="6" viewBox="0 0 10 6" fill="none"><path d="M1 1L5 5L9 1" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg></button>
          <div class="dropdown-menu">
            <a href="{"../" * depth}solutions/enterprise-transformation/index.html" class="dropdown-item">
              <div>
                <strong>Enterprise Transformation</strong>
                <span>SAP Cloud ERP, RISE, GROW, BTP &amp; more</span>
              </div>
            </a>
            <a href="{"../" * depth}solutions/customer-experience/index.html" class="dropdown-item">
              <div>
                <strong>Customer Experience</strong>
                <span>Salesforce Sales, Service, Marketing &amp; Data Cloud</span>
              </div>
            </a>
            <a href="{"../" * depth}solutions/enterprise-content/index.html" class="dropdown-item">
              <div>
                <strong>Enterprise Content</strong>
                <span>OpenText ECM, Archive, Capture &amp; Exstream</span>
              </div>
            </a>
            <a href="{"../" * depth}solutions/data-analytics/index.html" class="dropdown-item">
              <div>
                <strong>Data &amp; Analytics</strong>
                <span>SAP BW, Datasphere, Azure, AWS &amp; GCP Data Platforms</span>
              </div>
            </a>
            <a href="{"../" * depth}solutions/agentic-as-a-service/index.html" class="dropdown-item">
              <div>
                <strong>Agentic As A Service</strong>
                <span>AI Agent Design, Orchestration &amp; Autonomous Operations</span>
              </div>
            </a>
          </div>
        </li>
        <li class="nav-item"><a href="{home_path}#cases" class="nav-link">Customers</a></li>
        <li class="nav-item"><a href="{"../" * depth}industries/index.html" class="nav-link">Industries</a></li>
        <li class="nav-item has-dropdown">
          <button class="nav-link" aria-expanded="false" aria-haspopup="true">Services <svg width="10" height="6" viewBox="0 0 10 6" fill="none"><path d="M1 1L5 5L9 1" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg></button>
          <div class="dropdown-menu">
            <a href="{"../" * depth}solutions/sap-services/index.html" class="dropdown-item">
              <div>
                <strong>SAP Services</strong>
                <span>Consulting, Implementation, Migration &amp; AMS</span>
              </div>
            </a>
            <a href="{"../" * depth}solutions/salesforce-services/index.html" class="dropdown-item">
              <div>
                <strong>Salesforce Services</strong>
                <span>Consulting, Development, Integration &amp; AMS</span>
              </div>
            </a>
            <a href="{"../" * depth}solutions/opentext-services/index.html" class="dropdown-item">
              <div>
                <strong>OpenText Services</strong>
                <span>Consulting, Implementation &amp; Managed Services</span>
              </div>
            </a>
            <a href="{"../" * depth}solutions/cloud-infrastructure/index.html" class="dropdown-item">
              <div>
                <strong>Cloud &amp; Infrastructure</strong>
                <span>Migration, DevOps, Security &amp; Management</span>
              </div>
            </a>
            <a href="{"../" * depth}solutions/data-practice/index.html" class="dropdown-item">
              <div>
                <strong>Data Practice</strong>
                <span>Data Platforms on Azure, AWS, GCP, SAP BW &amp; Datasphere</span>
              </div>
            </a>
          </div>
        </li>
        <li class="nav-item"><a href="{"../" * depth}insights/index.html" class="nav-link">{lbl_insights}</a></li>
        <li class="nav-item"><a href="{home_path}#about" class="nav-link">{lbl_about}</a></li>
      </ul>{lang_switcher}
      <div class="nav-actions">
        <a href="#" onclick="Calendly.initPopupWidget({{url:'https://calendly.com/symphonydemo/bcs'}});return false;" class="btn btn-primary nav-cta">{lbl_book_demo}</a>
        <button class="mobile-menu-btn" id="mobileMenuBtn" aria-label="Toggle menu" aria-expanded="false">
          <span></span><span></span><span></span>
        </button>
      </div>
    </nav>
  </header>

  <main>
    <div class="page-breadcrumb">
      <div class="container">{bc_html}</div>
    </div>
{content_html}
  </main>

  <section class="page-cta-section">
    <div class="container">
      <h2>{cta_title}</h2>
      <p>{cta_desc}</p>
      <div class="page-cta-buttons">
        <a href="#" onclick="Calendly.initPopupWidget({{url:'https://calendly.com/symphonydemo/bcs'}});return false;" class="btn-primary">{lbl_book_demo}</a>
        <a href="{home_path}" class="btn-secondary">{lbl_explore}</a>
      </div>
    </div>
  </section>

  <footer class="page-footer">
    <div class="container">
      <div class="footer-bottom">
        <p>{lbl_footer_rights}</p>
        <p>{lbl_footer_tagline}</p>
      </div>
    </div>
  </footer>
</body>
</html>'''


# ---------------------------------------------------------------------------
# Content templates
# ---------------------------------------------------------------------------

def l1_landing(title, tag, subtitle, description, children, related_platforms=None, depth=2, lang="en"):
    """L1 landing page with hero + child cards grid."""
    lbl_learn = _t("tpl_learn_more", lang)
    lbl_rel = _t("tpl_related_platforms", lang)
    cards = ""
    for child in children:
        cards += f'''
        <a href="{child['href']}" class="solution-card">
          <div class="solution-card-icon">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/></svg>
          </div>
          <h3>{child['title']}</h3>
          <p>{child['desc']}</p>
          <span class="card-link">{lbl_learn} &rarr;</span>
        </a>'''

    platforms_html = ""
    if related_platforms:
        tags = "".join(f'<span class="rel-tag">{p}</span>' for p in related_platforms)
        platforms_html = f'''
    <section class="page-section">
      <div class="container">
        <h2 class="page-section-title">{lbl_rel}</h2>
        <div class="rel-tags">{tags}</div>
      </div>
    </section>'''

    return f'''
    <section class="page-hero">
      <div class="container">
        <span class="page-tag">{tag}</span>
        <h1 class="page-title">{title}</h1>
        <p class="page-subtitle">{subtitle}</p>
      </div>
    </section>

    <section class="page-section">
      <div class="container">
        <p class="page-intro">{description}</p>
        <div class="solutions-grid">{cards}
        </div>
      </div>
    </section>
{platforms_html}'''


def detail_page(title, tag, description, features, keywords_list=None, why_bcs=None, depth=2, lang="en"):
    """Detail page for L2/L3 items."""
    lbl_why = _t("tpl_why_bcs", lang)
    feat_html = ""
    for f in features:
        feat_html += f'''
          <div class="feature-item">
            <div class="feature-icon">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><polyline points="20 6 9 17 4 12"/></svg>
            </div>
            <div>
              <h3>{f['title']}</h3>
              <p>{f['desc']}</p>
            </div>
          </div>'''

    why_html = ""
    if why_bcs:
        items = "".join(f"<li>{w}</li>" for w in why_bcs)
        why_html = f'''
    <section class="page-section dark-section">
      <div class="container">
        <h2 class="page-section-title">{lbl_why}</h2>
        <ul class="why-list">{items}</ul>
      </div>
    </section>'''

    return f'''
    <section class="page-hero">
      <div class="container">
        <span class="page-tag">{tag}</span>
        <h1 class="page-title">{title}</h1>
        <p class="page-subtitle">{description}</p>
      </div>
    </section>

    <section class="page-section">
      <div class="container">
        <div class="features-list">{feat_html}
        </div>
      </div>
    </section>
{why_html}'''


def insights_listing(title, tag, description, items, depth=1):
    """Insights listing page.

    Insight cards render as <a> tags when the item has an 'href' key,
    otherwise as <div> tags.
    """
    cards = ""
    for item in items:
        href = item.get('href', '')
        if href:
            cards += f'''
        <a href="{href}" class="insight-card">'''
        else:
            cards += f'''
        <div class="insight-card">'''
        cards += f'''
          <div class="insight-card-top">
            <span class="insight-type">{item['type']}</span>
          </div>
          <h3>{item['title']}</h3>
          <p>{item['desc']}</p>
          <span class="card-link">{item.get('cta', 'Read more')} &rarr;</span>'''
        if href:
            cards += '\n        </a>'
        else:
            cards += '\n        </div>'

    return f'''
    <section class="page-hero">
      <div class="container">
        <span class="page-tag">{tag}</span>
        <h1 class="page-title">{title}</h1>
        <p class="page-subtitle">{description}</p>
      </div>
    </section>

    <section class="page-section">
      <div class="container">
        <div class="insights-grid">{cards}
        </div>
      </div>
    </section>'''


def blog_post_page(title, date, author, category, body_html,
                   reading_time=None, featured_image=None, related_posts=None):
    """Blog article page content.

    Args:
        title:          Article title.
        date:           Publication date (datetime.date or string).
        author:         Author name.
        category:       Category / tag label shown in the hero.
        body_html:      Article body as HTML.
        reading_time:   Optional estimated reading time in minutes.
        featured_image: Optional path/URL to a featured image.
        related_posts:  Optional list of dicts with 'slug', 'type', 'title' keys.

    Returns:
        HTML string for the page content (to be wrapped by page_template).
    """
    date_formatted = date.strftime("%B %d, %Y") if hasattr(date, 'strftime') else str(date)
    reading_html = f'<span class="blog-reading-time">{reading_time} min read</span>' if reading_time else ''
    image_html = f'''
    <div class="blog-featured-image">
      <img src="{featured_image}" alt="{title}" loading="lazy">
    </div>''' if featured_image else ''

    related_html = ''
    if related_posts:
        cards = ''
        for p in related_posts[:3]:
            cards += f'''
            <a href="{p['slug']}.html" class="blog-related-card">
              <span class="insight-type">{p['type']}</span>
              <h4>{p['title']}</h4>
              <span class="card-link">Read article &rarr;</span>
            </a>'''
        related_html = f'''
    <section class="page-section">
      <div class="container">
        <h2 class="page-section-title">Related Articles</h2>
        <div class="blog-related-grid">{cards}
        </div>
      </div>
    </section>'''

    return f'''
    <section class="page-hero blog-hero">
      <div class="container">
        <span class="page-tag">{category}</span>
        <h1 class="page-title">{title}</h1>
        <div class="blog-meta">
          <span class="blog-author">{author}</span>
          <span class="blog-date">{date_formatted}</span>
          {reading_html}
        </div>
      </div>
    </section>
    {image_html}
    <article class="blog-article">
      <div class="container blog-container">
        <div class="blog-content">
          {body_html}
        </div>
      </div>
    </article>

    <section class="page-section dark-section">
      <div class="container blog-share">
        <h3>Share this article</h3>
        <div class="blog-share-buttons">
          <a href="#" class="share-btn" onclick="window.open('https://www.linkedin.com/sharing/share-offsite/?url='+encodeURIComponent(window.location.href),'_blank','width=600,height=400');return false;">LinkedIn</a>
          <a href="#" class="share-btn" onclick="window.open('https://twitter.com/intent/tweet?url='+encodeURIComponent(window.location.href)+'&amp;text='+encodeURIComponent(document.title),'_blank','width=600,height=400');return false;">X / Twitter</a>
          <a href="#" class="share-btn" onclick="navigator.clipboard.writeText(window.location.href);this.textContent='Copied!';return false;">Copy link</a>
        </div>
      </div>
    </section>
{related_html}'''


def content_detail_page(title, date, category, body_html, cta_text=None,
                        cta_link=None, featured_image=None, location=None,
                        related_items=None, section_name="Insights"):
    """Detail page for events, webinars, success stories, and newsroom items.

    Args:
        title:          Item title.
        date:           Publication/event date (datetime.date or string).
        category:       Category label shown in the hero.
        body_html:      Body content as HTML.
        cta_text:       Optional call-to-action button text.
        cta_link:       Optional call-to-action URL.
        featured_image: Optional path/URL to a featured image.
        location:       Optional location string (for events).
        related_items:  Optional list of dicts with 'slug', 'type', 'title' keys.
        section_name:   Name of the parent section (e.g. 'Events', 'Webinars').

    Returns:
        HTML string for the page content (to be wrapped by page_template).
    """
    date_formatted = date.strftime("%B %d, %Y") if hasattr(date, 'strftime') else str(date)
    location_html = f'<span class="blog-reading-time">{location}</span>' if location else ''
    image_html = f'''
    <div class="blog-featured-image">
      <img src="{featured_image}" alt="{title}" loading="lazy">
    </div>''' if featured_image else ''

    cta_html = ''
    if cta_text and cta_link:
        cta_html = f'''
    <div style="text-align:center;margin:2rem 0;">
      <a href="{cta_link}" class="btn-primary" target="_blank" rel="noopener">{cta_text}</a>
    </div>'''

    related_html = ''
    if related_items:
        cards = ''
        for p in related_items[:3]:
            cards += f'''
            <a href="{p['slug']}.html" class="blog-related-card">
              <span class="insight-type">{p['type']}</span>
              <h4>{p['title']}</h4>
              <span class="card-link">Read more &rarr;</span>
            </a>'''
        related_html = f'''
    <section class="page-section">
      <div class="container">
        <h2 class="page-section-title">Related {section_name}</h2>
        <div class="blog-related-grid">{cards}
        </div>
      </div>
    </section>'''

    return f'''
    <section class="page-hero blog-hero">
      <div class="container">
        <span class="page-tag">{category}</span>
        <h1 class="page-title">{title}</h1>
        <div class="blog-meta">
          <span class="blog-date">{date_formatted}</span>
          {location_html}
        </div>
      </div>
    </section>
    {image_html}
    <article class="blog-article">
      <div class="container blog-container">
        <div class="blog-content">
          {body_html}
          {cta_html}
        </div>
      </div>
    </article>
{related_html}'''


# ---------------------------------------------------------------------------
# File I/O
# ---------------------------------------------------------------------------

def write_page(path, html):
    """Write an HTML page to disk, creating directories as needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(html)
    print(f"  Created: {path}")


# ---------------------------------------------------------------------------
# SEO / Sitemap
# ---------------------------------------------------------------------------

def job_detail_page(title, department, employment_type, experience_level,
                    location, work_model, salary_range, body_html):
    """Generate HTML content for a single job posting detail page.

    Returns an HTML fragment to be wrapped by page_template().
    """
    # Badge helpers
    badges_html = f'''
    <div class="job-meta-badges">
      <span class="job-meta-badge primary">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/></svg>
        {department}
      </span>
      <span class="job-meta-badge">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
        {location}
      </span>
      <span class="job-meta-badge">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
        {employment_type}
      </span>
      <span class="job-meta-badge">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
        {experience_level}
      </span>
      <span class="job-meta-badge">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
        {work_model}
      </span>
    </div>'''

    salary_html = ""
    if salary_range:
        salary_html = f'<p style="color:var(--accent);font-weight:600;font-size:1.1rem;margin-bottom:1.5rem;">{salary_range}</p>'

    escaped_title = title.replace("'", "\\'")

    return f'''
  <section class="job-header">
    <div class="container">
      <h1>{title}</h1>
      {badges_html}
      {salary_html}
    </div>
  </section>

  <section class="job-content">
    <div class="container" style="display:grid;grid-template-columns:1fr 380px;gap:3rem;">
      <div class="job-body">
        {body_html}

        <div class="job-share">
          <span>Share:</span>
          <a href="https://www.linkedin.com/sharing/share-offsite/?url=" target="_blank" rel="noopener" aria-label="Share on LinkedIn">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 0 1-2.063-2.065 2.064 2.064 0 1 1 2.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>
          </a>
          <a href="https://twitter.com/intent/tweet?text=" target="_blank" rel="noopener" aria-label="Share on Twitter">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>
          </a>
        </div>
      </div>

      <div class="apply-sidebar">
        <div class="apply-form-card" id="applyForm">
          <h3>Apply for this Role</h3>
          <p class="form-subtitle">Fields marked with <span style="color:var(--accent);">*</span> are required</p>

          <form name="job-application" method="POST" data-netlify="true" data-netlify-recaptcha="true" netlify-honeypot="bot-field" enctype="multipart/form-data" action="/careers/thank-you.html">
            <input type="hidden" name="form-name" value="job-application">
            <input type="hidden" name="job-title" value="{title}">
            <p style="display:none"><label>Don\'t fill this: <input name="bot-field"></label></p>

            <div class="form-group">
              <label>Full Name <span class="required">*</span></label>
              <input type="text" name="full-name" required placeholder="Your full name">
            </div>

            <div class="form-group">
              <label>Email <span class="required">*</span></label>
              <input type="email" name="email" required placeholder="your@email.com">
            </div>

            <div class="form-group">
              <label>Phone</label>
              <input type="tel" name="phone" placeholder="+1 (555) 000-0000">
            </div>

            <div class="form-group">
              <label>LinkedIn Profile <span class="required">*</span></label>
              <input type="url" name="linkedin" required placeholder="https://linkedin.com/in/yourprofile">
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>Current CTC <span class="required">*</span></label>
                <input type="text" name="current-ctc" required placeholder="e.g. 12 LPA">
              </div>
              <div class="form-group">
                <label>Expected CTC <span class="required">*</span></label>
                <input type="text" name="expected-ctc" required placeholder="e.g. 18 LPA">
              </div>
            </div>

            <div class="form-group">
              <label>Resume / CV <span class="required">*</span></label>
              <input type="file" name="resume" required accept=".pdf,.doc,.docx">
              <p class="file-hint">PDF, DOC, or DOCX (max 10 MB)</p>
            </div>

            <div class="form-group">
              <label>Cover Note</label>
              <textarea name="cover-note" rows="3" placeholder="Why are you interested in this role?"></textarea>
            </div>

            <div data-netlify-recaptcha="true" style="margin-bottom:1rem;"></div>
            <button type="submit" class="btn-apply">Submit Application</button>
          </form>
        </div>
      </div>
    </div>
  </section>'''


def careers_listing(jobs, depth=0):
    """Generate HTML for the careers listing page with filter controls.

    Args:
        jobs: List of job dicts with keys: title, slug, department, location,
              employment_type, experience_level, work_model, description.
        depth: Directory nesting for relative paths.

    Returns:
        HTML string for the page content.
    """
    # Collect unique filter values
    departments = sorted(set(j["department"] for j in jobs))
    locations = sorted(set(j["location"] for j in jobs))
    types = sorted(set(j["employment_type"] for j in jobs))
    models = sorted(set(j["work_model"] for j in jobs))

    dept_opts = "".join(f'<option value="{d}">{d}</option>' for d in departments)
    loc_opts = "".join(f'<option value="{l}">{l}</option>' for l in locations)
    type_opts = "".join(f'<option value="{t}">{t}</option>' for t in types)
    model_opts = "".join(f'<option value="{m}">{m}</option>' for m in models)

    # Build job cards
    cards = []
    for j in jobs:
        cards.append(f'''
      <a href="jobs/{j['slug']}.html" class="job-card"
         data-dept="{j['department']}" data-loc="{j['location']}"
         data-type="{j['employment_type']}" data-model="{j['work_model']}">
        <h3 class="job-card-title">{j['title']}</h3>
        <div class="job-card-meta">
          <span class="job-tag dept">{j['department']}</span>
          <span class="job-tag location-tag">{j['location']}</span>
          <span class="job-tag">{j['employment_type']}</span>
          <span class="job-tag">{j['work_model']}</span>
        </div>
        <p class="job-card-desc">{j['description']}</p>
        <span class="job-card-cta">View Position <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg></span>
      </a>''')

    cards_html = "\n".join(cards)

    return f'''
  <section class="careers-hero">
    <div class="container">
      <div class="section-tag">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>
        Careers at BCS
      </div>
      <h1>Join the <span class="gradient-text">Agentic Revolution</span></h1>
      <p class="hero-sub">Build the platforms that are redefining enterprise operations. Work alongside 480+ professionals across 6 countries, shaping the future as the world\'s first Agentic System Integrator.</p>
      <div class="careers-stats">
        <div class="careers-stat"><div class="stat-val">480+</div><div class="stat-lbl">Team Members</div></div>
        <div class="careers-stat"><div class="stat-val">6</div><div class="stat-lbl">Countries</div></div>
        <div class="careers-stat"><div class="stat-val">4x</div><div class="stat-lbl">GPTW Certified</div></div>
      </div>
    </div>
  </section>

  <section style="padding:0 0 var(--section-padding);">
    <div class="container">
      <div class="filter-bar" id="filterBar">
        <select id="filterDept" aria-label="Filter by department">
          <option value="">All Departments</option>
          {dept_opts}
        </select>
        <select id="filterLoc" aria-label="Filter by location">
          <option value="">All Locations</option>
          {loc_opts}
        </select>
        <select id="filterType" aria-label="Filter by employment type">
          <option value="">All Types</option>
          {type_opts}
        </select>
        <select id="filterModel" aria-label="Filter by work model">
          <option value="">All Work Models</option>
          {model_opts}
        </select>
      </div>

      <p class="filter-count"><strong id="jobCount">{len(jobs)}</strong> open position{"s" if len(jobs) != 1 else ""}</p>

      <div class="jobs-grid" id="jobsGrid">
        {cards_html}
      </div>

      <div class="jobs-empty" id="jobsEmpty">
        <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" style="margin:0 auto 1rem;display:block;color:var(--text-tertiary)"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
        <p>No positions match your filters. Try adjusting your criteria.</p>
      </div>
    </div>
  </section>

  <script>
  (function() {{
    const grid = document.getElementById('jobsGrid');
    const cards = Array.from(grid.querySelectorAll('.job-card'));
    const countEl = document.getElementById('jobCount');
    const emptyEl = document.getElementById('jobsEmpty');
    const filters = {{
      dept: document.getElementById('filterDept'),
      loc: document.getElementById('filterLoc'),
      type: document.getElementById('filterType'),
      model: document.getElementById('filterModel'),
    }};

    function applyFilters() {{
      const d = filters.dept.value;
      const l = filters.loc.value;
      const t = filters.type.value;
      const m = filters.model.value;
      let count = 0;

      cards.forEach(function(card) {{
        const show = (!d || card.dataset.dept === d)
          && (!l || card.dataset.loc === l)
          && (!t || card.dataset.type === t)
          && (!m || card.dataset.model === m);
        card.style.display = show ? '' : 'none';
        if (show) count++;
      }});

      countEl.textContent = count;
      emptyEl.classList.toggle('visible', count === 0);
    }}

    Object.values(filters).forEach(function(sel) {{
      sel.addEventListener('change', applyFilters);
    }});
  }})();
  </script>'''


def generate_sitemap(root_dir, site_url):
    """Walk root_dir for HTML files and generate sitemap.xml.

    Skips admin, .claude, __pycache__, node_modules, and content directories.
    Assigns priority based on page type:
        - Root index.html: 1.0
        - Section index.html: 0.9
        - Blog posts (insights/blogs/): 0.8
        - All other pages: 0.7

    Args:
        root_dir: Absolute path to the site root directory.
        site_url: Base URL of the site (no trailing slash).
    """
    today = datetime.date.today().isoformat()
    urls = []
    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Skip non-publishable directories
        dirnames[:] = [d for d in dirnames if d not in ('admin', '.claude', '__pycache__', 'node_modules', 'content')]
        for f in filenames:
            if f.endswith('.html'):
                full = os.path.join(dirpath, f)
                rel = os.path.relpath(full, root_dir)
                if rel == 'index.html':
                    loc = site_url + '/'
                    priority = '1.0'
                elif '/index.html' in rel:
                    loc = f'{site_url}/{rel}'
                    priority = '0.9'
                elif 'insights/blogs/' in rel:
                    loc = f'{site_url}/{rel}'
                    priority = '0.8'
                else:
                    loc = f'{site_url}/{rel}'
                    priority = '0.7'
                urls.append(f'  <url>\n    <loc>{loc}</loc>\n    <lastmod>{today}</lastmod>\n    <priority>{priority}</priority>\n  </url>')

    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(sorted(urls)) + '\n</urlset>'
    with open(os.path.join(root_dir, 'sitemap.xml'), 'w') as f:
        f.write(xml)
    print(f"  Created: sitemap.xml ({len(urls)} URLs)")
