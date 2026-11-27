# AI Agent Workflow Guide — Batch Adding New Sites

Use this guide whenever adding a new batch of `.zip` websites to **`awesome-ai-generated-websites`** without downloading existing `archives/*.zip` files to local disk.

---

## 1. Sparse Clone (Zero Old Archives Downloaded)

If the repo is not on disk yet, clone only the metadata and scripts (~50 KB):

```bash
git clone --depth=1 --filter=blob:none --sparse https://github.com/Namra7-x/awesome-ai-generated-websites.git
cd awesome-ai-generated-websites
git sparse-checkout set --no-cone '/*' '!archives/'
```

---

## 2. Add New `.zip` Archives

1. Place the new `.zip` files into `archives/` using clean lowercase `kebab-case` names (e.g., `archives/my-new-site.zip`).
2. Inspect each new `.zip` **without extracting it** (using Python `zipfile`) to get:
   - Page `<title>` from `index.html`
   - Tech stack from `package.json`
   - Any missing relative imports or empty image assets (if a zip has 0 images, populate `src/assets/images.ts` or missing image imports with verified HTTP 200 Unsplash URLs matching the site's theme).
3. **Do not extract `.zip` files locally** — `scripts/build_sites.py` and `.github/workflows/deploy.yml` extract, repair `public/` asset paths (`rewrite_public_paths`), install dependencies, and build all sites on GitHub Actions runners.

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
     "zip": "archives/my-new-site.zip"
   }
   ```
2. Add matching rows under the appropriate category tables in `README.md`, and update the `Curated_Sites` badge count at the top of `README.md`.
3. Validate `sites.json` and `scripts/generate_gallery.py` syntax before pushing (`python -m py_compile scripts/generate_gallery.py scripts/build_sites.py`).

---

## 4. Commit & Push

Because `archives/` is excluded from sparse checkout, use `--sparse` when staging new `.zip` files:

```bash
git add --sparse archives/ sites.json README.md
git commit -m "feat: add <count> new AI-generated websites"
git push origin main
```

GitHub Actions (`.github/workflows/deploy.yml`) will automatically rebuild the showcase gallery and publish all live URLs to `https://namra7-x.github.io/awesome-ai-generated-websites/<slug>/`.

Once pushed, the local folder can be safely deleted to keep disk usage at 0 MB.
