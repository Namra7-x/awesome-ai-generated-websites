# Contributing to Awesome AI-Generated Websites

Thank you for your interest in contributing! We welcome high-quality websites created by AI agents that showcase strong UI/UX, clean responsive layouts, and working builds.

## Submission Guidelines

1. **Fork** this repository and create a new branch.
2. Package your Vite/React source project as a `.zip` archive (without `node_modules` or `dist/`) using a lowercase kebab-case filename (e.g., `my-site.zip`).
3. Host the `.zip` asset in the [`archives` GitHub Release](https://github.com/Namra7-x/awesome-ai-generated-websites/releases/tag/archives) (or attach it in your Pull Request so maintainers can upload it to the Release).
4. Register the site in `sites.json` with its `slug`, `name`, `tagline`, `category`, `stack`, and Release `zip` URL:
   ```json
   {
     "slug": "my-site",
     "name": "My Site",
     "tagline": "Concise 1-line description.",
     "category": "Portfolio & Studio",
     "stack": ["React", "Tailwind CSS", "Vite"],
     "zip": "https://github.com/Namra7-x/awesome-ai-generated-websites/releases/download/archives/my-site.zip"
   }
   ```
5. Add a matching row under the appropriate category in `README.md`.
6. Ensure the project builds cleanly with `npm install && npx vite build`.
7. Open a **Pull Request** with a brief description of the AI agent/workflow used to generate the site.
