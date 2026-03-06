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
    insights_listing,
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
                ("Blogs", "index.html"),
                (post["title"], None),
            ],
            content_html,
            depth=2,
            canonical_path=output_path,
            og_type="article",
            og_image=post["featured_image"] or None,
            article_meta={
                "date": str(post["date"]),
                "author": post["author"],
                "tags": [post["type"]],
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
# Main entry point
# ---------------------------------------------------------------------------

def main():
    print("=" * 50)
    print("  BCS Website Build")
    print("=" * 50)

    # 1. Build blog posts from Markdown
    posts = build_blogs()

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

    # 3. Generate sitemap
    print("\n--- Generating sitemap ---")
    try:
        generate_sitemap(ROOT, SITE_URL)
    except Exception as exc:
        print(f"  ERROR generating sitemap: {exc}")

    # Summary
    total_html = len(glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True))
    print(f"\n{'=' * 50}")
    print(f"  Build complete! {total_html} HTML pages total.")
    print(f"  {len(posts)} blog posts generated.")
    print(f"{'=' * 50}")


if __name__ == "__main__":
    main()
