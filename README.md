# emberante.review — Public Customer Feedback Archive

Static, plain-text customer feedback log and order verification archive for `emberante.store`. Open `index.html` directly or publish the repository root on GitHub Pages / Cloudflare Pages.

## Deploy

1. Push `index.html`, `assets/`, `reviews.json`, and `scripts/` to the repository root.
2. Enable **GitHub Pages** from `main` / `(root)` or connect the repository to Cloudflare Pages / Netlify.

## Architecture

- **Crawlable static HTML:** All 100 entries are rendered directly inside `index.html` so search engines index every review without executing JavaScript.
- **Open top-of-page submission form:** Visitors can post new reviews directly at the top of the page. Entries with a valid order number receive a `Verified Order` badge; entries without one are tagged `Unverified` and saved locally via `localStorage` (ready to wire to a webhook or KV endpoint).
- **Zero-clutter clinical layout:** White background (`#FFFFFF`), `1px` gray dividers, system UI font stack, trust score index, star breakdown bars, and verified/rating filters.

## Rebuilding static HTML

Edit `scripts/build.py` or `scripts/template.html` and run:

```bash
python3 scripts/build.py
```

This regenerates both `index.html` and `reviews.json`.
