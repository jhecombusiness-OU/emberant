# Emberante Review Gallery — classroom SEO demo

A polished, responsive, static review gallery with 100 **fictional** examples. Open `index.html` directly or publish the folder on GitHub Pages. No framework, package manager, API key, or build step is required to deploy the included page.

## Deploy on GitHub Pages

1. Create a public GitHub repository and upload **the contents of this folder** to the repository root (`index.html`, `assets/`, `reviews.json`, and `scripts/`). GitHub accepts a ZIP only when you extract it first.
2. In the repository, open **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, select `main` and `/ (root)`, then save.
4. Open the Pages URL GitHub provides. It may take a few minutes to appear.

The site uses relative paths and works at either `username.github.io` or `username.github.io/repository-name/`.

## What this demonstrates

- Crawlable server-independent HTML: all 100 review cards are present in `index.html` before JavaScript runs.
- One clear H1, descriptive H2/H3 hierarchy, a relevant title and meta description, descriptive image alt text, native `<time>` elements, and a mobile-friendly layout.
- Functional search, category and rating filters, sorting, a result count, and progressive "show more" presentation. Without JavaScript, the reviews remain readable.
- Direct product photography links for three products, plus optimized local editorial images in `assets/`. Images served from `emberante.store` need an internet connection and may change if the source store changes.
- `reviews.json` is the editable data export; `scripts/build.py` produces the static `index.html` from the source copy and template.

## Important distinction

The names, locations, dates, ratings and text are **invented solely for the school exercise**. They are labeled on the page and must not be presented as real customers, verified purchases or evidence of product performance. The page intentionally contains no `Review` or `AggregateRating` structured data. Google's review documentation disallows fake reviews in visible pages and structured data: https://developers.google.com/search/docs/appearance/structured-data/review-snippet

If the exercise later uses authentic customer feedback with consent, replace the sample data, remove the demo labels, verify image rights and product facts, and then assess structured data against the current search guidelines. Do not copy the invented reviews into a live store.

## Editing

Edit `scripts/build.py` (the `COPY` entries, names, locations and products), then regenerate:

```bash
python3 scripts/build.py
```

Commit the regenerated `index.html` and `reviews.json`. The included reviews use varied 3–5 star ratings and mention relevant limitations such as the separate power bank. This is intentional: a useful review explains context, not just praise.

## Project map

| File | Purpose |
| --- | --- |
| `index.html` | Ready-to-publish, static page with all 100 review cards |
| `assets/style.css` | Responsive visual design |
| `assets/app.js` | Search, filtering, sorting and pagination |
| `assets/cozy-editorial.jpg` | Local editorial hero photo |
| `assets/warmth-detail.jpg` | Optional local detail photo for further customization |
| `reviews.json` | Fictional sample dataset |
| `scripts/build.py` and `scripts/template.html` | Rebuild source |

Product photography is referenced from Emberante's public CDN for this branded classroom concept. Hosting or reuse rights should be confirmed by the project owner before broader publication.
