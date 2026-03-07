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


def generate_breadcrumb_jsonld(breadcrumbs):
    """Generate JSON-LD structured data for a breadcrumb trail.

    Args:
        breadcrumbs: List of (label, href) tuples.

    Returns:
        JSON string of BreadcrumbList schema.
    """
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL}]
    for i, (label, href) in enumerate(breadcrumbs):
        item = {"@type": "ListItem", "position": i + 2, "name": label}
        if href:
            item["item"] = f"{SITE_URL}/{href}"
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
                  geo_meta=None,
                  cta_title="Ready for Near-Zero Touch Enterprise Operations?",
                  cta_desc="See how BCS \u2014 the World's First Agentic System Integrator \u2014 delivers autonomous operations through Symphony, DQView, and Anugal.",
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

    # --- Open Graph tags ---
    og_html = f'''
  <meta property="og:title" content="{title} | Business Core Solutions">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="{og_type}">'''
    if canonical_path:
        og_html += f'\n  <meta property="og:url" content="{SITE_URL}/{canonical_path}">'
    if og_image:
        og_html += f'\n  <meta property="og:image" content="{og_image}">'
    og_html += f'\n  <meta property="og:site_name" content="Business Core Solutions">'

    # --- Twitter Card tags ---
    twitter_html = f'''
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title} | Business Core Solutions">
  <meta name="twitter:description" content="{description}">'''
    if og_image:
        twitter_html += f'\n  <meta name="twitter:image" content="{og_image}">'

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

    # --- JSON-LD structured data ---
    breadcrumb_ld = generate_breadcrumb_jsonld(breadcrumbs)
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
  <meta name="keywords" content="{keywords}">{canonical_html}{og_html}{twitter_html}{article_html}{geo_html}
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
      <ul class="nav-links">
        <li class="nav-item"><a href="{home_path}#solutions" class="nav-link">{lbl_solutions}</a></li>
        <li class="nav-item"><a href="{home_path}#platforms" class="nav-link">{lbl_platforms}</a></li>
        <li class="nav-item"><a href="{home_path}#services" class="nav-link">{lbl_services}</a></li>
        <li class="nav-item"><a href="{"../" * depth}insights/index.html" class="nav-link">{lbl_insights}</a></li>
        <li class="nav-item"><a href="{home_path}#about" class="nav-link">{lbl_about}</a></li>
      </ul>{lang_switcher}
      <a href="#" onclick="Calendly.initPopupWidget({{url:'https://calendly.com/symphonydemo/bcs'}});return false;" class="nav-cta">{lbl_book_demo}</a>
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
