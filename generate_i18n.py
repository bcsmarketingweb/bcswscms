#!/usr/bin/env python3
"""Generate German and Dutch website versions."""
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

from translations import t
from templates import page_template, l1_landing, write_page

LANGUAGES = ["de", "nl"]

SITE_URL = "https://www.businesscoresolutions.com"


# ---------------------------------------------------------------------------
# Homepage generation
# ---------------------------------------------------------------------------

def generate_homepage(lang):
    """Generate translated homepage HTML for the given language."""
    # depth from /de/ or /nl/ to root is 1
    css_path = "../css/style.css?v=3"
    logo_path = "../BCS Logo_White.png"
    home_path = "index.html"  # self-link within language folder
    en_home = "../index.html"

    # Language switcher
    lang_switcher = f'''
      <div class="lang-switcher">
        <a href="{en_home}" class="lang-link">EN</a>
        <a href="../de/index.html" class="lang-link{"" if lang != "de" else " active"}">DE</a>
        <a href="../nl/index.html" class="lang-link{"" if lang != "nl" else " active"}">NL</a>
      </div>'''

    # hreflang tags
    hreflang = f'''
  <link rel="alternate" hreflang="en" href="{SITE_URL}/">
  <link rel="alternate" hreflang="de" href="{SITE_URL}/de/">
  <link rel="alternate" hreflang="nl" href="{SITE_URL}/nl/">
  <link rel="alternate" hreflang="x-default" href="{SITE_URL}/">'''

    # Solution/service dropdown links (go up one level to root, then into solutions)
    sol_base = "../solutions"

    html = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">

  <!-- Primary SEO -->
  <title>Business Core Solutions | {t("hero_title_line1", lang)} {t("hero_title_line2", lang)}</title>
  <meta name="description" content="{t("hero_definition", lang)}">
  <meta name="keywords" content="Agentic System Integrator, Symphony, Anugal, deKorvai, SAP automation, enterprise transformation, Business Core Solutions">
  <meta name="author" content="Business Core Solutions">
  <meta name="robots" content="index, follow">
  <link rel="icon" type="image/png" href="../favicon.png">
  <link rel="canonical" href="{SITE_URL}/{lang}/">{hreflang}

  <!-- Open Graph -->
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Business Core Solutions">
  <meta property="og:title" content="Business Core Solutions | {t("hero_title_line1", lang)} {t("hero_title_line2", lang)}">
  <meta property="og:description" content="{t("hero_definition", lang)}">
  <meta property="og:url" content="{SITE_URL}/{lang}/">
  <meta property="og:image" content="{SITE_URL}/images/og-default.png">
  <meta property="og:locale" content="{"de_DE" if lang == "de" else "nl_NL"}">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="Business Core Solutions | {t("hero_title_line1", lang)} {t("hero_title_line2", lang)}">
  <meta name="twitter:description" content="{t("hero_definition", lang)}">
  <meta name="twitter:image" content="{SITE_URL}/images/og-default.png">

  <!-- Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">

  <link rel="stylesheet" href="{css_path}">
  <!-- Calendly popup widget -->
  <link href="https://assets.calendly.com/assets/external/widget.css" rel="stylesheet">
  <script src="https://assets.calendly.com/assets/external/widget.js" type="text/javascript" async></script>
