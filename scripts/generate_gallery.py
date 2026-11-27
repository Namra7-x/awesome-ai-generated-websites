"""Generate the GitHub Pages showcase index.html from sites.json."""

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "sites.json"
OUT_DIR = ROOT / "_site"


def build_gallery() -> None:
    """Read sites.json and render a searchable, filterable showcase page."""
    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    repo = data["repo"]
    sites = data["sites"]

    categories = []
    for site in sites:
        cat = site["category"]
        if cat not in categories:
            categories.append(cat)

    filter_buttons = ['<button class="pill active" data-cat="all">All ({})</button>'.format(len(sites))]
    for cat in categories:
        count = sum(1 for s in sites if s["category"] == cat)
        esc_cat = html.escape(cat)
        filter_buttons.append(
            f'<button class="pill" data-cat="{esc_cat}">{esc_cat} ({count})</button>'
        )

    cards = []
    for site in sites:
        slug = html.escape(site["slug"])
        name = html.escape(site["name"])
        tagline = html.escape(site["tagline"])
        cat = html.escape(site["category"])
        zip_path = html.escape(site["zip"])
        stack_tags = "".join(
            f'<span class="tag">{html.escape(t)}</span>' for t in site.get("stack", [])
        )
        search_blob = html.escape(
            f'{site["name"]} {site["tagline"]} {site["category"]} {" ".join(site.get("stack", []))}'.lower()
        )
        raw_zip_url = f"https://github.com/{repo}/raw/main/{zip_path}"
        cards.append(
            f"""
        <article class="card" data-cat="{cat}" data-search="{search_blob}">
          <div class="card-top">
            <span class="badge">{cat}</span>
            <span class="slug">/{slug}/</span>
          </div>
          <h2>{name}</h2>
          <p>{tagline}</p>
          <div class="tags">{stack_tags}</div>
          <div class="actions">
            <a class="btn primary" href="./{slug}/" target="_blank" rel="noopener">Live Demo ↗</a>
            <a class="btn secondary" href="{raw_zip_url}" target="_blank" rel="noopener">Download .zip</a>
          </div>
        </article>"""
        )

    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Awesome AI-Generated Websites — Live Showcase</title>
  <meta name="description" content="A curated collection of {len(sites)} stunning websites built by AI agents, with live demos and downloadable source archives." />
  <style>
    :root {{
      --bg: #0b0f17;
      --surface: #121826;
      --surface-hover: #182133;
      --border: #232d42;
      --text: #eef2ff;
      --muted: #9aa7bd;
      --accent: #6366f1;
      --accent-hover: #4f46e5;
      --badge-bg: rgba(99, 102, 241, 0.14);
      --badge-text: #a5b4fc;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
      background: radial-gradient(circle at top, #151c2e 0%, var(--bg) 55%);
      color: var(--text);
      min-height: 100vh;
    }}
    .container {{
      max-width: 1160px;
      margin: 0 auto;
      padding: 40px 20px 72px;
    }}
    header {{
      text-align: center;
      margin-bottom: 36px;
    }}
    .eyebrow {{
      display: inline-block;
      padding: 6px 12px;
      border-radius: 999px;
      background: var(--badge-bg);
      color: var(--badge-text);
      font-size: 13px;
      font-weight: 600;
      margin-bottom: 14px;
      border: 1px solid rgba(165, 180, 252, 0.2);
    }}
    h1 {{
      margin: 0 0 12px;
      font-size: clamp(1.9rem, 4vw, 2.9rem);
      letter-spacing: -0.02em;
    }}
    header p {{
      margin: 0 auto 22px;
      max-width: 660px;
      color: var(--muted);
      line-height: 1.6;
      font-size: 1.05rem;
    }}
    .header-links {{
      display: flex;
      justify-content: center;
      gap: 12px;
      flex-wrap: wrap;
    }}
    .controls {{
      display: flex;
      flex-direction: column;
      gap: 14px;
      margin-bottom: 28px;
    }}
    .search-wrap {{
      display: flex;
      justify-content: center;
    }}
    #search {{
      width: 100%;
      max-width: 520px;
      padding: 12px 16px;
      border-radius: 10px;
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--text);
      font-size: 15px;
      outline: none;
    }}
    #search:focus {{
      border-color: var(--accent);
      box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.2);
    }}
    .pills {{
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 8px;
    }}
    .pill {{
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--muted);
      padding: 7px 14px;
      border-radius: 999px;
      cursor: pointer;
      font-size: 13px;
      font-weight: 500;
      transition: all 0.15s ease;
    }}
    .pill:hover {{
      color: var(--text);
      border-color: #364563;
    }}
    .pill.active {{
      background: var(--accent);
      border-color: var(--accent);
      color: #fff;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(310px, 1fr));
      gap: 18px;
    }}
    .card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 20px;
      display: flex;
      flex-direction: column;
      transition: transform 0.15s ease, border-color 0.15s ease, background 0.15s ease;
    }}
    .card:hover {{
      transform: translateY(-2px);
      border-color: #3a4968;
      background: var(--surface-hover);
    }}
    .card.hidden {{
      display: none;
    }}
    .card-top {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      margin-bottom: 12px;
    }}
    .badge {{
      font-size: 12px;
      font-weight: 600;
      padding: 4px 10px;
      border-radius: 999px;
      background: var(--badge-bg);
      color: var(--badge-text);
    }}
    .slug {{
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 12px;
      color: var(--muted);
    }}
    .card h2 {{
      margin: 0 0 8px;
      font-size: 1.2rem;
    }}
    .card p {{
      margin: 0 0 16px;
      color: var(--muted);
      font-size: 0.94rem;
      line-height: 1.5;
      flex: 1;
    }}
    .tags {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-bottom: 16px;
    }}
    .tag {{
      font-size: 11px;
      padding: 3px 8px;
      border-radius: 6px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid var(--border);
      color: var(--muted);
    }}
    .actions {{
      display: flex;
      gap: 10px;
    }}
    .btn {{
      flex: 1;
      text-align: center;
      text-decoration: none;
      padding: 9px 12px;
      border-radius: 8px;
      font-size: 13.5px;
      font-weight: 600;
      transition: background 0.15s ease, border-color 0.15s ease;
    }}
    .btn.primary {{
      background: var(--accent);
      color: #fff;
    }}
    .btn.primary:hover {{
      background: var(--accent-hover);
    }}
    .btn.secondary {{
      background: transparent;
      color: var(--text);
      border: 1px solid var(--border);
    }}
    .btn.secondary:hover {{
      border-color: #4a5c80;
    }}
    .empty {{
      text-align: center;
      color: var(--muted);
      padding: 40px 0;
      display: none;
    }}
    footer {{
      text-align: center;
      margin-top: 48px;
      color: var(--muted);
      font-size: 13px;
    }}
    footer a {{
      color: var(--badge-text);
      text-decoration: none;
    }}
  </style>
