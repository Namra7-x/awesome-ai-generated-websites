# Contributing to Awesome AI-Generated Websites

Thank you for your interest in contributing! We welcome high-quality websites created by AI agents that showcase strong UI/UX, clean responsive layouts, and working builds.

## Submission Guidelines

1. **Fork** this repository and create a new branch.
2. Add your Vite/React `.zip` source archive (without `node_modules`) to the `archives/` folder using a lowercase kebab-case filename (e.g., `archives/my-site.zip`).
3. Register the site in `sites.json` with its `slug`, `name`, `tagline`, `category`, `stack`, and `zip` path.
4. Add a matching row under the appropriate category in `README.md`.
5. Ensure the project builds cleanly with `npm install && npx vite build`.
6. Open a **Pull Request** with a brief description of the AI agent/workflow used to generate the site.
