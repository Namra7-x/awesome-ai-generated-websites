<div align="center">

# 🌐 Awesome AI-Generated Websites [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![Live Showcase](https://img.shields.io/badge/Live_Showcase-GitHub_Pages-6366f1?style=for-the-badge&logo=github)](https://namra7-x.github.io/awesome-ai-generated-websites/)
[![Sites Count](https://img.shields.io/badge/Curated_Sites-12-10b981?style=for-the-badge)](./sites.json)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](./LICENSE)

**A curated, searchable showcase of modern websites designed & built by AI agents — complete with live interactive demos and downloadable source archives.**

[🚀 **Browse Live Showcase**](https://namra7-x.github.io/awesome-ai-generated-websites/) • [📂 **Explore Archives**](./archives) • [➕ **Add a New Site**](#how-to-add-a-new-site)

</div>

---

## Table of Contents

- [Live Showcase](#live-showcase)
- [Curated Websites](#curated-websites)
  - [Portfolio & Studio](#portfolio--studio)
  - [SaaS & EdTech](#saas--edtech)
  - [E-Commerce & Brand](#e-commerce--brand)
  - [Travel & Lifestyle](#travel--lifestyle)
  - [Gaming & Interactive](#gaming--interactive)
  - [Media & Community](#media--community)
- [Run Any Site Locally](#run-any-site-locally)
- [How to Add a New Site](#how-to-add-a-new-site)
- [Contributing](#contributing)
- [License](#license)

---

## Live Showcase

Every website in this repository is **automatically built and deployed to GitHub Pages** via [GitHub Actions](./.github/workflows/deploy.yml) — keeping the repository lightweight with `.zip` archives while giving every project a fast, permanent live URL.

👉 **[Open the Interactive Search & Filter Gallery](https://namra7-x.github.io/awesome-ai-generated-websites/)**

---

## Curated Websites

### Portfolio & Studio

| Website | Description | Stack | Live Demo | Source |
| :--- | :--- | :--- | :---: | :---: |
| **Bejaman — Nudge Folio** | Product designer portfolio in Chicago with clean editorial layout. | React, TypeScript, Vite | [Live Demo](https://namra7-x.github.io/awesome-ai-generated-websites/bejaman/) | [bejaman.zip](./archives/bejaman.zip) |
| **Kai Mercer Studio** | Digital design studio & interactive portfolio showcase. | React, TypeScript, Vite | [Live Demo](https://namra7-x.github.io/awesome-ai-generated-websites/kai-mercer/) | [kai-mercer.zip](./archives/kai-mercer.zip) |
| **Dsgners®** | Online platform and community showcase for modern designers. | React, Tailwind CSS, Vite | [Live Demo](https://namra7-x.github.io/awesome-ai-generated-websites/dsgners/) | [dsgners.zip](./archives/dsgners.zip) |

### SaaS & EdTech

| Website | Description | Stack | Live Demo | Source |
| :--- | :--- | :--- | :---: | :---: |
| **Studify** | Learn Smarter. Grow Faster. Succeed Anywhere — modern EdTech platform. | React, Tailwind CSS, Vite | [Live Demo](https://namra7-x.github.io/awesome-ai-generated-websites/studify/) | [studify.zip](./archives/studify.zip) |
| **Moondu** | Create new experiences with ways of perfect learning. | React, Tailwind CSS, Vite | [Live Demo](https://namra7-x.github.io/awesome-ai-generated-websites/moondu/) | [moondu.zip](./archives/moondu.zip) |
| **Carbon** | Level up your aesthetic experiments — sleek creative tool landing page. | React, Tailwind CSS, Vite | [Live Demo](https://namra7-x.github.io/awesome-ai-generated-websites/carbon/) | [carbon.zip](./archives/carbon.zip) |

### E-Commerce & Brand

| Website | Description | Stack | Live Demo | Source |
| :--- | :--- | :--- | :---: | :---: |
| **Sippa** | A new standard of freshness in every sip — beverage brand storefront. | React, Tailwind CSS, Vite | [Live Demo](https://namra7-x.github.io/awesome-ai-generated-websites/sippa/) | [sippa.zip](./archives/sippa.zip) |
| **Family Industries** | Merch Redefined — bold custom apparel and merch landing page. | React, Tailwind CSS, Vite | [Live Demo](https://namra7-x.github.io/awesome-ai-generated-websites/family-industries/) | [family-industries.zip](./archives/family-industries.zip) |

### Travel & Lifestyle

| Website | Description | Stack | Live Demo | Source |
| :--- | :--- | :--- | :---: | :---: |
| **Roamkind** | Extraordinary journeys, made personal — luxury travel experience. | React, TypeScript, Vite | [Live Demo](https://namra7-x.github.io/awesome-ai-generated-websites/roamkind/) | [roamkind.zip](./archives/roamkind.zip) |

### Gaming & Interactive

| Website | Description | Stack | Live Demo | Source |
| :--- | :--- | :--- | :---: | :---: |
| **Star Cats** | Tap to earn beyond the stars — playful cosmic web game showcase. | React, Tailwind CSS, Vite | [Live Demo](https://namra7-x.github.io/awesome-ai-generated-websites/star-cats/) | [star-cats.zip](./archives/star-cats.zip) |

### Media & Community

| Website | Description | Stack | Live Demo | Source |
| :--- | :--- | :--- | :---: | :---: |
| **The Round Up** | Pretty Little Marketer — curated editorial marketing hub. | React, Tailwind CSS, Vite | [Live Demo](https://namra7-x.github.io/awesome-ai-generated-websites/the-round-up/) | [the-round-up.zip](./archives/the-round-up.zip) |
| **amaeya** | Empowering conversations that humanize our world. | React, Tailwind CSS, Vite | [Live Demo](https://namra7-x.github.io/awesome-ai-generated-websites/amaeya/) | [amaeya.zip](./archives/amaeya.zip) |

---

## Run Any Site Locally

1. Download any `.zip` from [`archives/`](./archives) (or clone the repo).
2. Unzip the site you want to inspect and start the dev server:

```bash
unzip archives/bejaman.zip -d bejaman
cd bejaman
npm install
npm run dev
```

---

## How to Add a New Site

This repo is built to scale cleanly as you collect more AI-generated websites:

1. Place your new Vite/React `.zip` archive inside [`archives/`](./archives) (for example, `archives/my-new-site.zip`).
2. Add an entry to [`sites.json`](./sites.json):
   ```json
   {
     "slug": "my-new-site",
     "name": "My New Site",
     "tagline": "Short description of what the site does.",
     "category": "Portfolio & Studio",
     "stack": ["React", "Tailwind CSS", "Vite"],
     "zip": "archives/my-new-site.zip"
   }
   ```
3. Add a row to `README.md` and push to `main`.
4. GitHub Actions will automatically build and publish the new live demo at `https://namra7-x.github.io/awesome-ai-generated-websites/my-new-site/`.

---

## Contributing

Contributions, new AI-generated site archives, and UI improvements to the showcase gallery are always welcome! Feel free to open a Pull Request or an Issue.

## License

This project is licensed under the [MIT License](./LICENSE).
