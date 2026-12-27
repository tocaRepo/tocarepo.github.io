# Maintaining the catalogue

The published site is static. Run commands from the repository root. Serve the root with `python3 -m http.server 8000 --bind 127.0.0.1` so root-relative links work.

Edit `_build/catalog.json` for app text, store package IDs, categories, search aliases and screenshot captions. Keys are URL slugs. The first category determines the breadcrumb. Set `listed` to false to keep a landing page outside the Play catalogue. Edit `FEATURED`, genre introductions, shared markup and metadata in `_build/build.py`. Styles and interactions live in `assets/site.css` and `assets/site.js`.

Run `python3 -B _build/build.py` to regenerate the HTML, sitemap and robots file. This leaves legal files and original logos alone. Review the diff before publishing. Run `python3 -B _build/check.py` for offline checks of internal links, metadata and store destinations. Both scripts use the Python standard library.

## Art

Use the Android package and launcher configuration in each app repository to identify the matching artwork. The website uses WebP copies under `assets/icons/<slug>.webp`, optional banners at `assets/media/<slug>.webp`, and numbered portrait screenshots at `assets/media/<slug>-1.webp` and so on. The catalogue contains one caption per screenshot. Keep the image order and captions in sync. No store scrape is needed.

- Run `python3 -B _build/previews.py` after changing gallery art. It uses ImageMagick's convert to produce the smaller gallery and banner variants.
- Run `python3 -B _build/share.py` after changing titles, genres or icons. Python Playwright and Chromium generate the 1200 × 630 social cards locally.
- The landscape is the original homepage concept artwork. The Plus Jakarta Sans font license is in `assets/fonts/LICENSE.txt`.

## After deployment

Check redirects and HTTPS on the custom domain, inspect representative URLs and submit the sitemap in Google Search Console. Compare impressions, queries and clicks by page. The local `playstore-click` DOM event contains a package ID and page path. It has no persistent storage or external receiver. Measuring outbound clicks requires an approved analytics integration. Clicks alone do not establish installs.
