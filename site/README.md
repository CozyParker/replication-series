# Website

Built from the paper folders. Needs Python and `pip install markdown==3.7`.

- `python site/build.py --draft` builds every paper with a draft notice.
- `python site/build.py` builds only papers marked published, and stops if a `[[gap]]` is unfilled.

To add a paper: copy `site.json` from another paper folder into the new one, change its values, and set `published` to true when the post is live. The numbers and the grade come from `05_comparison.csv` and the chart's source file; the text comes from `06_writeup.md`.

To add macro posts: `python site/import_macro.py <macro-tracker folder>`. It copies only posts that are published, audited and approved, without internal notes. Then build again.

To correct a published replication: change the text, set `updated_date` in its `site.json`, and add `{"date": "YYYY-MM-DD", "text": "What changed"}` to `corrections`.

A share image for a page is `site/assets/card-<slug>.png` (1200 x 630); without one, the home image is used.

To go live: set Pages to deploy from GitHub Actions in the repository settings, then run the "Publish website" workflow by hand.
