"""Generate the GitHub Pages showcase index.html from sites.json."""

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "sites.json"
OUT_DIR = ROOT / "_site"

# Deterministic accent pairs used as fallback before/if a screenshot loads
PREVIEW_ACCENTS = [
    ("#EBFFA5", "#171918"),
    ("#FFA5DB", "#171918"),
    ("#A5D8FF", "#171918"),
    ("#B4BDBA", "#171918"),
]


def build_gallery() -> None:
    """Read sites.json and render a searchable, filterable a1.gallery-inspired showcase page."""
    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    repo = data["repo"]
    sites = data["sites"]

    categories: list[str] = []
    for site in sites:
        cat = site["category"]
        if cat not in categories:
            categories.append(cat)

    filter_buttons = [
        f'<li><button class="filter-pill is-active" data-cat="all" type="button">'
        f'<span>All</span><span class="filter-count">{len(sites)}</span></button></li>'
    ]
    for cat in categories:
        count = sum(1 for s in sites if s["category"] == cat)
        esc_cat = html.escape(cat)
        filter_buttons.append(
            f'<li><button class="filter-pill" data-cat="{esc_cat}" type="button">'
            f'<span>{esc_cat}</span><span class="filter-count">{count}</span></button></li>'
        )

    cards = []
    for idx, site in enumerate(sites):
        slug = html.escape(site["slug"])
        name = html.escape(site["name"])
        tagline = html.escape(site["tagline"])
        cat = html.escape(site["category"])
        zip_path = html.escape(site["zip"])
        accent, _ = PREVIEW_ACCENTS[idx % len(PREVIEW_ACCENTS)]
        stack_tags = "".join(
            f'<span class="stack-tag">{html.escape(t)}</span>'
            for t in site.get("stack", [])
        )
        search_blob = html.escape(
            f'{site["name"]} {site["tagline"]} {site["category"]} {" ".join(site.get("stack", []))}'.lower()
        )
        raw_zip_url = f"https://github.com/{repo}/raw/main/{zip_path}"
        initials = html.escape("".join(w[0] for w in site["name"].split()[:2]).upper() or "AI")
        cards.append(
            f"""
        <li class="website-item" data-cat="{cat}" data-name="{html.escape(site['name'].lower())}" data-index="{idx}" data-search="{search_blob}">
          <article class="website-card">
            <a class="card-preview" href="./{slug}/" target="_blank" rel="noopener" aria-label="Open live demo for {name}">
              <div class="preview-chrome">
                <span class="chrome-dots"><i></i><i></i><i></i></span>
                <span class="chrome-url">/{slug}/</span>
              </div>
              <div class="preview-stage" style="--card-accent: {accent};">
                <span class="preview-monogram" aria-hidden="true">{initials}</span>
                <img class="preview-img" src="./previews/{slug}.jpg" alt="{name} live preview" loading="lazy" onerror="this.style.display='none'" />
                <div class="preview-scrim"></div>
                <span class="preview-cta">Live Demo ↗</span>
              </div>
            </a>
            <div class="card-body">
              <div class="card-meta">
                <span class="cat-badge">{cat}</span>
                <span class="slug-label">/{slug}/</span>
              </div>
              <h3 class="card-title">{name}</h3>
              <p class="card-tagline">{tagline}</p>
              <div class="card-tags">{stack_tags}</div>
              <div class="card-actions">
                <a class="btn-card primary" href="./{slug}/" target="_blank" rel="noopener">Live Demo ↗</a>
                <a class="btn-card secondary" href="{raw_zip_url}" target="_blank" rel="noopener">Download .zip</a>
              </div>
            </div>
          </article>
        </li>"""
        )

    collection_cards = []
    for c_idx, cat in enumerate(categories[:6]):
        cat_sites = [s for s in sites if s["category"] == cat]
        esc_cat = html.escape(cat)
        tiles = []
        for t_idx in range(3):
            if t_idx < len(cat_sites):
                s = cat_sites[t_idx]
                s_slug = html.escape(s["slug"])
                s_name = html.escape(s["name"])
                t_accent, _ = PREVIEW_ACCENTS[(c_idx + t_idx) % len(PREVIEW_ACCENTS)]
                t_init = html.escape("".join(w[0] for w in s["name"].split()[:2]).upper())
                tiles.append(
                    f'<div class="collection-tile" style="--tile-accent:{t_accent};">'
                    f'<span>{t_init}</span>'
                    f'<img src="./previews/{s_slug}.jpg" alt="{s_name}" loading="lazy" onerror="this.style.display=\'none\'" />'
                    f'</div>'
                )
            else:
                tiles.append('<div class="collection-tile is-empty"><span>+</span></div>')
        collection_cards.append(
            f"""
          <button class="collection-card" type="button" data-collection="{esc_cat}">
            <div class="collection-tiles">{"".join(tiles)}</div>
            <div class="collection-footer">
              <span class="collection-pill">{esc_cat}</span>
              <span class="collection-count">{len(cat_sites)} site{"s" if len(cat_sites) != 1 else ""}</span>
            </div>
          </button>"""
        )

    footer_cat_links = "".join(
        f'<a href="#gallery" class="footer-link" data-footer-cat="{html.escape(c)}">{html.escape(c)}</a>'
        for c in categories
    )

    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Awesome AI-Generated Websites · Showcase Gallery</title>
  <meta name="description" content="A curated collection of {len(sites)} websites built by AI agents, with live demos and downloadable source archives." />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --color-0: #101211;
      --color-50: #171918;
      --color-100: #1d1f1e;
      --color-150: #242625;
      --color-200: #2b2e2d;
      --color-300: #373b39;
      --color-400: #444947;
      --color-500: #63706b;
      --color-600: #74817d;
      --color-700: #8f9e99;
      --color-800: #b4bdba;
      --color-900: #e9ebea;
      --color-1000: #fafcfb;
      --color-primary: #ffa5db;
      --color-secondary: #ebffa5;
      --fill-subtle: rgba(255, 255, 255, 0.06);
      --fill-hover: rgba(255, 255, 255, 0.10);
      --hairline: rgba(255, 255, 255, 0.08);
      --page-gutter: 5vw;
      --font-sans: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
      --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);
    }}

    *, *::before, *::after {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    html {{
      scroll-behavior: smooth;
      background-color: var(--color-0);
      color: var(--color-1000);
      font-family: var(--font-sans);
      -webkit-font-smoothing: antialiased;
    }}

    body {{
      background-color: var(--color-0);
      color: var(--color-1000);
      min-height: 100vh;
      overflow-x: clip;
    }}

    ::selection {{
      background: var(--color-secondary);
      color: var(--color-0);
    }}

    a {{
      color: inherit;
      text-decoration: none;
    }}

    button {{
      font: inherit;
      color: inherit;
      background: none;
      border: 0;
      cursor: pointer;
    }}

    .container {{
      width: 100%;
      max-width: 1280px;
      margin: 0 auto;
      padding-left: var(--page-gutter);
      padding-right: var(--page-gutter);
    }}

    /* ── 01. Navbar (#sec1-navbar) ─────────────────────────────────────────── */
    .navbar {{
      position: relative;
      z-index: 9;
      background-color: var(--color-0);
      height: 72px;
      display: flex;
      align-items: center;
    }}

    .navbar-inner {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      width: 100%;
    }}

    .brand-link {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-weight: 600;
      font-size: 15px;
      letter-spacing: -0.02em;
      color: var(--color-1000);
      transition: transform 0.2s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }}

    .brand-link:hover {{
      transform: scale(1.02);
    }}

    .brand-mark {{
      width: 34px;
      height: 34px;
      border-radius: 10px;
      background: var(--color-100);
      border: 1px solid var(--hairline);
      display: grid;
      place-items: center;
      color: var(--color-secondary);
      font-family: var(--font-mono);
      font-size: 13px;
      font-weight: 600;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06);
    }}

    .nav-links {{
      display: flex;
      align-items: center;
      gap: 4px;
    }}

    .nav-link {{
      position: relative;
      padding: 8px 12px;
      border-radius: 1600px;
      font-size: 14px;
      font-weight: 500;
      color: var(--color-700);
      transition: color 0.2s ease, background-color 0.2s ease;
    }}

    .nav-link:hover {{
      color: var(--color-1000);
    }}

    .nav-link.is-current {{
      color: var(--color-1000);
    }}

    .nav-link.is-current::after {{
      content: "";
      position: absolute;
      left: 50%;
      bottom: 2px;
      width: 3px;
      height: 3px;
      border-radius: 50%;
      background: var(--color-1000);
      transform: translateX(-50%);
    }}

    .nav-actions {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .icon-btn {{
      position: relative;
      width: 40px;
      height: 40px;
      border-radius: 1600px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      color: var(--color-700);
      transition: color 0.2s ease, transform 0.15s var(--ease-out-expo);
    }}

    .icon-btn::before {{
      content: "";
      position: absolute;
      inset: 0;
      border-radius: 1600px;
      background: var(--color-100);
      opacity: 0;
      transform: scale(0.88);
      transition: opacity 0.2s ease, transform 0.2s var(--ease-out-expo);
      z-index: 0;
    }}

    .icon-btn:hover {{
      color: var(--color-1000);
    }}

    .icon-btn:hover::before {{
      opacity: 1;
      transform: scale(1);
    }}

    .icon-btn svg {{
      position: relative;
      z-index: 1;
    }}

    @keyframes proBezelSweep {{
      to {{ transform: translate(-50%, -50%) rotate(1turn); }}
    }}

    .pro-cta {{
      position: relative;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      height: 40px;
      padding: 8px 18px;
      border-radius: 1600px;
      font-size: 14px;
      font-weight: 600;
      color: var(--color-1000);
      background: var(--color-100);
      overflow: hidden;
      z-index: 1;
      box-shadow:
        0 0 0 1px rgba(0, 0, 0, 0.2),
        0 1px 1px rgba(0, 0, 0, 0.3),
        0 3px 5px rgba(0, 0, 0, 0.25),
        0 8px 14px rgba(0, 0, 0, 0.2),
        0 6px 22px -6px rgba(255, 165, 219, 0.28);
      transition: transform 0.2s var(--ease-out-expo), box-shadow 0.3s var(--ease-out-expo);
    }}

    .pro-cta::before {{
      content: "";
      position: absolute;
      left: 50%;
      top: 50%;
      width: 240px;
      height: 240px;
      transform: translate(-50%, -50%) rotate(0deg);
      background: conic-gradient(
        from 200deg,
        var(--color-500),
        var(--color-1000) 8%,
        var(--color-primary) 14%,
        var(--color-700) 24%,
        var(--color-secondary) 52%,
        var(--color-500) 76%,
        var(--color-500)
      );
      animation: proBezelSweep 16s linear infinite;
      z-index: -2;
    }}

    .pro-cta::after {{
      content: "";
      position: absolute;
      inset: 1.5px;
      border-radius: 1600px;
      background: linear-gradient(180deg, rgba(255, 255, 255, 0.08), rgba(255, 255, 255, 0) 55%), var(--color-50);
      z-index: -1;
    }}

    .pro-cta:hover {{
      transform: translateY(-1px);
      box-shadow:
        0 0 0 1px rgba(0, 0, 0, 0.2),
        0 4px 12px rgba(0, 0, 0, 0.35),
        0 6px 26px -4px rgba(255, 165, 219, 0.45);
    }}

    .pro-cta:active {{
      transform: scale(0.98);
    }}

    /* ── 02. Hero (#sec2-navbar) ───────────────────────────────────────────── */
    .hero {{
      padding: 56px 0 44px;
      background-color: var(--color-0);
    }}

    .hero-title {{
      font-size: 44px;
      font-weight: 500;
      line-height: 1.08;
      letter-spacing: -1.32px;
      color: var(--color-1000);
      max-width: 820px;
    }}

    .gradient-text {{
      background: linear-gradient(
        127deg,
        rgb(233, 235, 234) 16%,
        rgb(255, 165, 219) 21%,
        rgb(113, 125, 121) 27%,
        rgb(250, 252, 251) 49%,
        rgb(250, 252, 251) 66%,
        rgb(235, 255, 165) 70%,
        rgb(113, 125, 121) 75%,
        rgb(233, 235, 234) 92%
      );
      -webkit-background-clip: text;
      background-clip: text;
      color: transparent;
    }}

    .hero-subtitle {{
      font-size: 44px;
      font-weight: 500;
      line-height: 1.08;
      letter-spacing: -1.32px;
      color: var(--color-800);
      opacity: 0.66;
      max-width: 820px;
    }}

    .hero-actions {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 12px;
      margin-top: 28px;
    }}

    .btn-hero-primary {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      height: 52px;
      padding: 12px 24px;
      border-radius: 1600px;
      font-size: 14px;
      font-weight: 600;
      color: var(--color-0);
      background: linear-gradient(rgba(255, 255, 255, 0.35), rgba(255, 255, 255, 0.04)), var(--color-800);
      box-shadow:
        0 8px 8px rgba(0, 0, 0, 0.1),
        inset 0 0 0 1.5px rgba(255, 255, 255, 0.5),
        0 0 1px rgba(0, 0, 0, 0.1);
      transition: transform 0.2s var(--ease-out-expo), background-color 0.3s var(--ease-out-expo);
    }}

    .btn-hero-primary:hover {{
      background-color: var(--color-1000);
      transform: translateY(-1px);
    }}

    .btn-hero-secondary {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      height: 52px;
      padding: 12px 24px;
      border-radius: 1600px;
      font-size: 14px;
      font-weight: 600;
      color: var(--color-1000);
      background: linear-gradient(315deg, rgba(0, 0, 0, 0), rgba(255, 255, 255, 0.04)), var(--color-100);
      box-shadow:
        inset 0 1px 0 rgba(255, 255, 255, 0.03),
        inset 0 0 0 1px rgba(255, 255, 255, 0.03),
        0 0 0 1px rgba(0, 0, 0, 0.1);
      transition: transform 0.2s var(--ease-out-expo), background-color 0.3s var(--ease-out-expo);
    }}

    .btn-hero-secondary:hover {{
      background-color: var(--color-200);
      transform: translateY(-1px);
    }}

    .hero-proof {{
      margin-top: 14px;
      font-size: 14px;
      color: var(--color-700);
      line-height: 1.45;
    }}

    /* ── 03. Sticky Filters & Gallery (#sec3) ──────────────────────────────── */
    .gallery-section {{
      background-color: var(--color-0);
      padding-bottom: 64px;
    }}

    .filters-bar {{
      position: sticky;
      top: 0;
      z-index: 10;
      background-color: rgba(16, 18, 17, 0.94);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      padding: 12px 0;
      margin-bottom: 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    }}

    .filter-scroll {{
      position: relative;
      flex: 1 1 auto;
      min-width: 0;
      overflow-x: auto;
      overflow-y: hidden;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: none;
      -webkit-mask-image: linear-gradient(to right, #000 0%, #000 calc(100% - 36px), transparent 100%);
      mask-image: linear-gradient(to right, #000 0%, #000 calc(100% - 36px), transparent 100%);
    }}

    .filter-scroll::-webkit-scrollbar {{
      display: none;
    }}

    .filter-list {{
      list-style: none;
      display: flex;
      align-items: center;
      gap: 6px;
      width: max-content;
      padding: 2px 36px 2px 0;
    }}

    .filter-list li {{
      flex: 0 0 auto;
    }}

    .filter-pill {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      height: 34px;
      padding: 7px 14px;
      border-radius: 1600px;
      white-space: nowrap;
      font-size: 14px;
      font-weight: 400;
      color: var(--color-1000);
      background: var(--color-100);
      box-shadow:
        inset 0 1px 0 rgba(255, 255, 255, 0.03),
        inset 0 0 0 1px rgba(255, 255, 255, 0.03),
        0 0 0 1px rgba(0, 0, 0, 0.1);
      transition: background-color 0.25s ease, color 0.25s ease, transform 0.2s ease;
    }}

    .filter-pill:hover {{
      background: var(--color-200);
    }}

    .filter-pill.is-active {{
      background: linear-gradient(rgba(255, 255, 255, 0.35), rgba(0, 0, 0, 0)), var(--color-1000);
      color: var(--color-0);
      font-weight: 500;
      box-shadow:
        inset 0 1px 0 rgba(255, 255, 255, 0.5),
        0 0 0 1px rgba(0, 0, 0, 0.1),
        0 2px 2px rgba(0, 0, 0, 0.1);
    }}

    .filter-count {{
      font-size: 12px;
      opacity: 0.65;
    }}

    .filters-trailing {{
      display: flex;
      align-items: center;
      gap: 8px;
      flex-shrink: 0;
    }}

    .search-box {{
      position: relative;
      display: flex;
      align-items: center;
    }}

    .search-input {{
      width: 210px;
      height: 34px;
      padding: 6px 52px 6px 14px;
      border-radius: 1600px;
      border: 1px solid rgba(255, 255, 255, 0.06);
      background: var(--color-100);
      color: var(--color-1000);
      font-family: inherit;
      font-size: 13px;
      outline: none;
      transition: width 0.25s var(--ease-out-expo), border-color 0.2s ease, background-color 0.2s ease;
    }}

    .search-input::placeholder {{
      color: var(--color-600);
    }}

    .search-input:focus {{
      width: 250px;
      border-color: var(--color-500);
      background: var(--color-150);
    }}

    .search-kbd {{
      position: absolute;
      right: 10px;
      pointer-events: none;
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--color-600);
      background: var(--color-200);
      padding: 2px 6px;
      border-radius: 5px;
    }}

    .sort-select {{
      height: 34px;
      padding: 0 12px;
      border-radius: 1600px;
      border: 1px solid rgba(255, 255, 255, 0.06);
      background: var(--color-100);
      color: var(--color-800);
      font-family: inherit;
      font-size: 13px;
      font-weight: 500;
      outline: none;
      cursor: pointer;
    }}

    .sort-select:hover {{
      background: var(--color-200);
      color: var(--color-1000);
    }}

    .websites-grid {{
      list-style: none;
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 20px;
    }}

    .website-item.is-hidden {{
      display: none;
    }}

    .website-card {{
      display: flex;
      flex-direction: column;
      height: 100%;
      background: var(--color-50);
      border: 1px solid rgba(255, 255, 255, 0.05);
      border-radius: 12px;
      overflow: hidden;
      transition: transform 0.25s var(--ease-out-expo), border-color 0.25s ease, background-color 0.25s ease;
    }}

    .website-card:hover {{
      transform: translateY(-2px);
      background: var(--color-100);
      border-color: rgba(255, 255, 255, 0.12);
    }}

    .card-preview {{
      display: block;
      background: var(--color-0);
      border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    }}

    .preview-chrome {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 9px 14px;
      background: rgba(255, 255, 255, 0.02);
      border-bottom: 1px solid rgba(255, 255, 255, 0.04);
    }}

    .chrome-dots {{
      display: inline-flex;
      gap: 5px;
    }}

    .chrome-dots i {{
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: var(--color-300);
      display: block;
    }}

    .chrome-url {{
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--color-600);
    }}

    .preview-stage {{
      position: relative;
      aspect-ratio: 16 / 10;
      width: 100%;
      display: grid;
      place-items: center;
      overflow: hidden;
      background:
        radial-gradient(circle at 80% 20%, color-mix(in srgb, var(--card-accent) 16%, transparent), transparent 55%),
        var(--color-50);
    }}

    .preview-monogram {{
      position: relative;
      z-index: 0;
      font-size: 32px;
      font-weight: 600;
      letter-spacing: -0.04em;
      color: var(--card-accent);
      opacity: 0.85;
    }}

    .preview-img {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: top center;
      z-index: 1;
      transition: transform 0.4s var(--ease-out-expo);
    }}

    .preview-scrim {{
      position: absolute;
      inset: 0;
      z-index: 2;
      background: linear-gradient(180deg, rgba(16, 18, 17, 0) 55%, rgba(16, 18, 17, 0.55) 100%);
      opacity: 0;
      transition: opacity 0.25s ease;
      pointer-events: none;
    }}

    .preview-cta {{
      position: absolute;
      bottom: 12px;
      right: 12px;
      z-index: 3;
      padding: 6px 12px;
      border-radius: 1600px;
      font-size: 12px;
      font-weight: 600;
      background: var(--color-1000);
      color: var(--color-0);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.35);
      opacity: 0;
      transform: translateY(6px);
      transition: opacity 0.2s ease, transform 0.25s var(--ease-out-expo);
    }}

    .website-card:hover .preview-img {{
      transform: scale(1.03);
    }}

    .website-card:hover .preview-scrim {{
      opacity: 1;
    }}

    .website-card:hover .preview-cta {{
      opacity: 1;
      transform: translateY(0);
    }}

    .card-body {{
      padding: 18px;
      display: flex;
      flex-direction: column;
      flex: 1;
    }}

    .card-meta {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 10px;
    }}

    .cat-badge {{
      font-size: 12px;
      font-weight: 500;
      padding: 3px 10px;
      border-radius: 1600px;
      background: var(--color-200);
      color: var(--color-900);
    }}

    .slug-label {{
      font-family: var(--font-mono);
      font-size: 12px;
      color: var(--color-600);
    }}

    .card-title {{
      font-size: 18px;
      font-weight: 600;
      letter-spacing: -0.02em;
      color: var(--color-1000);
      margin-bottom: 6px;
    }}

    .card-tagline {{
      font-size: 14px;
      line-height: 1.5;
      color: var(--color-700);
      margin-bottom: 16px;
      flex: 1;
    }}

    .card-tags {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-bottom: 16px;
    }}

    .stack-tag {{
      font-size: 11px;
      font-weight: 500;
      padding: 3px 8px;
      border-radius: 6px;
      background: var(--fill-subtle);
      color: var(--color-800);
    }}

    .card-actions {{
      display: flex;
      gap: 8px;
    }}

    .btn-card {{
      flex: 1;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      height: 36px;
      padding: 0 12px;
      border-radius: 1600px;
      font-size: 13px;
      font-weight: 600;
      transition: background-color 0.2s ease, transform 0.15s var(--ease-out-expo);
    }}

    .btn-card:active {{
      transform: scale(0.98);
    }}

    .btn-card.primary {{
      background: linear-gradient(rgba(255, 255, 255, 0.35), rgba(255, 255, 255, 0.04)), var(--color-800);
      color: var(--color-0);
    }}

    .btn-card.primary:hover {{
      background-color: var(--color-1000);
    }}

    .btn-card.secondary {{
      background: var(--color-200);
      color: var(--color-1000);
    }}

    .btn-card.secondary:hover {{
      background: var(--color-300);
    }}

    .empty-state {{
      display: none;
      text-align: center;
      padding: 56px 20px;
      color: var(--color-700);
      font-size: 15px;
    }}

    /* ── 04. Top Collections (#sec4-top-collections) ───────────────────────── */
    .collections-section {{
      padding: 72px 0;
      background-color: var(--color-0);
    }}

    .section-head {{
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      gap: 16px;
      margin-bottom: 24px;
    }}

    .section-h2 {{
      font-size: 28px;
      font-weight: 500;
      line-height: 1.12;
      letter-spacing: -0.84px;
      color: var(--color-1000);
    }}

    .section-link {{
      font-size: 16px;
      font-weight: 500;
      color: var(--color-800);
      transition: color 0.2s ease;
    }}

    .section-link:hover {{
      color: var(--color-1000);
    }}

    .collections-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 12px;
    }}

    .collection-card {{
      display: flex;
      flex-direction: column;
      gap: 14px;
      padding: 20px;
      background: var(--color-50);
      border-radius: 12px;
      border: 1px solid rgba(255, 255, 255, 0.04);
      text-align: left;
      transition: background-color 0.2s ease, transform 0.2s var(--ease-out-expo);
    }}

    .collection-card:hover {{
      background: var(--color-100);
      transform: translateY(-2px);
    }}

    .collection-tiles {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 12px;
    }}

    .collection-tile {{
      position: relative;
      aspect-ratio: 1 / 1;
      border-radius: 6px;
      overflow: hidden;
      background: var(--color-100);
      display: grid;
      place-items: center;
      font-weight: 600;
      font-size: 18px;
      color: var(--tile-accent, var(--color-800));
      border: 1px solid rgba(255, 255, 255, 0.05);
    }}

    .collection-tile img {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: top center;
      z-index: 1;
    }}

    .collection-tile.is-empty {{
      color: var(--color-500);
    }}

    .collection-footer {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }}

    .collection-pill {{
      display: inline-flex;
      align-items: center;
      padding: 4px 12px;
      border-radius: 1600px;
      background: var(--color-200);
      color: var(--color-1000);
      font-size: 14px;
      font-weight: 500;
    }}

    .collection-count {{
      font-size: 14px;
      font-weight: 500;
      color: var(--color-700);
    }}

    /* ── 05. FAQ (#sec6-frequently-asked-questio) ──────────────────────────── */
    .faq-section {{
      padding: 72px 0 96px;
      background-color: var(--color-0);
    }}

    .faq-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 64px;
      align-items: start;
    }}

    .faq-sticky {{
      position: sticky;
      top: 96px;
    }}

    .faq-heading {{
      font-size: 44px;
      font-weight: 500;
      line-height: 1.08;
      letter-spacing: -1.32px;
      color: var(--color-1000);
    }}

    .faq-list {{
      display: flex;
      flex-direction: column;
      gap: 12px;
    }}

    .faq-item {{
      background: var(--color-50);
      border-radius: 16px;
      overflow: hidden;
    }}

    .faq-trigger {{
      width: 100%;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding: 20px 24px;
      text-align: left;
      font-size: 20px;
      font-weight: 500;
      line-height: 1.3;
      color: var(--color-1000);
    }}

    .faq-icon {{
      width: 24px;
      height: 24px;
      flex-shrink: 0;
      color: var(--color-700);
      transition: transform 0.25s var(--ease-out-expo), color 0.2s ease;
    }}

    .faq-item.is-open .faq-icon {{
      transform: rotate(45deg);
      color: var(--color-1000);
    }}

    .faq-answer {{
      display: none;
      padding: 0 24px 20px;
      font-size: 15px;
      line-height: 1.6;
      color: var(--color-700);
    }}

    .faq-item.is-open .faq-answer {{
      display: block;
    }}

    /* ── 06. Footer (#sec7-footer) ─────────────────────────────────────────── */
    .site-footer {{
      background-color: var(--color-0);
      border-top: 1px solid rgba(255, 255, 255, 0.06);
      padding: 64px 0 72px;
    }}

    .footer-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 48px;
      margin-bottom: 56px;
    }}

    .footer-col h3 {{
      font-size: 20px;
      font-weight: 600;
      letter-spacing: -0.6px;
      color: var(--color-1000);
      margin-bottom: 16px;
    }}

    .footer-links {{
      display: flex;
      flex-direction: column;
      gap: 2px;
    }}

    .footer-link {{
      padding: 8px 0;
      font-size: 15px;
      color: var(--color-800);
      transition: color 0.2s ease;
    }}

    .footer-link:hover {{
      color: var(--color-1000);
    }}

    .footer-bottom {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding-top: 24px;
      border-top: 1px solid rgba(255, 255, 255, 0.06);
      font-size: 13px;
      color: var(--color-600);
    }}

    /* ── Responsive Overrides ──────────────────────────────────────────────── */
    @media (max-width: 1023px) {{
      .websites-grid,
      .collections-grid {{
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }}
      .filters-bar {{
        flex-direction: column;
        align-items: stretch;
        gap: 10px;
      }}
      .filters-trailing {{
        justify-content: space-between;
      }}
      .search-box {{
        flex: 1;
      }}
      .search-input,
      .search-input:focus {{
        width: 100%;
      }}
      .faq-grid {{
        grid-template-columns: 1fr;
        gap: 32px;
      }}
      .faq-sticky {{
        position: static;
      }}
    }}

    @media (max-width: 767px) {{
      .nav-links {{
        display: none;
      }}
      .hero-title,
      .hero-subtitle,
      .faq-heading {{
        font-size: 36px;
        letter-spacing: -1px;
      }}
      .footer-grid {{
        grid-template-columns: 1fr;
        gap: 32px;
      }}
    }}

    @media (max-width: 479px) {{
      .hero-title,
      .hero-subtitle,
      .faq-heading {{
        font-size: 28px;
        letter-spacing: -0.8px;
      }}
      .section-h2 {{
        font-size: 22px;
      }}
      .websites-grid,
      .collections-grid {{
        grid-template-columns: 1fr;
      }}
    }}
  </style>
