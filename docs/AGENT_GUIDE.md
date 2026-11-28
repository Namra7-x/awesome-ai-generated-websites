# AI Agent Workflow Guide — Batch Adding New Sites

Use this guide whenever adding a new batch of `.zip` websites to **`awesome-ai-generated-websites`**. All `.zip` archives are stored in the [`archives` GitHub Release](https://github.com/Namra7-x/awesome-ai-generated-websites/releases/tag/archives) so the Git repository stays lightweight (< 1 MB).

---

## 1. Clone the Lightweight Repo

```bash
git clone --depth=1 https://github.com/Namra7-x/awesome-ai-generated-websites.git
cd awesome-ai-generated-websites
```

---

## 2. Upload New `.zip` Archives to the `archives` Release

1. Prepare each `.zip` file using clean lowercase `kebab-case` names (e.g., `my-new-site.zip`), without `node_modules/` or `dist/`.
2. Inspect each new `.zip` (using Python `zipfile`) to verify:
   - Page `<title>` from `index.html`
   - Tech stack from `package.json`
   - Any missing relative imports or empty image assets.
3. Upload the new `.zip` file(s) to the `archives` GitHub Release:
   ```bash
   gh release upload archives path/to/my-new-site.zip --clobber
   ```
4. **Do not extract or commit `.zip` files into Git** — `scripts/build_sites.py` downloads each archive from its Release URL during GitHub Actions builds.

---

## 3. Update Manifest & README

1. Add each new site to `sites.json`:
   ```json
   {
     "slug": "my-new-site",
     "name": "My New Site",
     "tagline": "Concise 1-line description of the site.",
     "category": "Portfolio & Studio",
     "stack": ["React", "Tailwind CSS", "Vite"],
     "zip": "https://github.com/Namra7-x/awesome-ai-generated-websites/releases/download/archives/my-new-site.zip"
   }
   ```
2. Add matching rows under the appropriate category tables in `README.md`, and update the `Curated_Sites` badge count at the top of `README.md`.
3. Validate `sites.json`, `scripts/generate_gallery.py`, and `scripts/build_sites.py` before pushing:
   ```bash
   python -m py_compile scripts/generate_gallery.py scripts/build_sites.py scripts/capture_previews.py
   ```

---

## 4. Commit & Push

```bash
git add sites.json README.md
git commit -m "feat: add <count> new AI-generated websites"
git push origin main
```

GitHub Actions (`.github/workflows/deploy.yml`) will automatically download the Release archives, build all sites, capture Playwright preview screenshots, generate the showcase gallery, and publish to `https://namra7-x.github.io/awesome-ai-generated-websites/`.