</head>
<body>

  <!-- ============ NAVIGATION ============ -->
  <header class="nav-header" id="navbar">
    <nav class="nav-container">
      <a href="{home_path}" class="nav-logo" aria-label="Business Core Solutions Home">
        <img src="{logo_path}" alt="BCS" class="logo-img" style="height:32px;width:auto;">
        <span class="logo-text">Business Core Solutions</span>
      </a>

      <ul class="nav-links" id="navLinks">
        <li class="nav-item has-dropdown">
          <button class="nav-link" aria-expanded="false" aria-haspopup="true">{t("nav_platforms", lang)} <svg width="10" height="6" viewBox="0 0 10 6" fill="none"><path d="M1 1L5 5L9 1" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg></button>
          <div class="dropdown-menu">
            <a href="{en_home}#symphony" class="dropdown-item">
              <span class="dropdown-icon symphony-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M12 1v4M12 19v4M4.22 4.22l2.83 2.83M16.95 16.95l2.83 2.83M1 12h4M19 12h4M4.22 19.78l2.83-2.83M16.95 7.05l2.83-2.83"/></svg>
              </span>
              <div>
                <strong>Symphony</strong>
                <span>{t("dd_symphony_desc", lang)}</span>
              </div>
            </a>
            <a href="{en_home}#anugal" class="dropdown-item">
              <span class="dropdown-icon anugal-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
              </span>
              <div>
                <strong>Anugal</strong>
                <span>{t("dd_anugal_desc", lang)}</span>
              </div>
            </a>
            <a href="{en_home}#dekorvai" class="dropdown-item">
              <span class="dropdown-icon dekorvai-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 16V8a2 2 0 00-1-1.73l-7-4a2 2 0 00-2 0l-7 4A2 2 0 003 8v8a2 2 0 001 1.73l7 4a2 2 0 002 0l7-4A2 2 0 0021 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>
              </span>
              <div>
                <strong>deKorvai</strong>
                <span>{t("dd_dekorvai_desc", lang)}</span>
              </div>
            </a>
          </div>
        </li>
        <li class="nav-item has-dropdown">
          <button class="nav-link" aria-expanded="false" aria-haspopup="true">{t("nav_solutions", lang)} <svg width="10" height="6" viewBox="0 0 10 6" fill="none"><path d="M1 1L5 5L9 1" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg></button>
          <div class="dropdown-menu">
            <a href="{sol_base}/enterprise-transformation/index.html" class="dropdown-item">
              <div>
                <strong>{t("sol_et_title", lang)}</strong>
                <span>{t("dd_et_desc", lang)}</span>
              </div>
            </a>
            <a href="{sol_base}/customer-experience/index.html" class="dropdown-item">
              <div>
                <strong>{t("sol_cx_title", lang)}</strong>
                <span>{t("dd_cx_desc", lang)}</span>
              </div>
            </a>
            <a href="{sol_base}/enterprise-content/index.html" class="dropdown-item">
              <div>
                <strong>{t("sol_ec_title", lang)}</strong>
                <span>{t("dd_ec_desc", lang)}</span>
              </div>
            </a>
            <a href="{sol_base}/data-analytics/index.html" class="dropdown-item">
              <div>
                <strong>{t("sol_da_title", lang)}</strong>
                <span>{t("dd_da_desc", lang)}</span>
              </div>
            </a>
            <a href="{sol_base}/agentic-as-a-service/index.html" class="dropdown-item">
              <div>
                <strong>{t("sol_aas_title", lang)}</strong>
                <span>{t("dd_aas_desc", lang)}</span>
              </div>
            </a>
          </div>
        </li>
        <li class="nav-item"><a href="{en_home}#cases" class="nav-link">{t("nav_customers", lang)}</a></li>
        <li class="nav-item"><a href="../industries/index.html" class="nav-link">{t("nav_industries", lang)}</a></li>
        <li class="nav-item has-dropdown">
          <button class="nav-link" aria-expanded="false" aria-haspopup="true">{t("nav_services", lang)} <svg width="10" height="6" viewBox="0 0 10 6" fill="none"><path d="M1 1L5 5L9 1" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg></button>
          <div class="dropdown-menu">
            <a href="{sol_base}/sap-services/index.html" class="dropdown-item">
              <div>
                <strong>{t("svc_sap_title", lang)}</strong>
                <span>{t("dd_sap_desc", lang)}</span>
              </div>
            </a>
            <a href="{sol_base}/salesforce-services/index.html" class="dropdown-item">
              <div>
                <strong>{t("svc_sf_title", lang)}</strong>
                <span>{t("dd_sf_desc", lang)}</span>
              </div>
            </a>
            <a href="{sol_base}/opentext-services/index.html" class="dropdown-item">
              <div>
                <strong>{t("svc_ot_title", lang)}</strong>
                <span>{t("dd_ot_desc", lang)}</span>
              </div>
            </a>
            <a href="{sol_base}/cloud-infrastructure/index.html" class="dropdown-item">
              <div>
                <strong>{t("svc_cloud_title", lang)}</strong>
                <span>{t("dd_cloud_desc", lang)}</span>
              </div>
            </a>
            <a href="{sol_base}/data-practice/index.html" class="dropdown-item">
              <div>
                <strong>{t("svc_dp_title", lang)}</strong>
                <span>{t("dd_dp_desc", lang)}</span>
              </div>
            </a>
          </div>
        </li>
        <li class="nav-item"><a href="../insights/index.html" class="nav-link">{t("nav_insights", lang)}</a></li>
        <li class="nav-item"><a href="#about" class="nav-link">{t("nav_about", lang)}</a></li>
      </ul>

      <div class="nav-actions">{lang_switcher}
        <a href="#" onclick="Calendly.initPopupWidget({{url:'https://calendly.com/symphonydemo/bcs'}});return false;" class="btn btn-primary nav-cta">{t("nav_book_demo", lang)}</a>
        <button class="mobile-menu-btn" id="mobileMenuBtn" aria-label="Toggle menu" aria-expanded="false">
          <span></span><span></span><span></span>
        </button>
      </div>
    </nav>
  </header>

  <main>
    <!-- ============ HERO ============ -->
    <section class="hero" id="hero">
      <div class="hero-bg">
        <div class="hero-gradient-1"></div>
        <div class="hero-gradient-2"></div>
        <div class="hero-grid"></div>
      </div>
      <div class="container hero-content">
        <div class="hero-badge fade-up">
          <span class="badge-dot"></span>
          {t("hero_badge", lang)}
        </div>
        <h1 class="hero-title fade-up">
          {t("hero_title_line1", lang)}<br>
          <span class="gradient-text">{t("hero_title_line2", lang)}</span>
        </h1>
        <p class="hero-subtitle fade-up">
          {t("hero_subtitle_line1", lang)}<br>
          <strong>{t("hero_subtitle_line2", lang)}</strong>
        </p>
        <p class="hero-definition fade-up">{t("hero_definition", lang)}</p>
        <div class="hero-ctas fade-up">
          <a href="#" onclick="Calendly.initPopupWidget({{url:'https://calendly.com/symphonydemo/bcs'}});return false;" class="btn btn-primary btn-lg">
            {t("hero_btn_demo", lang)}
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
          </a>
          <a href="#platforms" class="btn btn-outline btn-lg">
            {t("hero_btn_explore", lang)}
          </a>
        </div>
        <div class="hero-proof fade-up">
          <div class="proof-pill">
            <span class="proof-icon"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 00-3-3.87"/><path d="M16 3.13a4 4 0 010 7.75"/></svg></span>
            <span class="proof-value">480+</span>
            <span class="proof-label">{t("hero_proof_people", lang)}</span>
          </div>
          <div class="proof-pill">
            <span class="proof-icon"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 11-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg></span>
            <span class="proof-value">60+</span>
            <span class="proof-label">{t("hero_proof_clients", lang)}</span>
          </div>
          <div class="proof-pill">
            <span class="proof-icon"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M12 1v4M12 19v4M4.22 4.22l2.83 2.83M16.95 16.95l2.83 2.83M1 12h4M19 12h4M4.22 19.78l2.83-2.83M16.95 7.05l2.83-2.83"/></svg></span>
            <span class="proof-value">1,350+</span>
            <span class="proof-label">{t("hero_proof_systems", lang)}</span>
          </div>
          <div class="proof-pill">
            <span class="proof-icon"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg></span>
            <span class="proof-value">400+</span>
            <span class="proof-label">{t("hero_proof_usecases", lang)}</span>
          </div>
        </div>
      </div>
    </section>

    <!-- ============ CLIENT LOGOS ============ -->
    <section class="clients-section" aria-label="Trusted by leading enterprises">
      <div class="container">
        <p class="clients-headline fade-up">{t("clients_headline", lang)}</p>
        <div class="logo-marquee">
          <div class="logo-track row-1">
            <span class="client-logo">Procter &amp; Gamble</span>
            <span class="client-logo">Philips</span>
            <span class="client-logo">Heineken</span>
            <span class="client-logo">AB InBev</span>
            <span class="client-logo">MARS</span>
            <span class="client-logo">Google</span>
            <span class="client-logo">Air New Zealand</span>
            <!-- Duplicated for infinite scroll -->
            <span class="client-logo">Procter &amp; Gamble</span>
            <span class="client-logo">Philips</span>
            <span class="client-logo">Heineken</span>
            <span class="client-logo">AB InBev</span>
            <span class="client-logo">MARS</span>
            <span class="client-logo">Google</span>
            <span class="client-logo">Air New Zealand</span>
          </div>
        </div>
        <div class="logo-marquee">
          <div class="logo-track row-2">
            <span class="client-logo">Calvin Klein</span>
            <span class="client-logo">Tommy Hilfiger</span>
            <span class="client-logo">FrieslandCampina</span>
            <span class="client-logo">Olympus</span>
            <span class="client-logo">Evident</span>
            <span class="client-logo">Nationale Nederlanden</span>
            <span class="client-logo">Vorwerk</span>
            <!-- Duplicated for infinite scroll -->
            <span class="client-logo">Calvin Klein</span>
            <span class="client-logo">Tommy Hilfiger</span>
            <span class="client-logo">FrieslandCampina</span>
            <span class="client-logo">Olympus</span>
            <span class="client-logo">Evident</span>
            <span class="client-logo">Nationale Nederlanden</span>
            <span class="client-logo">Vorwerk</span>
          </div>
        </div>
      </div>
    </section>

    <!-- ============ CREDENTIALS & PARTNERSHIPS ============ -->
    <section class="credentials-section">
      <div class="container">
        <div class="credentials-grid fade-up">
          <div class="credential-group">
            <h4>{t("cred_sap_gold", lang)}</h4>
            <div class="credential-tags">
              <span>PE-Sell Partner</span>
              <span>Build Partner</span>
              <span>ALM Partner</span>
            </div>
          </div>
          <div class="credential-group">
            <h4>{t("cred_tech_partners", lang)}</h4>
            <div class="credential-tags">
              <span>Salesforce</span>
              <span>OpenText</span>
              <span>Microsoft</span>
              <span>ServiceNow</span>
              <span>Palo Alto</span>
              <span>AWS</span>
              <span>GCP</span>
            </div>
          </div>
          <div class="credential-group">
            <h4>{t("cred_certifications", lang)}</h4>
            <div class="credential-tags">
              <span>SAP Certified Solutions</span>
              <span>ISO 9001</span>
              <span>ISO 27001</span>
              <span>SOC 2 Compliant</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ============ THE CxO'S CHALLENGE ============ -->
    <section class="cio-story-section" id="cxo-story">
      <div class="container">
        <span class="section-tag fade-up">{t("cxo_tag", lang)}</span>
        <h2 class="section-title fade-up">{t("cxo_title", lang)} <span class="gradient-text">{t("cxo_title_gradient", lang)}</span></h2>
        <div class="story-narrative fade-up">
          <div class="story-chapter">
            <div class="chapter-number">01</div>
            <div class="chapter-content">
              <h3>{t("cxo_ch1_title", lang)}</h3>
              <p>{t("cxo_ch1_text", lang)}</p>
            </div>
          </div>
          <div class="story-chapter">
            <div class="chapter-number">02</div>
            <div class="chapter-content">
              <h3>{t("cxo_ch2_title", lang)}</h3>
              <p>{t("cxo_ch2_text", lang)}</p>
            </div>
          </div>
          <div class="story-chapter active">
            <div class="chapter-number">03</div>
            <div class="chapter-content">
              <h3>{t("cxo_ch3_title", lang)}</h3>
              <p>{t("cxo_ch3_text", lang)}</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ============ THREE PILLARS POSITIONING ============ -->
    <section class="positioning-section" id="positioning">
      <div class="container">
        <span class="section-tag fade-up">{t("pillars_tag", lang)}</span>
        <h2 class="section-title fade-up" style="text-align:center">{t("pillars_title", lang)} <span class="gradient-text">{t("pillars_title_gradient", lang)}</span></h2>
        <p class="section-subtitle fade-up" style="text-align:center;margin-left:auto;margin-right:auto">{t("pillars_subtitle", lang)}</p>

        <div class="three-pillars fade-up">
          <div class="pillar-card">
            <div class="pillar-card-icon">
              <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M14.7 6.3a1 1 0 000 1.4l1.6 1.6a1 1 0 001.4 0l3.77-3.77a6 6 0 01-7.94 7.94l-6.91 6.91a2.12 2.12 0 01-3-3l6.91-6.91a6 6 0 017.94-7.94l-3.76 3.76z"/></svg>
            </div>
            <h3>{t("pillar1_title", lang)}</h3>
            <p>{t("pillar1_text", lang)}</p>
            <div class="pillar-card-tags">
              <span>SAP AMS</span><span>Salesforce</span><span>S/4HANA</span><span>OpenText</span>
            </div>
          </div>
          <div class="pillar-card accent-card">
            <div class="pillar-card-icon">
              <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="3"/><path d="M12 1v4M12 19v4M4.22 4.22l2.83 2.83M16.95 16.95l2.83 2.83M1 12h4M19 12h4M4.22 19.78l2.83-2.83M16.95 7.05l2.83-2.83"/></svg>
            </div>
            <h3>{t("pillar2_title", lang)}</h3>
            <p>{t("pillar2_text", lang)}</p>
            <div class="pillar-card-tags">
              <span>Symphony</span><span>Anugal</span><span>deKorvai</span><span>400+ Use Cases</span>
            </div>
          </div>
          <div class="pillar-card">
            <div class="pillar-card-icon">
              <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z"/><path d="M8 10h.01M12 10h.01M16 10h.01"/></svg>
            </div>
            <h3>{t("pillar3_title", lang)}</h3>
            <p>{t("pillar3_text", lang)}</p>
            <div class="pillar-card-tags">
              <span>Maestro AI</span><span>Agentic isAI</span><span>Ambient AI</span><span>Tri-Modal</span>
            </div>
          </div>
        </div>

        <div class="convergence-message fade-up">
          <p>{t("convergence_text", lang)}</p>
        </div>
      </div>
    </section>

    <!-- ============ VISION ============ -->
    <section class="vision-section" id="vision">
      <div class="container">
        <div class="vision-content fade-up">
          <span class="section-tag">{t("vision_tag", lang)}</span>
          <h2 class="section-title">{t("vision_title", lang)} <span class="gradient-text">{t("vision_title_gradient", lang)}</span></h2>
          <p class="vision-text">{t("vision_text", lang)}</p>
        </div>
        <div class="vision-cards">
          <div class="vision-card fade-up">
            <div class="vision-card-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="3" width="20" height="14" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/></svg>
            </div>
            <h3>{t("vision_card1_title", lang)}</h3>
            <p>{t("vision_card1_text", lang)}</p>
          </div>
          <div class="vision-card accent fade-up">
            <div class="vision-card-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z"/></svg>
            </div>
            <h3>{t("vision_card2_title", lang)}</h3>
            <p>{t("vision_card2_text", lang)}</p>
          </div>
          <div class="vision-card fade-up">
            <div class="vision-card-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>
            </div>
            <h3>{t("vision_card3_title", lang)}</h3>
            <p>{t("vision_card3_text", lang)}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- ============ PLATFORMS ============ -->
    <section class="platforms-section" id="platforms">
      <div class="container">
        <span class="section-tag fade-up">{t("platforms_tag", lang)}</span>
        <h2 class="section-title fade-up">{t("platforms_title", lang)} <span class="gradient-text">{t("platforms_title_gradient", lang)}</span></h2>
        <p class="section-subtitle fade-up">{t("platforms_subtitle", lang)}</p>

        <div class="bento-grid">
          <!-- Symphony - Large Card -->
          <article class="bento-card bento-large symphony-card fade-up" id="symphony">
            <div class="bento-card-header">
              <div class="platform-badge symphony-badge">
                <img src="../Symphony_White.png" alt="Symphony" class="platform-logo" style="height:36px;width:auto;">
                Symphony
              </div>
              <span class="gartner-badge-small">4.7/5 Gartner</span>
            </div>
            <h3 class="bento-title">{t("symphony_title", lang)}</h3>
            <p class="bento-desc">{t("symphony_desc", lang)}</p>
            <div class="bento-metrics">
              <div class="metric">
                <span class="metric-value">85%</span>
                <span class="metric-label">{"Aufwandsreduzierung" if lang == "de" else "Inspanningsreductie" if lang == "nl" else "Effort Reduction"}</span>
              </div>
              <div class="metric">
                <span class="metric-value">10x</span>
                <span class="metric-label">{"Schnellerer Betrieb" if lang == "de" else "Snellere operations" if lang == "nl" else "Faster Operations"}</span>
              </div>
              <div class="metric">
                <span class="metric-value">Zero-Touch</span>
                <span class="metric-label">Operations</span>
              </div>
              <div class="metric">
                <span class="metric-value">100%</span>
                <span class="metric-label">{"Verfügbarkeit & Compliance" if lang == "de" else "Uptime & Compliance"}</span>
              </div>
            </div>
            <div class="symphony-pillars">
              <div class="pillar">
                <strong>Orchestration Engine</strong>
                <span>{"Systemübergreifende Workflow-Koordination" if lang == "de" else "Cross-systeem workflowcoördinatie" if lang == "nl" else "Cross-system workflow coordination"}</span>
              </div>
              <div class="pillar">
                <strong>Batch Operations</strong>
                <span>{"SAP, Salesforce, Dynamics & beliebige Anwendungsjobs" if lang == "de" else "SAP, Salesforce, Dynamics & elke applicatie" if lang == "nl" else "SAP, Salesforce, Dynamics & any application jobs"}</span>
              </div>
              <div class="pillar">
                <strong>Agent Runtime</strong>
                <span>Maestro, Agentic isAI, Ambient AI</span>
              </div>
              <div class="pillar">
                <strong>Integration Layer</strong>
                <span>{"Beliebige Anwendungen, Cloud, DB & OS" if lang == "de" else "Elke applicatie, cloud, DB & OS" if lang == "nl" else "Any application, cloud, DB & OS connectors"}</span>
              </div>
              <div class="pillar">
                <strong>Observability</strong>
                <span>{"Echtzeit-Monitoring & Alerting" if lang == "de" else "Real-time monitoring & alerting"}</span>
              </div>
              <div class="pillar">
                <strong>Governance</strong>
                <span>{"Audit-Trails, Compliance, Kontrollen" if lang == "de" else "Audit trails, compliance, controles" if lang == "nl" else "Audit trails, compliance, controls"}</span>
              </div>
            </div>
            <div class="bento-glow symphony-glow"></div>
          </article>

          <!-- Anugal Card -->
          <article class="bento-card bento-medium anugal-card fade-up" id="anugal">
            <div class="bento-card-header">
              <div class="platform-badge anugal-badge">
                <img src="../Anugal logo - White.png" alt="Anugal" class="platform-logo" style="height:34px;width:auto;">
                Anugal
              </div>
            </div>
            <h3 class="bento-title">{t("anugal_title", lang)}</h3>
            <p class="bento-desc">{t("anugal_desc", lang)}</p>
            <div class="bento-metrics">
              <div class="metric">
                <span class="metric-value">3x</span>
                <span class="metric-label">{"Schnellere Bereitstellung" if lang == "de" else "Snellere provisioning" if lang == "nl" else "Faster Provisioning"}</span>
              </div>
              <div class="metric">
                <span class="metric-value">60-80%</span>
                <span class="metric-label">{"OpEx-Reduktion" if lang == "de" else "OpEx-reductie" if lang == "nl" else "OpEx Reduction"}</span>
              </div>
            </div>
            <div class="bento-features">
              <span class="feature-tag">User Lifecycle</span>
              <span class="feature-tag">SoD Risk Library</span>
              <span class="feature-tag">AI Co-Pilot</span>
              <span class="feature-tag">No-Code Studio</span>
            </div>
            <div class="bento-glow anugal-glow"></div>
          </article>

          <!-- deKorvai Card -->
          <article class="bento-card bento-medium dekorvai-card fade-up" id="dekorvai">
            <div class="bento-card-header">
              <div class="platform-badge dekorvai-badge">
                <img src="../dekorvai.png" alt="deKorvai" class="platform-logo" style="height:34px;width:auto;">
                deKorvai
              </div>
            </div>
            <h3 class="bento-title">{t("dekorvai_title", lang)}</h3>
            <p class="bento-desc">{t("dekorvai_desc", lang)}</p>
            <div class="bento-metrics">
              <div class="metric">
                <span class="metric-value">50%</span>
                <span class="metric-label">{"Migrationsoptimierung" if lang == "de" else "Migratie-optimalisatie" if lang == "nl" else "Migration Optimized"}</span>
              </div>
              <div class="metric">
                <span class="metric-value">3x</span>
                <span class="metric-label">{"Schnellere Lösung" if lang == "de" else "Snellere oplossing" if lang == "nl" else "Faster Resolution"}</span>
              </div>
              <div class="metric">
                <span class="metric-value">70%</span>
                <span class="metric-label">{"Weniger Datenfehler" if lang == "de" else "Minder datafouten" if lang == "nl" else "Fewer Data Errors"}</span>
              </div>
              <div class="metric">
                <span class="metric-value">100%</span>
                <span class="metric-label">Audit Ready</span>
              </div>
            </div>
            <div class="bento-features">
              <span class="feature-tag">Auto Profiling</span>
              <span class="feature-tag">Rule Packs</span>
              <span class="feature-tag">PII Masking</span>
              <span class="feature-tag">Data Scrambling</span>
              <span class="feature-tag">ETL Pipeline</span>
              <span class="feature-tag">Real-Time Scorecards</span>
            </div>
            <a href="https://www.dekorvai.com" target="_blank" rel="noopener" class="btn btn-outline" style="margin-top:1.5rem;">{"Mehr über deKorvai erfahren" if lang == "de" else "Meer over deKorvai" if lang == "nl" else "Learn More about deKorvai"} <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg></a>
            <div class="bento-glow dekorvai-glow"></div>
          </article>
        </div>
      </div>
    </section>

    <!-- ============ SERVICES ============ -->
    <section class="services-section" id="services">
      <div class="container">
        <span class="section-tag fade-up">{t("services_tag", lang)}</span>
        <h2 class="section-title fade-up">{t("services_title", lang)} <span class="gradient-text">{t("services_title_gradient", lang)}</span></h2>

        <div class="services-grid">
          <div class="service-card fade-up">
            <div class="service-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 014 10 15.3 15.3 0 01-4 10 15.3 15.3 0 01-4-10 15.3 15.3 0 014-10z"/></svg>
            </div>
            <h3><a href="{sol_base}/enterprise-transformation/index.html" style="color:inherit;text-decoration:none;">{t("sol_et_title", lang)}</a></h3>
            <p>{t("sol_et_subtitle", lang)[:150]}</p>
          </div>

          <div class="service-card fade-up">
            <div class="service-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 00-3-3.87"/><path d="M16 3.13a4 4 0 010 7.75"/></svg>
            </div>
            <h3><a href="{sol_base}/customer-experience/index.html" style="color:inherit;text-decoration:none;">{t("sol_cx_title", lang)}</a></h3>
            <p>{t("sol_cx_subtitle", lang)[:150]}</p>
          </div>

          <div class="service-card fade-up">
            <div class="service-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>
            </div>
            <h3><a href="{sol_base}/enterprise-content/index.html" style="color:inherit;text-decoration:none;">{t("sol_ec_title", lang)}</a></h3>
            <p>{t("sol_ec_subtitle", lang)[:150]}</p>
          </div>

          <div class="service-card fade-up">
            <div class="service-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/></svg>
            </div>
            <h3><a href="{sol_base}/data-analytics/index.html" style="color:inherit;text-decoration:none;">{t("sol_da_title", lang)}</a></h3>
            <p>{t("sol_da_subtitle", lang)[:150]}</p>
          </div>

          <div class="service-card fade-up">
            <div class="service-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="3"/><path d="M12 1v4M12 19v4M4.22 4.22l2.83 2.83M16.95 16.95l2.83 2.83M1 12h4M19 12h4M4.22 19.78l2.83-2.83M16.95 7.05l2.83-2.83"/></svg>
            </div>
            <h3><a href="{sol_base}/agentic-as-a-service/index.html" style="color:inherit;text-decoration:none;">{t("sol_aas_title", lang)}</a></h3>
            <p>{t("sol_aas_subtitle", lang)[:150]}</p>
          </div>

          <div class="service-card fade-up">
            <div class="service-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
            </div>
            <h3><a href="{sol_base}/sap-services/index.html" style="color:inherit;text-decoration:none;">{t("svc_sap_title", lang)}</a></h3>
            <p>{t("svc_sap_subtitle", lang)[:150]}</p>
          </div>

          <div class="service-card fade-up">
            <div class="service-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
            </div>
            <h3><a href="{sol_base}/salesforce-services/index.html" style="color:inherit;text-decoration:none;">{t("svc_sf_title", lang)}</a></h3>
            <p>{t("svc_sf_subtitle", lang)[:150]}</p>
          </div>

          <div class="service-card fade-up">
            <div class="service-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 01-2 2H5a2 2 0 01-2-2V5a2 2 0 012-2h11"/></svg>
            </div>
            <h3><a href="{sol_base}/opentext-services/index.html" style="color:inherit;text-decoration:none;">{t("svc_ot_title", lang)}</a></h3>
            <p>{t("svc_ot_subtitle", lang)[:150]}</p>
          </div>

          <div class="service-card fade-up">
            <div class="service-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>
            </div>
            <h3><a href="{sol_base}/cloud-infrastructure/index.html" style="color:inherit;text-decoration:none;">{t("svc_cloud_title", lang)}</a></h3>
            <p>{t("svc_cloud_subtitle", lang)[:150]}</p>
          </div>

          <div class="service-card fade-up">
            <div class="service-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5"/><path d="M2 12l10 5 10-5"/></svg>
            </div>
            <h3><a href="{sol_base}/data-practice/index.html" style="color:inherit;text-decoration:none;">{t("svc_dp_title", lang)}</a></h3>
            <p>{t("svc_dp_subtitle", lang)[:150]}</p>
          </div>

          <div class="service-card fade-up">
            <div class="service-icon">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>
            </div>
            <h3>{t("svc_ams_title", lang)}</h3>
            <p>{t("svc_ams_desc", lang)}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- ============ ABOUT ============ -->
    <section class="about-section" id="about">
      <div class="container">
        <div class="about-grid">
          <div class="about-content fade-up">
            <span class="section-tag">{t("about_tag", lang)}</span>
            <h2 class="section-title">{t("about_title", lang)} <span class="gradient-text">{t("about_title_gradient", lang)}</span></h2>
            <p>{t("about_text1", lang)}</p>
            <p>{t("about_text2", lang)}</p>
            <div class="about-highlights">
              <div class="highlight">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
                {t("about_sap_partner", lang)}
              </div>
              <a href="/gptw/" class="highlight" style="color: inherit; text-decoration: none; cursor: pointer;">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 11-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
                {t("about_gptw", lang)} <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="opacity:0.6;vertical-align:middle;margin-left:4px;"><path d="M7 17l9.2-9.2M17 17V7H7"/></svg>
              </a>
              <div class="highlight">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 014 10 15.3 15.3 0 01-4 10 15.3 15.3 0 01-4-10 15.3 15.3 0 014-10z"/></svg>
                {t("about_global", lang)}
              </div>
            </div>
          </div>
          <div class="about-locations fade-up">
            <h3>{t("about_offices_title", lang)}</h3>
            <div class="location-cards">
              <div class="location">
                <span class="location-flag" aria-label="US flag">&#x1F1FA;&#x1F1F8;</span>
                <div>
                  <strong>United States</strong>
                  <span>Myrtle Beach, SC</span>
                </div>
              </div>
              <div class="location">
                <span class="location-flag" aria-label="Netherlands flag">&#x1F1F3;&#x1F1F1;</span>
                <div>
                  <strong>Netherlands</strong>
                  <span>Almere (HQ Europe)</span>
                </div>
              </div>
              <div class="location">
                <span class="location-flag" aria-label="UK flag">&#x1F1EC;&#x1F1E7;</span>
                <div>
                  <strong>United Kingdom</strong>
                  <span>Leicester</span>
                </div>
              </div>
              <div class="location">
                <span class="location-flag" aria-label="India flag">&#x1F1EE;&#x1F1F3;</span>
                <div>
                  <strong>India</strong>
                  <span>Chennai</span>
                </div>
              </div>
              <div class="location">
                <span class="location-flag" aria-label="Germany flag">&#x1F1E9;&#x1F1EA;</span>
                <div>
                  <strong>Germany</strong>
                  <span>Walldorf</span>
                </div>
              </div>
              <div class="location">
                <span class="location-flag" aria-label="Australia flag">&#x1F1E6;&#x1F1FA;</span>
                <div>
                  <strong>Australia</strong>
                  <span>Blacktown, NSW</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ============ SOCIAL RESPONSIBILITY ============ -->
    <section class="responsibility-section">
      <div class="container">
        <span class="section-tag fade-up">{t("resp_tag", lang)}</span>
        <h2 class="section-title fade-up" style="text-align:center">{t("resp_title", lang)} <span class="gradient-text">{t("resp_title_gradient", lang)}</span></h2>
        <p class="section-subtitle fade-up" style="text-align:center;margin-left:auto;margin-right:auto">{t("resp_subtitle", lang)}</p>

        <div class="responsibility-grid fade-up">
          <div class="resp-card">
            <div class="resp-icon">
              <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 00-3-3.87"/><path d="M16 3.13a4 4 0 010 7.75"/></svg>
            </div>
            <h3>{t("resp_inclusive_title", lang)}</h3>
            <p>{t("resp_inclusive_text", lang)}</p>
          </div>
          <div class="resp-card">
            <div class="resp-icon">
              <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>
            </div>
            <h3>{t("resp_academy_title", lang)}</h3>
            <p>{t("resp_academy_text", lang)}</p>
          </div>
          <div class="resp-card">
            <div class="resp-icon">
              <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>
            </div>
            <h3>{t("resp_school_title", lang)}</h3>
            <p>{t("resp_school_text", lang)}</p>
          </div>
          <div class="resp-card">
            <div class="resp-icon">
              <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 2.69l5.66 5.66a8 8 0 11-11.31 0z"/></svg>
            </div>
            <h3>{t("resp_water_title", lang)}</h3>
            <p>{t("resp_water_text", lang)}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- ============ FOUNDER VISION ============ -->
    <section class="vision-founder-section">
      <div class="container">
        <div class="founder-vision fade-up">
          <span class="section-tag">{t("founder_tag", lang)}</span>
          <blockquote>
            {t("founder_quote", lang)}
          </blockquote>
          <div class="founder-attribution">
            <strong>{t("founder_name", lang)}</strong>
            <span>{t("founder_role", lang)}</span>
          </div>
        </div>
      </div>
    </section>

    <!-- ============ CONTACT / CTA ============ -->
    <section class="cta-section" id="contact">
      <div class="container">
        <div class="cta-content fade-up">
          <h2 class="cta-title">{t("cta_title", lang)} <span class="gradient-text">{t("cta_title_gradient", lang)}</span></h2>
          <p class="cta-subtitle">{t("cta_subtitle", lang)}</p>
          <div class="cta-buttons">
            <a href="#" onclick="Calendly.initPopupWidget({{url:'https://calendly.com/symphonydemo/bcs'}});return false;" class="btn btn-primary btn-lg">
              {t("cta_btn_demo", lang)}
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
            </a>
            <a href="tel:+18432524867" class="btn btn-outline btn-lg">
              {t("cta_call", lang)}: +1 (843) 252-4867
            </a>
          </div>
          <div class="cta-trust">
            <span>{t("cta_trust_sap", lang)}</span>
            <span class="trust-dot"></span>
            <span>{t("cta_trust_gartner", lang)}</span>
            <span class="trust-dot"></span>
            <a href="/gptw/" style="color: inherit; text-decoration: none;"><span>{t("cta_trust_gptw", lang)}</span></a>
          </div>
        </div>
      </div>
    </section>
  </main>

  <!-- ============ FOOTER ============ -->
  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <a href="{home_path}" class="nav-logo">
            <img src="{logo_path}" alt="BCS" class="logo-img" style="height:32px;width:auto;">
            <span class="logo-text">Business Core Solutions</span>
          </a>
          <p class="footer-tagline">{t("footer_tagline", lang)}</p>
          <div class="footer-social">
            <a href="https://www.linkedin.com/company/business-core-solutions/" aria-label="LinkedIn" target="_blank" rel="noopener noreferrer">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 01-2.063-2.065 2.064 2.064 0 112.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>
            </a>
          </div>
        </div>
      </div>
      <div class="footer-bottom">
        <p>{t("footer_rights", lang)}</p>
        <p>{t("footer_tagline", lang)}</p>
      </div>
    </div>
  </footer>

  <!-- Nav mobile toggle script (same as English site) -->
  <script>
  document.addEventListener('DOMContentLoaded', function() {{
    const mobileMenuBtn = document.getElementById('mobileMenuBtn');
    const navLinks = document.getElementById('navLinks');
    if (mobileMenuBtn && navLinks) {{
      mobileMenuBtn.addEventListener('click', function() {{
        navLinks.classList.toggle('active');
        this.classList.toggle('active');
        this.setAttribute('aria-expanded', navLinks.classList.contains('active'));
      }});
    }}
    // Dropdown toggles
    document.querySelectorAll('.has-dropdown > .nav-link').forEach(function(btn) {{
      btn.addEventListener('click', function(e) {{
        e.preventDefault();
        const parent = this.parentElement;
        parent.classList.toggle('open');
        this.setAttribute('aria-expanded', parent.classList.contains('open'));
      }});
    }});
    // Navbar scroll effect
    const navbar = document.getElementById('navbar');
    if (navbar) {{
      window.addEventListener('scroll', function() {{
        navbar.classList.toggle('scrolled', window.scrollY > 50);
      }});
    }}
  }});
  </script>
