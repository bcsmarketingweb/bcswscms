#!/usr/bin/env python3
"""Unified build script for BCS website.

Reads Markdown blog posts from content/blogs/, generates individual HTML
blog pages and the blog listing, then runs existing page and industry
generators, and finally produces a sitemap.
"""
import os
import sys
import json
import glob
import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

# ---------------------------------------------------------------------------
# Dependency check — install missing packages automatically
# ---------------------------------------------------------------------------

def _ensure_dependency(package_name, import_name=None):
    """Import a package, installing it via pip if missing."""
    import_name = import_name or package_name
    try:
        return __import__(import_name)
    except ImportError:
        print(f"  Installing missing dependency: {package_name}")
        import subprocess
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", package_name],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return __import__(import_name)


frontmatter = _ensure_dependency("python-frontmatter", "frontmatter")
md = _ensure_dependency("markdown")

from templates import (
    slugify,
    page_template,
    blog_post_page,
    content_detail_page,
    insights_listing,
    job_detail_page,
    careers_listing,
    write_page,
    generate_sitemap,
    SITE_URL,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def estimate_reading_time(text):
    """Estimate reading time in minutes (assumes ~200 wpm)."""
    word_count = len(text.split())
    return max(1, round(word_count / 200))


# ---------------------------------------------------------------------------
# Blog builder
# ---------------------------------------------------------------------------

def build_blogs():
    """Read Markdown blog posts from content/blogs/ and generate HTML pages.

    Returns:
        List of post data dicts (empty list if no posts found).
    """
    blog_dir = os.path.join(ROOT, "content", "blogs")

    # Ensure content directory structure exists
    if not os.path.isdir(blog_dir):
        print("  No blog content directory found, skipping blogs.")
        return []

    md_files = sorted(glob.glob(os.path.join(blog_dir, "*.md")), reverse=True)
    if not md_files:
        print("  No Markdown files found in content/blogs/, skipping blogs.")
        return []

    posts = []
    md_extensions = ["extra", "codehilite", "toc", "tables", "smarty"]

    for md_file in md_files:
        try:
            post = frontmatter.load(md_file)
        except Exception as exc:
            print(f"  WARNING: Could not parse {md_file}: {exc}")
            continue

        # Skip drafts
        if post.get("draft", False):
            print(f"  Skipping draft: {os.path.basename(md_file)}")
            continue

        # Convert Markdown body to HTML
        html_content = md.markdown(post.content, extensions=md_extensions)

        # Derive URL slug from filename
        # Pattern: "2025-01-15-blog-title.md" -> "blog-title"
        basename = os.path.splitext(os.path.basename(md_file))[0]
        parts = basename.split("-", 3)
        if len(parts) > 3 and parts[0].isdigit():
            url_slug = parts[3]
        else:
            url_slug = basename

        # Normalise date to a datetime.date object
        raw_date = post.get("date", datetime.date.today())
        if isinstance(raw_date, str):
            try:
                raw_date = datetime.datetime.strptime(raw_date, "%Y-%m-%d").date()
            except ValueError:
                raw_date = datetime.date.today()
        elif isinstance(raw_date, datetime.datetime):
            raw_date = raw_date.date()

        post_data = {
            "title": post.get("title", url_slug.replace("-", " ").title()),
            "date": raw_date,
            "author": post.get("author", "BCS Team"),
            "type": post.get("type", "Insights"),
            "description": post.get("description", ""),
            "keywords": post.get("keywords", ""),
            "featured_image": post.get("featured_image", ""),
            "slug": url_slug,
            "html_content": html_content,
            "reading_time": estimate_reading_time(post.content),
        }
        posts.append(post_data)

    print(f"\n--- Building {len(posts)} blog posts ---")

    # Ensure output directory exists
    os.makedirs(os.path.join(ROOT, "insights", "blogs"), exist_ok=True)

    # ------------------------------------------------------------------
    # Generate individual blog post pages
    # ------------------------------------------------------------------
    for post in posts:
        output_path = f"insights/blogs/{post['slug']}.html"

        # Pick up to 3 related posts (excluding current)
        related = [p for p in posts if p["slug"] != post["slug"]][:3]

        content_html = blog_post_page(
            title=post["title"],
            date=post["date"],
            author=post["author"],
            category=post["type"],
            body_html=post["html_content"],
            reading_time=post["reading_time"],
            featured_image=post["featured_image"] or None,
            related_posts=related,
        )

        # Article structured data (JSON-LD)
        article_jsonld = json.dumps(
            {
                "@context": "https://schema.org",
                "@type": "BlogPosting",
                "headline": post["title"],
                "datePublished": str(post["date"]),
                "author": {
                    "@type": "Person",
                    "name": post["author"],
                },
                "publisher": {
                    "@type": "Organization",
                    "name": "Business Core Solutions",
                    "url": SITE_URL,
                },
                "description": post["description"],
            },
            indent=2,
        )

        html = page_template(
            post["title"],
            post["description"],
            post["keywords"],
            [
                ("Insights", "../index.html"),
                ("Blogs", "../blogs.html"),
                (post["title"], None),
            ],
            content_html,
            depth=2,
            canonical_path=output_path,
            og_type="article",
            og_image=post["featured_image"] or None,
            article_meta={
                "published_time": str(post["date"]),
                "author": post["author"],
                "section": post["type"],
            },
            json_ld=article_jsonld,
            extra_css=["blog.css"],
        )
        write_page(os.path.join(ROOT, output_path), html)

    # ------------------------------------------------------------------
    # Generate blog listing page (insights/blogs.html)
    # ------------------------------------------------------------------
    if posts:
        listing_items = [
            {
                "type": p["type"],
                "title": p["title"],
                "desc": p["description"],
                "href": f"blogs/{p['slug']}.html",
                "cta": "Read article",
            }
            for p in posts
        ]

        listing_content = insights_listing(
            "Blogs",
            "Insights",
            (
                "Agentic System Integrator thought leadership — expert perspectives "
                "on orchestration density, tri-modal intelligence, near-zero touch "
                "operations, and the future of enterprise technology."
            ),
            listing_items,
            depth=1,
        )

        listing_html = page_template(
            "Blogs",
            "Expert perspectives on enterprise transformation, agentic AI, and orchestration.",
            "BCS blog, enterprise automation, agentic AI, orchestration",
            [("Insights", "index.html"), ("Blogs", None)],
            listing_content,
            depth=1,
            canonical_path="insights/blogs.html",
        )
        write_page(os.path.join(ROOT, "insights", "blogs.html"), listing_html)

    return posts


# ---------------------------------------------------------------------------
# Generic content builder (events, webinars, success stories, newsroom)
# ---------------------------------------------------------------------------

def _parse_date(raw_date):
    """Normalise a date value to a datetime.date object."""
    if isinstance(raw_date, str):
        try:
            return datetime.datetime.strptime(raw_date, "%Y-%m-%d").date()
        except ValueError:
            return datetime.date.today()
    elif isinstance(raw_date, datetime.datetime):
        return raw_date.date()
    elif isinstance(raw_date, datetime.date):
        return raw_date
    return datetime.date.today()


def build_content_type(content_dir_name, output_dir, section_label,
                       listing_description, listing_meta_desc, listing_keywords,
                       schema_type="Article"):
    """Read Markdown files from a content directory and generate HTML pages.

    Args:
        content_dir_name: Directory name under content/ (e.g. 'events').
        output_dir:       Output directory name under insights/ (e.g. 'events').
        section_label:    Human-readable section name (e.g. 'Events').
        listing_description: Hero description for listing page.
        listing_meta_desc:   Meta description for listing page.
        listing_keywords:    Meta keywords for listing page.
        schema_type:         JSON-LD schema type.

    Returns:
        List of item data dicts.
    """
    content_dir = os.path.join(ROOT, "content", content_dir_name)
    if not os.path.isdir(content_dir):
        print(f"  No {content_dir_name} content directory found, skipping.")
        return []

    md_files = sorted(glob.glob(os.path.join(content_dir, "*.md")), reverse=True)
    if not md_files:
        print(f"  No Markdown files found in content/{content_dir_name}/, skipping.")
        return []

    items = []
    md_extensions = ["extra", "codehilite", "toc", "tables", "smarty"]

    for md_file in md_files:
        try:
            post = frontmatter.load(md_file)
        except Exception as exc:
            print(f"  WARNING: Could not parse {md_file}: {exc}")
            continue

        if post.get("draft", False):
            print(f"  Skipping draft: {os.path.basename(md_file)}")
            continue

        html_content = md.markdown(post.content, extensions=md_extensions)

        basename = os.path.splitext(os.path.basename(md_file))[0]
        parts = basename.split("-", 3)
        if len(parts) > 3 and parts[0].isdigit():
            url_slug = parts[3]
        else:
            url_slug = basename

        item_data = {
            "title": post.get("title", url_slug.replace("-", " ").title()),
            "date": _parse_date(post.get("date", datetime.date.today())),
            "type": post.get("type", section_label),
            "description": post.get("description", ""),
            "keywords": post.get("keywords", ""),
            "featured_image": post.get("featured_image", ""),
            "cta": post.get("cta", "Read more"),
            "cta_link": post.get("cta_link", ""),
            "slug": url_slug,
            "html_content": html_content,
            "location": post.get("location", ""),
            "geo_region": post.get("geo_region", ""),
            "geo_placename": post.get("geo_placename", ""),
        }
        items.append(item_data)

    print(f"\n--- Building {len(items)} {content_dir_name} ---")

    out_dir = os.path.join(ROOT, "insights", output_dir)
    os.makedirs(out_dir, exist_ok=True)

    for item in items:
        output_path = f"insights/{output_dir}/{item['slug']}.html"

        related = [i for i in items if i["slug"] != item["slug"]][:3]

        detail_html = content_detail_page(
            title=item["title"],
            date=item["date"],
            category=item["type"],
            body_html=item["html_content"],
            cta_text=item["cta"] if item["cta_link"] else None,
            cta_link=item["cta_link"] or None,
            featured_image=item["featured_image"] or None,
            location=item["location"] or None,
            related_items=related,
            section_name=section_label,
        )

        item_jsonld = json.dumps({
            "@context": "https://schema.org",
            "@type": schema_type,
            "name": item["title"],
            "description": item["description"],
            "startDate": str(item["date"]) if schema_type == "Event" else None,
            "datePublished": str(item["date"]),
            "publisher": {
                "@type": "Organization",
                "name": "Business Core Solutions",
                "url": SITE_URL,
            },
        }, indent=2)

        geo_meta = None
        if item.get("geo_region") or item.get("geo_placename"):
            geo_meta = {
                "region": item.get("geo_region", ""),
                "placename": item.get("geo_placename", ""),
            }

        html = page_template(
            item["title"],
            item["description"],
            item["keywords"],
            [
                ("Insights", "../index.html"),
                (section_label, f"../{output_dir}.html"),
                (item["title"], None),
            ],
            detail_html,
            depth=2,
            canonical_path=output_path,
            og_image=item["featured_image"] or None,
            json_ld=item_jsonld,
            geo_meta=geo_meta,
            extra_css=["blog.css"],
        )
        write_page(os.path.join(ROOT, output_path), html)

    # Generate listing page
    listing_items = [
        {
            "type": i["type"],
            "title": i["title"],
            "desc": i["description"],
            "href": f"{output_dir}/{i['slug']}.html",
            "cta": i["cta"],
        }
        for i in items
    ]

    listing_content = insights_listing(
        section_label, "Insights", listing_description, listing_items, depth=1,
    )
    listing_html = page_template(
        section_label,
        listing_meta_desc,
        listing_keywords,
        [("Insights", "index.html"), (section_label, None)],
        listing_content,
        depth=1,
        canonical_path=f"insights/{output_dir}.html",
    )
    write_page(os.path.join(ROOT, "insights", f"{output_dir}.html"), listing_html)

    return items


def build_events():
    return build_content_type(
        "events", "events", "Events",
        "Meet the Agentic System Integrator — BCS at SAP Sapphire, Dreamforce, Gartner forums, and industry events presenting Symphony, deKorvai, and Anugal.",
        "BCS events — conferences, forums, and meetups",
        "bcs events, sap sapphire, dreamforce, opentext world",
        schema_type="Event",
    )

def build_webinars():
    return build_content_type(
        "webinars", "webinars", "Webinars",
        "Live and on-demand sessions on Symphony orchestration, deKorvai data quality, Anugal governance, tri-modal intelligence, and the Agentic System Integrator model.",
        "BCS webinars on enterprise transformation, orchestration, and AI",
        "enterprise webinars, sap automation webinar, ai orchestration",
    )

def build_success_stories():
    return build_content_type(
        "success-stories", "success-stories", "Success Stories",
        "Real outcomes powered by Symphony, deKorvai, and Anugal — how the Agentic System Integrator model delivers results traditional SIs cannot sustain.",
        "BCS customer success stories across manufacturing, BFSI, retail, and more",
        "enterprise transformation case studies, sap success stories",
    )

def build_newsroom():
    return build_content_type(
        "newsroom", "newsroom", "Newsroom",
        "Press coverage of BCS as the category-defining Agentic System Integrator — Symphony, deKorvai, Anugal, and the near-zero touch operations revolution.",
        "BCS newsroom — press releases, analyst coverage, and media mentions",
        "bcs press releases, enterprise technology news",
        schema_type="NewsArticle",
    )


# ---------------------------------------------------------------------------
# Jobs / Careers builder
# ---------------------------------------------------------------------------

EMPLOYMENT_TYPE_MAP = {
    "Full-Time": "FULL_TIME",
    "Part-Time": "PART_TIME",
    "Contract": "CONTRACTOR",
    "Internship": "INTERN",
    "Temporary": "TEMPORARY",
}

def build_jobs():
    """Read Markdown job postings from content/jobs/ and generate HTML pages.

    Returns:
        List of job data dicts.
    """
    jobs_dir = os.path.join(ROOT, "content", "jobs")
    if not os.path.isdir(jobs_dir):
        print("  No jobs content directory found, skipping jobs.")
        return []

    md_files = sorted(glob.glob(os.path.join(jobs_dir, "*.md")), reverse=True)
    if not md_files:
        print("  No Markdown files found in content/jobs/, skipping jobs.")
        return []

    jobs = []
    md_extensions = ["extra", "codehilite", "toc", "tables", "smarty"]

    for md_file in md_files:
        try:
            post = frontmatter.load(md_file)
        except Exception as exc:
            print(f"  WARNING: Could not parse {md_file}: {exc}")
            continue

        if post.get("draft", False):
            print(f"  Skipping draft: {os.path.basename(md_file)}")
            continue

        html_content = md.markdown(post.content, extensions=md_extensions)

        basename = os.path.splitext(os.path.basename(md_file))[0]
        parts = basename.split("-", 3)
        if len(parts) > 3 and parts[0].isdigit():
            url_slug = parts[3]
        else:
            url_slug = basename

        job_data = {
            "title": post.get("title", url_slug.replace("-", " ").title()),
            "date": _parse_date(post.get("date", datetime.date.today())),
            "department": post.get("department", "General"),
            "employment_type": post.get("employment_type", "Full-Time"),
            "experience_level": post.get("experience_level", "Mid-Level"),
            "location": post.get("location", "Remote"),
            "work_model": post.get("work_model", "Remote"),
            "salary_range": post.get("salary_range", ""),
            "valid_through": str(post.get("valid_through", "")),
            "description": post.get("description", ""),
            "keywords": post.get("keywords", ""),
            "slug": url_slug,
            "html_content": html_content,
        }
        jobs.append(job_data)

    print(f"\n--- Building {len(jobs)} job postings ---")

    out_dir = os.path.join(ROOT, "careers", "jobs")
    os.makedirs(out_dir, exist_ok=True)

    # Generate individual job detail pages
    for job in jobs:
        output_path = f"careers/jobs/{job['slug']}.html"

        detail_html = job_detail_page(
            title=job["title"],
            department=job["department"],
            employment_type=job["employment_type"],
            experience_level=job["experience_level"],
            location=job["location"],
            work_model=job["work_model"],
            salary_range=job["salary_range"],
            body_html=job["html_content"],
        )

        # Schema.org JobPosting JSON-LD
        schema_employment = EMPLOYMENT_TYPE_MAP.get(job["employment_type"], "FULL_TIME")
        job_jsonld = json.dumps({
            "@context": "https://schema.org",
            "@type": "JobPosting",
            "title": job["title"],
            "description": job["description"],
            "datePosted": str(job["date"]),
            "validThrough": job["valid_through"] if job["valid_through"] else None,
            "employmentType": schema_employment,
            "jobLocation": {
                "@type": "Place",
                "address": {
                    "@type": "PostalAddress",
                    "addressLocality": job["location"],
                },
            },
            "hiringOrganization": {
                "@type": "Organization",
                "name": "Business Core Solutions",
                "sameAs": SITE_URL,
                "logo": f"{SITE_URL}/BCS Logo_White.png",
            },
        }, indent=2)

        html = page_template(
            job["title"],
            job["description"],
            job["keywords"],
            [("Careers", "../index.html"), (job["title"], None)],
            detail_html,
            depth=2,
            canonical_path=output_path,
            json_ld=job_jsonld,
            extra_css=["careers.css"],
        )
        write_page(os.path.join(ROOT, output_path), html)

    # Generate careers listing page
    listing_html_content = careers_listing(jobs, depth=0)

    listing_html = page_template(
        "Careers",
        "Join Business Core Solutions — explore open positions across SAP, Salesforce, Cloud, Data, and Agentic AI.",
        "bcs careers, jobs, hiring, sap jobs, salesforce jobs",
        [("Careers", None)],
        listing_html_content,
        depth=1,
        canonical_path="careers/index.html",
        extra_css=["careers.css"],
    )
    write_page(os.path.join(ROOT, "careers", "index.html"), listing_html)

    # Generate thank-you page
    thankyou_html = page_template(
        "Application Submitted",
        "Thank you for applying to Business Core Solutions.",
        "application, thank you",
        [("Careers", "index.html"), ("Thank You", None)],
        '''<section style="padding:clamp(8rem,12vw,12rem) 0;text-align:center;">
    <div class="container">
      <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="var(--emerald)" stroke-width="2" style="margin:0 auto 1.5rem;display:block;"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
      <h1 style="font-family:var(--font-display);font-size:2.5rem;margin-bottom:1rem;">Application Received</h1>
      <p style="color:var(--text-secondary);max-width:500px;margin:0 auto 2rem;line-height:1.7;">Thank you for your interest in joining BCS. Our talent team will review your application and get back to you shortly.</p>
      <a href="index.html" class="btn btn-primary">View More Positions</a>
    </div>
  </section>''',
        depth=1,
        canonical_path="careers/thank-you.html",
        extra_css=["careers.css"],
    )
    write_page(os.path.join(ROOT, "careers", "thank-you.html"), thankyou_html)

    return jobs


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def main():
    print("=" * 50)
    print("  BCS Website Build")
    print("=" * 50)

    # 1. Build all content types from Markdown
    posts = build_blogs()
    events = build_events()
    webinars = build_webinars()
    stories = build_success_stories()
    news = build_newsroom()
    jobs = build_jobs()

    # 2. Run existing page generators
    print("\n--- Generating solutions & insights pages ---")
    try:
        from generate_pages import generate as gen_pages
        gen_pages()
    except ImportError:
        print("  WARNING: generate_pages module not found, skipping.")
    except Exception as exc:
        print(f"  ERROR running generate_pages: {exc}")

    print("\n--- Generating industry pages ---")
    try:
        from generate_industries import generate as gen_industries
        gen_industries()
    except ImportError:
        print("  WARNING: generate_industries module not found, skipping.")
    except Exception as exc:
        print(f"  ERROR running generate_industries: {exc}")

    # 3. Generate multilingual pages (DE, NL)
    print("\n--- Generating multilingual pages ---")
    try:
        from generate_i18n import generate as gen_i18n
        gen_i18n()
    except ImportError:
        print("  WARNING: generate_i18n module not found, skipping.")
    except Exception as exc:
        print(f"  ERROR running generate_i18n: {exc}")

    # 4. Generate sitemap
    print("\n--- Generating sitemap ---")
    try:
        generate_sitemap(ROOT, SITE_URL)
    except Exception as exc:
        print(f"  ERROR generating sitemap: {exc}")

    # Summary
    total_html = len(glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True))
    print(f"\n{'=' * 50}")
    print(f"  Build complete! {total_html} HTML pages total.")
    print(f"  {len(posts)} blog posts, {len(events)} events, {len(webinars)} webinars,")
    print(f"  {len(stories)} success stories, {len(news)} newsroom items,")
    print(f"  {len(jobs)} job postings generated.")
    print(f"{'=' * 50}")


if __name__ == "__main__":
    main()