</head>
<body>
  <header class="navbar" id="sec1-navbar">
    <div class="container navbar-inner">
      <a class="brand-link" href="#top">
        <span class="brand-mark">A1</span>
        <span>AI Showcase</span>
      </a>
      <nav class="nav-links" aria-label="Primary">
        <a class="nav-link is-current" href="#gallery">Websites</a>
        <a class="nav-link" href="#collections">Collections</a>
        <a class="nav-link" href="#faq">FAQ</a>
        <a class="nav-link" href="https://github.com/{repo}/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">Submit</a>
      </nav>
      <div class="nav-actions">
        <button class="icon-btn" id="focus-search-btn" type="button" title="Search (Ctrl+K)" aria-label="Search websites">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M21 21L16.65 16.65M19 11C19 15.4183 15.4183 19 11 19C6.58172 19 3 15.4183 3 11C3 6.58172 6.58172 3 11 3C15.4183 3 19 6.58172 19 11Z"></path>
          </svg>
        </button>
        <a class="pro-cta" href="https://github.com/{repo}" target="_blank" rel="noopener">
          <span>★ Star on GitHub</span>
        </a>
      </div>
    </div>
  </header>

  <section class="hero" id="top">
    <div class="container">
      <h1 class="hero-title">The best AI-built <span class="gradient-text">websites</span></h1>
      <p class="hero-subtitle">curated in one open-source gallery.</p>
      <div class="hero-actions">
        <a class="btn-hero-primary" href="#gallery">Explore {len(sites)} live sites →</a>
        <a class="btn-hero-secondary" href="https://github.com/{repo}/blob/main/README.md#how-to-add-a-new-site" target="_blank" rel="noopener">Submit a site →</a>
      </div>
      <p class="hero-proof">{len(sites)} live demos · {len(categories)} curated categories · Downloadable .zip source archives</p>
    </div>
  </section>

  <section class="gallery-section" id="gallery">
    <div class="container">
      <nav class="filters-bar" aria-label="Filter websites">
        <div class="filter-scroll">
          <ul class="filter-list">
            {"".join(filter_buttons)}
          </ul>
        </div>
        <div class="filters-trailing">
          <div class="search-box">
            <input id="search" class="search-input" type="search" placeholder="Search sites, stack..." aria-label="Search websites" />
            <kbd class="search-kbd">Ctrl K</kbd>
          </div>
          <select id="sort-select" class="sort-select" aria-label="Sort websites">
            <option value="featured">Featured</option>
            <option value="az">Name A → Z</option>
            <option value="za">Name Z → A</option>
          </select>
        </div>
      </nav>

      <ul class="websites-grid" id="grid">
        {"".join(cards)}
      </ul>
      <p class="empty-state" id="empty">No matching websites found. Try a different search or category.</p>
    </div>
  </section>

  <section class="collections-section" id="collections">
    <div class="container">
      <div class="section-head">
        <h2 class="section-h2">Top collections</h2>
        <a class="section-link" href="#gallery" id="reset-collections">All sites ↑</a>
      </div>
      <div class="collections-grid">
        {"".join(collection_cards)}
      </div>
    </div>
  </section>

  <section class="faq-section" id="faq">
    <div class="container faq-grid">
      <div class="faq-sticky">
        <h2 class="faq-heading">Frequently asked questions</h2>
      </div>
      <div class="faq-list">
        <div class="faq-item is-open">
          <button class="faq-trigger" type="button" aria-expanded="true">
            <span>What is Awesome AI-Generated Websites?</span>
            <svg class="faq-icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M19 12.998h-6v6h-2v-6H5v-2h6v-6h2v6h6z"></path></svg>
          </button>
          <div class="faq-answer">
            An open-source showcase of production-style websites built with AI agents. Every entry includes a live hosted demo and its full downloadable source archive.
          </div>
        </div>
        <div class="faq-item">
          <button class="faq-trigger" type="button" aria-expanded="false">
            <span>Can I download and inspect the source code?</span>
            <svg class="faq-icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M19 12.998h-6v6h-2v-6H5v-2h6v-6h2v6h6z"></path></svg>
          </button>
          <div class="faq-answer">
            Yes. Every card has a direct Download .zip button pointing to the source archive in the GitHub repository under the MIT License.
          </div>
        </div>
        <div class="faq-item">
          <button class="faq-trigger" type="button" aria-expanded="false">
            <span>How can I submit my own AI-generated site?</span>
            <svg class="faq-icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M19 12.998h-6v6h-2v-6H5v-2h6v-6h2v6h6z"></path></svg>
          </button>
          <div class="faq-answer">
            Package your project into archives/ and add an entry to sites.json following CONTRIBUTING.md, then open a pull request on GitHub.
          </div>
        </div>
      </div>
    </div>
  </section>

  <footer class="site-footer" id="sec7-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-col">
          <h3>Pages</h3>
          <div class="footer-links">
            <a class="footer-link" href="#gallery">All websites</a>
            <a class="footer-link" href="#collections">Collections</a>
            <a class="footer-link" href="#faq">FAQ</a>
            <a class="footer-link" href="https://github.com/{repo}/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">Submit a site</a>
          </div>
        </div>
        <div class="footer-col">
          <h3>Categories</h3>
          <div class="footer-links">
            {footer_cat_links}
          </div>
        </div>
        <div class="footer-col">
          <h3>Repository</h3>
          <div class="footer-links">
            <a class="footer-link" href="https://github.com/{repo}" target="_blank" rel="noopener">GitHub Repo</a>
            <a class="footer-link" href="https://github.com/{repo}/blob/main/docs/AGENT_GUIDE.md" target="_blank" rel="noopener">Agent Guide</a>
            <a class="footer-link" href="https://github.com/{repo}/blob/main/LICENSE" target="_blank" rel="noopener">MIT License</a>
          </div>
        </div>
      </div>
      <div class="footer-bottom">
        <span>Maintained in <a href="https://github.com/{repo}" target="_blank" rel="noopener" style="color:var(--color-900);">{repo}</a></span>
        <span>{len(sites)} curated AI-generated websites</span>
      </div>
    </div>
  </footer>

  <script>
    const searchInput = document.getElementById('search');
    const focusSearchBtn = document.getElementById('focus-search-btn');
    const sortSelect = document.getElementById('sort-select');
    const grid = document.getElementById('grid');
    const pills = document.querySelectorAll('.filter-pill');
    const items = Array.from(document.querySelectorAll('.website-item'));
    const empty = document.getElementById('empty');
    let activeCat = 'all';

    function setActiveCategory(cat) {{
      activeCat = cat;
      pills.forEach(p => {{
        const active = p.dataset.cat === cat;
        p.classList.toggle('is-active', active);
        if (active) {{
          p.scrollIntoView({{ behavior: 'smooth', block: 'nearest', inline: 'center' }});
        }}
      }});
      filterCards();
    }}

    function filterCards() {{
      const q = searchInput.value.trim().toLowerCase();
      let visible = 0;
      items.forEach(item => {{
        const matchesCat = activeCat === 'all' || item.dataset.cat === activeCat;
        const matchesQuery = !q || item.dataset.search.includes(q);
        const show = matchesCat && matchesQuery;
        item.classList.toggle('is-hidden', !show);
        if (show) visible++;
      }});
      empty.style.display = visible === 0 ? 'block' : 'none';
    }}

    function sortCards() {{
      const mode = sortSelect.value;
      const sorted = [...items].sort((a, b) => {{
        if (mode === 'az') return a.dataset.name.localeCompare(b.dataset.name);
        if (mode === 'za') return b.dataset.name.localeCompare(a.dataset.name);
        return Number(a.dataset.index) - Number(b.dataset.index);
      }});
      sorted.forEach(el => grid.appendChild(el));
    }}

    pills.forEach(pill => {{
      pill.addEventListener('click', () => setActiveCategory(pill.dataset.cat));
    }});

    document.querySelectorAll('[data-collection]').forEach(card => {{
      card.addEventListener('click', () => {{
        setActiveCategory(card.dataset.collection);
        document.getElementById('gallery').scrollIntoView({{ behavior: 'smooth' }});
      }});
    }});

    document.querySelectorAll('[data-footer-cat]').forEach(link => {{
      link.addEventListener('click', () => setActiveCategory(link.dataset.footerCat));
    }});

    document.getElementById('reset-collections').addEventListener('click', () => setActiveCategory('all'));
    searchInput.addEventListener('input', filterCards);
    sortSelect.addEventListener('change', sortCards);

    focusSearchBtn.addEventListener('click', () => {{
      document.getElementById('gallery').scrollIntoView({{ behavior: 'smooth' }});
      setTimeout(() => searchInput.focus(), 200);
    }});

    document.addEventListener('keydown', (e) => {{
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {{
        e.preventDefault();
        searchInput.focus();
      }} else if (e.key === 'Escape' && document.activeElement === searchInput) {{
        searchInput.value = '';
        filterCards();
        searchInput.blur();
      }}
    }});

    document.querySelectorAll('.faq-trigger').forEach(btn => {{
      btn.addEventListener('click', () => {{
        const item = btn.closest('.faq-item');
        const isOpen = item.classList.toggle('is-open');
        btn.setAttribute('aria-expanded', String(isOpen));
      }});
    }});
  </script>
</body>
</html>
"""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "index.html").write_text(page, encoding="utf-8")
    (OUT_DIR / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Generated {OUT_DIR / 'index.html'} with {len(sites)} sites.")


if __name__ == "__main__":
    build_gallery()