<script src="../js/main.js?v=3"></script>
</body>
</html>'''

    # Write the homepage
    out_path = f"{ROOT}/{lang}/index.html"
    write_page(out_path, html)
    print(f"  [+] {lang}/index.html")


# ---------------------------------------------------------------------------
# L1 Landing page generation
# ---------------------------------------------------------------------------

def generate_l1_pages(lang):
    """Generate translated L1 landing pages for the given language."""
    # depth for /{lang}/solutions/{category}/index.html = 3
    # Relative path from depth 3 back to root: ../../../
    root_prefix = "../../../"

    # -----------------------------------------------------------------------
    # 1. Enterprise Transformation
    # -----------------------------------------------------------------------
    et_children = [
        {"title": t("sol_et_child_1_title", lang), "href": f"{root_prefix}solutions/enterprise-transformation/sap-business-suite.html", "desc": t("sol_et_child_1_desc", lang)},
        {"title": t("sol_et_child_2_title", lang), "href": f"{root_prefix}solutions/enterprise-transformation/sap-analytics-cloud.html", "desc": t("sol_et_child_2_desc", lang)},
        {"title": t("sol_et_child_3_title", lang), "href": f"{root_prefix}solutions/enterprise-transformation/sap-joule.html", "desc": t("sol_et_child_3_desc", lang)},
        {"title": t("sol_et_child_4_title", lang), "href": f"{root_prefix}solutions/enterprise-transformation/sap-successfactors.html", "desc": t("sol_et_child_4_desc", lang)},
        {"title": t("sol_et_child_5_title", lang), "href": f"{root_prefix}solutions/enterprise-transformation/sap-grc.html", "desc": t("sol_et_child_5_desc", lang)},
        {"title": t("sol_et_child_6_title", lang), "href": f"{root_prefix}solutions/enterprise-transformation/sap-toolchain.html", "desc": t("sol_et_child_6_desc", lang)},
    ]
    content = l1_landing(t("sol_et_title", lang), t("sol_et_tag", lang), t("sol_et_subtitle", lang), t("sol_et_desc", lang), et_children, related_platforms=["Symphony", "deKorvai", "Anugal"], lang=lang)
    html = page_template(t("sol_et_title", lang), t("sol_et_subtitle", lang), "enterprise transformation", [(t("nav_solutions", lang), "../../index.html#solutions"), (t("sol_et_title", lang), None)], content, depth=3, lang=lang, canonical_path=f"{lang}/solutions/enterprise-transformation/index.html")
    write_page(f"{ROOT}/{lang}/solutions/enterprise-transformation/index.html", html)
    print(f"  [+] {lang}/solutions/enterprise-transformation/index.html")

    # -----------------------------------------------------------------------
    # 2. Customer Experience
    # -----------------------------------------------------------------------
    cx_children = [
        {"title": t("sol_cx_child_1_title", lang), "href": f"{root_prefix}solutions/customer-experience/salesforce-sales-cloud.html", "desc": t("sol_cx_child_1_desc", lang)},
        {"title": t("sol_cx_child_2_title", lang), "href": f"{root_prefix}solutions/customer-experience/salesforce-service-cloud.html", "desc": t("sol_cx_child_2_desc", lang)},
        {"title": t("sol_cx_child_3_title", lang), "href": f"{root_prefix}solutions/customer-experience/salesforce-marketing-cloud.html", "desc": t("sol_cx_child_3_desc", lang)},
        {"title": t("sol_cx_child_4_title", lang), "href": f"{root_prefix}solutions/customer-experience/salesforce-experience-cloud.html", "desc": t("sol_cx_child_4_desc", lang)},
        {"title": t("sol_cx_child_5_title", lang), "href": f"{root_prefix}solutions/customer-experience/salesforce-data-cloud.html", "desc": t("sol_cx_child_5_desc", lang)},
        {"title": t("sol_cx_child_6_title", lang), "href": f"{root_prefix}solutions/customer-experience/agentforce.html", "desc": t("sol_cx_child_6_desc", lang)},
        {"title": t("sol_cx_child_7_title", lang), "href": f"{root_prefix}solutions/customer-experience/salesforce-revenue-cloud.html", "desc": t("sol_cx_child_7_desc", lang)},
        {"title": t("sol_cx_child_8_title", lang), "href": f"{root_prefix}solutions/customer-experience/field-service-lightning.html", "desc": t("sol_cx_child_8_desc", lang)},
        {"title": t("sol_cx_child_9_title", lang), "href": f"{root_prefix}solutions/customer-experience/mulesoft-anypoint-platform.html", "desc": t("sol_cx_child_9_desc", lang)},
        {"title": t("sol_cx_child_10_title", lang), "href": f"{root_prefix}solutions/customer-experience/salesforce-appexchange.html", "desc": t("sol_cx_child_10_desc", lang)},
    ]
    content = l1_landing(t("sol_cx_title", lang), t("sol_et_tag", lang), t("sol_cx_subtitle", lang), t("sol_cx_desc", lang), cx_children, related_platforms=["Symphony", "deKorvai", "Anugal"], lang=lang)
    html = page_template(t("sol_cx_title", lang), t("sol_cx_subtitle", lang), "customer experience, salesforce", [(t("nav_solutions", lang), "../../index.html#solutions"), (t("sol_cx_title", lang), None)], content, depth=3, lang=lang, canonical_path=f"{lang}/solutions/customer-experience/index.html")
    write_page(f"{ROOT}/{lang}/solutions/customer-experience/index.html", html)
    print(f"  [+] {lang}/solutions/customer-experience/index.html")

    # -----------------------------------------------------------------------
    # 3. Enterprise Content
    # -----------------------------------------------------------------------
    ec_children = [
        {"title": t("sol_ec_child_1_title", lang), "href": f"{root_prefix}solutions/enterprise-content/opentext-extended-ecm.html", "desc": t("sol_ec_child_1_desc", lang)},
        {"title": t("sol_ec_child_2_title", lang), "href": f"{root_prefix}solutions/enterprise-content/opentext-core-archive.html", "desc": t("sol_ec_child_2_desc", lang)},
        {"title": t("sol_ec_child_3_title", lang), "href": f"{root_prefix}solutions/enterprise-content/opentext-info-archive.html", "desc": t("sol_ec_child_3_desc", lang)},
        {"title": t("sol_ec_child_4_title", lang), "href": f"{root_prefix}solutions/enterprise-content/opentext-capture.html", "desc": t("sol_ec_child_4_desc", lang)},
        {"title": t("sol_ec_child_5_title", lang), "href": f"{root_prefix}solutions/enterprise-content/opentext-process-automation.html", "desc": t("sol_ec_child_5_desc", lang)},
        {"title": t("sol_ec_child_6_title", lang), "href": f"{root_prefix}solutions/enterprise-content/opentext-digital-asset-management.html", "desc": t("sol_ec_child_6_desc", lang)},
        {"title": t("sol_ec_child_7_title", lang), "href": f"{root_prefix}solutions/enterprise-content/opentext-rightfax.html", "desc": t("sol_ec_child_7_desc", lang)},
        {"title": t("sol_ec_child_8_title", lang), "href": f"{root_prefix}solutions/enterprise-content/opentext-content-hub.html", "desc": t("sol_ec_child_8_desc", lang)},
        {"title": t("sol_ec_child_9_title", lang), "href": f"{root_prefix}solutions/enterprise-content/opentext-exstream.html", "desc": t("sol_ec_child_9_desc", lang)},
        {"title": t("sol_ec_child_10_title", lang), "href": f"{root_prefix}solutions/enterprise-content/opentext-documentum.html", "desc": t("sol_ec_child_10_desc", lang)},
    ]
    content = l1_landing(t("sol_ec_title", lang), t("sol_et_tag", lang), t("sol_ec_subtitle", lang), t("sol_ec_desc", lang), ec_children, related_platforms=["Symphony", "deKorvai", "Anugal"], lang=lang)
    html = page_template(t("sol_ec_title", lang), t("sol_ec_subtitle", lang), "enterprise content management, opentext", [(t("nav_solutions", lang), "../../index.html#solutions"), (t("sol_ec_title", lang), None)], content, depth=3, lang=lang, canonical_path=f"{lang}/solutions/enterprise-content/index.html")
    write_page(f"{ROOT}/{lang}/solutions/enterprise-content/index.html", html)
    print(f"  [+] {lang}/solutions/enterprise-content/index.html")

    # -----------------------------------------------------------------------
    # 4. Data & Analytics
    # -----------------------------------------------------------------------
    da_children = [
        {"title": t("sol_da_child_1_title", lang), "href": f"{root_prefix}solutions/data-analytics/sap-bw-4hana.html", "desc": t("sol_da_child_1_desc", lang)},
        {"title": t("sol_da_child_2_title", lang), "href": f"{root_prefix}solutions/data-analytics/sap-datasphere.html", "desc": t("sol_da_child_2_desc", lang)},
        {"title": t("sol_da_child_3_title", lang), "href": f"{root_prefix}solutions/data-analytics/sap-business-data-cloud.html", "desc": t("sol_da_child_3_desc", lang)},
        {"title": t("sol_da_child_4_title", lang), "href": f"{root_prefix}solutions/data-analytics/azure-data-platform.html", "desc": t("sol_da_child_4_desc", lang)},
        {"title": t("sol_da_child_5_title", lang), "href": f"{root_prefix}solutions/data-analytics/aws-data-platform.html", "desc": t("sol_da_child_5_desc", lang)},
        {"title": t("sol_da_child_6_title", lang), "href": f"{root_prefix}solutions/data-analytics/gcp-data-platform.html", "desc": t("sol_da_child_6_desc", lang)},
    ]
    content = l1_landing(t("sol_da_title", lang), t("sol_et_tag", lang), t("sol_da_subtitle", lang), t("sol_da_desc", lang), da_children, related_platforms=["Symphony", "deKorvai"], lang=lang)
    html = page_template(t("sol_da_title", lang), t("sol_da_subtitle", lang), "data analytics, SAP BW, datasphere", [(t("nav_solutions", lang), "../../index.html#solutions"), (t("sol_da_title", lang), None)], content, depth=3, lang=lang, canonical_path=f"{lang}/solutions/data-analytics/index.html")
    write_page(f"{ROOT}/{lang}/solutions/data-analytics/index.html", html)
    print(f"  [+] {lang}/solutions/data-analytics/index.html")

    # -----------------------------------------------------------------------
    # 5. Agentic As A Service
    # -----------------------------------------------------------------------
    aas_children = [
        {"title": t("sol_aas_child_1_title", lang), "href": f"{root_prefix}solutions/agentic-as-a-service/agentic-assessment-and-strategy.html", "desc": t("sol_aas_child_1_desc", lang)},
        {"title": t("sol_aas_child_2_title", lang), "href": f"{root_prefix}solutions/agentic-as-a-service/agent-design-and-development.html", "desc": t("sol_aas_child_2_desc", lang)},
        {"title": t("sol_aas_child_3_title", lang), "href": f"{root_prefix}solutions/agentic-as-a-service/orchestration-platform-deployment.html", "desc": t("sol_aas_child_3_desc", lang)},
        {"title": t("sol_aas_child_4_title", lang), "href": f"{root_prefix}solutions/agentic-as-a-service/agentic-integration-services.html", "desc": t("sol_aas_child_4_desc", lang)},
        {"title": t("sol_aas_child_5_title", lang), "href": f"{root_prefix}solutions/agentic-as-a-service/agentic-operations-and-monitoring.html", "desc": t("sol_aas_child_5_desc", lang)},
        {"title": t("sol_aas_child_6_title", lang), "href": f"{root_prefix}solutions/agentic-as-a-service/tri-modal-intelligence-enablement.html", "desc": t("sol_aas_child_6_desc", lang)},
    ]
    content = l1_landing(t("sol_aas_title", lang), t("sol_et_tag", lang), t("sol_aas_subtitle", lang), t("sol_aas_desc", lang), aas_children, related_platforms=["Symphony"], lang=lang)
    html = page_template(t("sol_aas_title", lang), t("sol_aas_subtitle", lang), "agentic ai, ai agents, autonomous operations", [(t("nav_solutions", lang), "../../index.html#solutions"), (t("sol_aas_title", lang), None)], content, depth=3, lang=lang, canonical_path=f"{lang}/solutions/agentic-as-a-service/index.html")
    write_page(f"{ROOT}/{lang}/solutions/agentic-as-a-service/index.html", html)
    print(f"  [+] {lang}/solutions/agentic-as-a-service/index.html")

    # -----------------------------------------------------------------------
    # 6. SAP Services
    # -----------------------------------------------------------------------
    sap_children = [
        {"title": t("svc_sap_child_1_title", lang), "href": f"{root_prefix}solutions/sap-services/sap-consulting.html", "desc": t("svc_sap_child_1_desc", lang)},
        {"title": t("svc_sap_child_2_title", lang), "href": f"{root_prefix}solutions/sap-services/sap-implementation.html", "desc": t("svc_sap_child_2_desc", lang)},
        {"title": t("svc_sap_child_3_title", lang), "href": f"{root_prefix}solutions/sap-services/sap-integration.html", "desc": t("svc_sap_child_3_desc", lang)},
        {"title": t("svc_sap_child_4_title", lang), "href": f"{root_prefix}solutions/sap-services/sap-s-4hana-migrations.html", "desc": t("svc_sap_child_4_desc", lang)},
        {"title": t("svc_sap_child_5_title", lang), "href": f"{root_prefix}solutions/sap-services/sap-rollout.html", "desc": t("svc_sap_child_5_desc", lang)},
        {"title": t("svc_sap_child_6_title", lang), "href": f"{root_prefix}solutions/sap-services/sap-licenses.html", "desc": t("svc_sap_child_6_desc", lang)},
        {"title": t("svc_sap_child_7_title", lang), "href": f"{root_prefix}solutions/sap-services/sap-fiori.html", "desc": t("svc_sap_child_7_desc", lang)},
        {"title": t("svc_sap_child_8_title", lang), "href": f"{root_prefix}solutions/sap-services/sap-change-management.html", "desc": t("svc_sap_child_8_desc", lang)},
        {"title": t("svc_sap_child_9_title", lang), "href": f"{root_prefix}solutions/sap-services/sap-functional-customization.html", "desc": t("svc_sap_child_9_desc", lang)},
        {"title": t("svc_sap_child_10_title", lang), "href": f"{root_prefix}solutions/sap-services/sap-technical-configuration.html", "desc": t("svc_sap_child_10_desc", lang)},
        {"title": t("svc_sap_child_11_title", lang), "href": f"{root_prefix}solutions/sap-services/sap-test-automation.html", "desc": t("svc_sap_child_11_desc", lang)},
        {"title": t("svc_sap_child_12_title", lang), "href": f"{root_prefix}solutions/sap-services/sap-functional-process-automation.html", "desc": t("svc_sap_child_12_desc", lang)},
        {"title": t("svc_sap_child_13_title", lang), "href": f"{root_prefix}solutions/sap-services/sap-managed-services.html", "desc": t("svc_sap_child_13_desc", lang)},
    ]
    content = l1_landing(t("svc_sap_title", lang), t("nav_services", lang), t("svc_sap_subtitle", lang), t("svc_sap_desc", lang), sap_children, related_platforms=["Symphony", "deKorvai", "Anugal"], lang=lang)
    html = page_template(t("svc_sap_title", lang), t("svc_sap_subtitle", lang), "SAP services, SAP consulting, SAP implementation", [(t("nav_services", lang), "../../index.html#services"), (t("svc_sap_title", lang), None)], content, depth=3, lang=lang, canonical_path=f"{lang}/solutions/sap-services/index.html")
    write_page(f"{ROOT}/{lang}/solutions/sap-services/index.html", html)
    print(f"  [+] {lang}/solutions/sap-services/index.html")

    # -----------------------------------------------------------------------
    # 7. Salesforce Services
    # -----------------------------------------------------------------------
    sf_children = [
        {"title": t("svc_sf_child_1_title", lang), "href": f"{root_prefix}solutions/salesforce-services/salesforce-consulting.html", "desc": t("svc_sf_child_1_desc", lang)},
        {"title": t("svc_sf_child_2_title", lang), "href": f"{root_prefix}solutions/salesforce-services/salesforce-development.html", "desc": t("svc_sf_child_2_desc", lang)},
        {"title": t("svc_sf_child_3_title", lang), "href": f"{root_prefix}solutions/salesforce-services/salesforce-implementation.html", "desc": t("svc_sf_child_3_desc", lang)},
        {"title": t("svc_sf_child_4_title", lang), "href": f"{root_prefix}solutions/salesforce-services/salesforce-integration.html", "desc": t("svc_sf_child_4_desc", lang)},
        {"title": t("svc_sf_child_5_title", lang), "href": f"{root_prefix}solutions/salesforce-services/salesforce-data-cloud-services.html", "desc": t("svc_sf_child_5_desc", lang)},
        {"title": t("svc_sf_child_6_title", lang), "href": f"{root_prefix}solutions/salesforce-services/salesforce-managed-services.html", "desc": t("svc_sf_child_6_desc", lang)},
        {"title": t("svc_sf_child_7_title", lang), "href": f"{root_prefix}solutions/salesforce-services/adoption-and-change-enablement.html", "desc": t("svc_sf_child_7_desc", lang)},
        {"title": t("svc_sf_child_8_title", lang), "href": f"{root_prefix}solutions/salesforce-services/salesforce-reseller-licensing.html", "desc": t("svc_sf_child_8_desc", lang)},
        {"title": t("svc_sf_child_9_title", lang), "href": f"{root_prefix}solutions/salesforce-services/agentforce-services.html", "desc": t("svc_sf_child_9_desc", lang)},
    ]
    content = l1_landing(t("svc_sf_title", lang), t("nav_services", lang), t("svc_sf_subtitle", lang), t("svc_sf_desc", lang), sf_children, related_platforms=["Symphony", "deKorvai", "Anugal"], lang=lang)
    html = page_template(t("svc_sf_title", lang), t("svc_sf_subtitle", lang), "Salesforce services, CRM, Salesforce consulting", [(t("nav_services", lang), "../../index.html#services"), (t("svc_sf_title", lang), None)], content, depth=3, lang=lang, canonical_path=f"{lang}/solutions/salesforce-services/index.html")
    write_page(f"{ROOT}/{lang}/solutions/salesforce-services/index.html", html)
    print(f"  [+] {lang}/solutions/salesforce-services/index.html")

    # -----------------------------------------------------------------------
    # 8. OpenText Services
    # -----------------------------------------------------------------------
    ot_children = [
        {"title": t("svc_ot_child_1_title", lang), "href": f"{root_prefix}solutions/opentext-services/opentext-consulting-and-advisory.html", "desc": t("svc_ot_child_1_desc", lang)},
        {"title": t("svc_ot_child_2_title", lang), "href": f"{root_prefix}solutions/opentext-services/opentext-implementation-and-migration.html", "desc": t("svc_ot_child_2_desc", lang)},
        {"title": t("svc_ot_child_3_title", lang), "href": f"{root_prefix}solutions/opentext-services/opentext-integration-and-automation.html", "desc": t("svc_ot_child_3_desc", lang)},
        {"title": t("svc_ot_child_4_title", lang), "href": f"{root_prefix}solutions/opentext-services/opentext-managed-services-and-support.html", "desc": t("svc_ot_child_4_desc", lang)},
        {"title": t("svc_ot_child_5_title", lang), "href": f"{root_prefix}solutions/opentext-services/opentext-training-and-hypercare.html", "desc": t("svc_ot_child_5_desc", lang)},
    ]
    content = l1_landing(t("svc_ot_title", lang), t("nav_services", lang), t("svc_ot_subtitle", lang), t("svc_ot_desc", lang), ot_children, related_platforms=["Symphony", "deKorvai", "Anugal"], lang=lang)
    html = page_template(t("svc_ot_title", lang), t("svc_ot_subtitle", lang), "OpenText services, ECM, document management", [(t("nav_services", lang), "../../index.html#services"), (t("svc_ot_title", lang), None)], content, depth=3, lang=lang, canonical_path=f"{lang}/solutions/opentext-services/index.html")
    write_page(f"{ROOT}/{lang}/solutions/opentext-services/index.html", html)
    print(f"  [+] {lang}/solutions/opentext-services/index.html")

    # -----------------------------------------------------------------------
    # 9. Cloud & Infrastructure
    # -----------------------------------------------------------------------
    cloud_children = [
        {"title": t("svc_cloud_child_1_title", lang), "href": f"{root_prefix}solutions/cloud-infrastructure/cloud-migration.html", "desc": t("svc_cloud_child_1_desc", lang)},
        {"title": t("svc_cloud_child_2_title", lang), "href": f"{root_prefix}solutions/cloud-infrastructure/infrastructure-management.html", "desc": t("svc_cloud_child_2_desc", lang)},
        {"title": t("svc_cloud_child_3_title", lang), "href": f"{root_prefix}solutions/cloud-infrastructure/cloud-devops.html", "desc": t("svc_cloud_child_3_desc", lang)},
        {"title": t("svc_cloud_child_4_title", lang), "href": f"{root_prefix}solutions/cloud-infrastructure/cloud-security.html", "desc": t("svc_cloud_child_4_desc", lang)},
    ]
    content = l1_landing(t("svc_cloud_title", lang), t("nav_services", lang), t("svc_cloud_subtitle", lang), t("svc_cloud_desc", lang), cloud_children, related_platforms=["Symphony", "Anugal"], lang=lang)
    html = page_template(t("svc_cloud_title", lang), t("svc_cloud_subtitle", lang), "cloud services, cloud migration, infrastructure", [(t("nav_services", lang), "../../index.html#services"), (t("svc_cloud_title", lang), None)], content, depth=3, lang=lang, canonical_path=f"{lang}/solutions/cloud-infrastructure/index.html")
    write_page(f"{ROOT}/{lang}/solutions/cloud-infrastructure/index.html", html)
    print(f"  [+] {lang}/solutions/cloud-infrastructure/index.html")

    # -----------------------------------------------------------------------
    # 10. Data Practice
    # -----------------------------------------------------------------------
    dp_children = [
        {"title": t("svc_dp_child_1_title", lang), "href": f"{root_prefix}solutions/data-practice/data-strategy-and-assessment.html", "desc": t("svc_dp_child_1_desc", lang)},
        {"title": t("svc_dp_child_2_title", lang), "href": f"{root_prefix}solutions/data-practice/data-platform-setup.html", "desc": t("svc_dp_child_2_desc", lang)},
        {"title": t("svc_dp_child_3_title", lang), "href": f"{root_prefix}solutions/data-practice/data-platform-management.html", "desc": t("svc_dp_child_3_desc", lang)},
        {"title": t("svc_dp_child_4_title", lang), "href": f"{root_prefix}solutions/data-practice/data-migration-and-integration.html", "desc": t("svc_dp_child_4_desc", lang)},
        {"title": t("svc_dp_child_5_title", lang), "href": f"{root_prefix}solutions/data-practice/data-governance-and-quality.html", "desc": t("svc_dp_child_5_desc", lang)},
        {"title": t("svc_dp_child_6_title", lang), "href": f"{root_prefix}solutions/data-practice/data-analytics-and-bi.html", "desc": t("svc_dp_child_6_desc", lang)},
    ]
    content = l1_landing(t("svc_dp_title", lang), t("nav_services", lang), t("svc_dp_subtitle", lang), t("svc_dp_desc", lang), dp_children, related_platforms=["Symphony", "deKorvai"], lang=lang)
    html = page_template(t("svc_dp_title", lang), t("svc_dp_subtitle", lang), "data practice, data platforms, data management", [(t("nav_services", lang), "../../index.html#services"), (t("svc_dp_title", lang), None)], content, depth=3, lang=lang, canonical_path=f"{lang}/solutions/data-practice/index.html")
    write_page(f"{ROOT}/{lang}/solutions/data-practice/index.html", html)
    print(f"  [+] {lang}/solutions/data-practice/index.html")

    # -----------------------------------------------------------------------
    # 11. Insights (simple link-back page)
    # -----------------------------------------------------------------------
    insights_label = t("nav_insights", lang)
    insights_link = f"{root_prefix}insights/index.html"
    insights_content = f'''
    <section class="page-hero">
      <div class="container">
        <span class="page-tag">{insights_label}</span>
        <h1 class="page-title">{insights_label}</h1>
        <p class="page-subtitle">{"Lesen Sie unsere neuesten Einblicke, Thought-Leadership-Artikel und Branchenanalysen." if lang == "de" else "Lees onze nieuwste inzichten, thought-leadership-artikelen en brancheanalyses."}</p>
      </div>
    </section>

    <section class="page-section">
      <div class="container" style="text-align:center;padding:3rem 0;">
        <p style="font-size:1.1rem;margin-bottom:2rem;">{"Unsere Insights sind derzeit auf Englisch verfügbar." if lang == "de" else "Onze inzichten zijn momenteel beschikbaar in het Engels."}</p>
        <a href="{insights_link}" class="btn-primary" style="display:inline-block;padding:0.75rem 2rem;border-radius:8px;text-decoration:none;">{"Insights auf Englisch lesen" if lang == "de" else "Inzichten in het Engels lezen"} &rarr;</a>
      </div>
    </section>'''
    html = page_template(insights_label, insights_label, "insights, thought leadership", [(insights_label, None)], insights_content, depth=3, lang=lang, canonical_path=f"{lang}/solutions/insights/index.html")
    write_page(f"{ROOT}/{lang}/solutions/insights/index.html", html)
    print(f"  [+] {lang}/solutions/insights/index.html")


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def generate():
    """Generate all i18n pages."""
    print("\n=== Generating Multilingual Pages ===\n")
    for lang in LANGUAGES:
        print(f"\n--- {lang.upper()} ---")
        generate_homepage(lang)
        generate_l1_pages(lang)
    print("\n=== Multilingual Generation Complete ===\n")


if __name__ == "__main__":
    generate()
