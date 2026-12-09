# Emberante Reviews

Static review gallery built from the 244 records in `source-reviews.json`, supplied as a Shopify export. Six products, filter/search/sort, and crawlable cards. Rebuild with `python3 scripts/build.py`. The public page contains no school or placeholder copy.

## Review submission

The form POSTs to `/api/reviews`. The Vercel function validates the payload and writes each accepted review as a private JSON blob under `pending-reviews/`. Only a successful private storage write returns HTTP 202 and the moderation message. Failed writes show an error and preserve form inputs. Submissions do not publish automatically; review and approval is a separate workflow.

Connect a **private Vercel Blob store** to this project before deploying to accept submissions. Vercel injects the required credentials for the connected store. Install dependencies from `package.json` during deployment. Test one submission and inspect the private Blob store before sharing the form. Do not treat pending reviews as verified purchases.

The 244 export records have no customer photo or verified-purchase flag. The page shows their supplied names, locations, dates, ratings and texts without adding either claim. Confirm consent for displaying those fields publicly. The MegaZip tile uses a generated editorial image; replace it with an approved product photo if accuracy is important.

## Deployment

Vercel serves `index.html` from the repository root and `/api/reviews` as a Node function. Connect Blob in the project Storage dashboard. Review data is static until `source-reviews.json` is updated and the build script rerun. No `Review` or `AggregateRating` structured data is emitted.
