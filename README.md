# Pocket FM stories — Deepak Kushwaha

Static site listing Deepak Kushwaha's Hindi audio series on Pocket FM.
Live at https://prayagi-store-and-services.github.io/pocketfm/

## Updating "आज के एपिसोड में"

Edit `data/latest.json` only. One row per story: `episode`, `date` (YYYY-MM-DD), `title`, `teaser`, `link`.
Pages pick the change up on the next visit (they read this file at load), so no page edit or rebuild is needed.
Run `python3 build-pages.py` only when the static (pre-rendered) text should be refreshed too.

## Adding a new story

1. Add a row to `data/latest.json`.
2. Copy a story page folder and change the text, or re-run `build-pages.py` after adding the story to `STORIES`.
3. Add the URL to `sitemap.xml` and `llms.txt`, and a card to `index.html`.