</head>
<body>
  <div class="container">
    <header>
      <span class="eyebrow">Curated AI Web Showcase • {len(sites)} Live Sites</span>
      <h1>Awesome AI-Generated Websites</h1>
      <p>
        Explore a curated collection of modern, production-style websites built by AI agents.
        Browse live demos right in your browser or download any source archive.
      </p>
      <div class="header-links">
        <a class="btn primary" style="flex:0 0 auto; padding:10px 18px;" href="https://github.com/{repo}" target="_blank" rel="noopener">★ Star on GitHub</a>
        <a class="btn secondary" style="flex:0 0 auto; padding:10px 18px;" href="https://github.com/{repo}/blob/main/README.md#how-to-add-a-new-site" target="_blank" rel="noopener">+ Add a Site</a>
      </div>
    </header>

    <section class="controls">
      <div class="search-wrap">
        <input id="search" type="search" placeholder="Search by name, category, or stack (e.g. Portfolio, EdTech, Tailwind)..." />
      </div>
      <div class="pills">
        {"".join(filter_buttons)}
      </div>
    </section>

    <main class="grid" id="grid">
      {"".join(cards)}
    </main>
    <p class="empty" id="empty">No matching websites found. Try a different search or category.</p>

    <footer>
      Maintained in <a href="https://github.com/{repo}" target="_blank" rel="noopener">{repo}</a> • MIT License
    </footer>
  </div>

  <script>
    const searchInput = document.getElementById('search');
    const pills = document.querySelectorAll('.pill');
    const cards = document.querySelectorAll('.card');
    const empty = document.getElementById('empty');
    let activeCat = 'all';

    function filterCards() {{
      const q = searchInput.value.trim().toLowerCase();
      let visible = 0;
      cards.forEach(card => {{
        const matchesCat = activeCat === 'all' || card.dataset.cat === activeCat;
        const matchesQuery = !q || card.dataset.search.includes(q);
        const show = matchesCat && matchesQuery;
        card.classList.toggle('hidden', !show);
        if (show) visible++;
      }});
      empty.style.display = visible === 0 ? 'block' : 'none';
    }}

    pills.forEach(pill => {{
      pill.addEventListener('click', () => {{
        pills.forEach(p => p.classList.remove('active'));
        pill.classList.add('active');
        activeCat = pill.dataset.cat;
        filterCards();
      }});
    }});

    searchInput.addEventListener('input', filterCards);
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
