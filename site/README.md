# Website

Built from the paper folders. Needs Python and `pip install markdown==3.7`.

- `python site/build.py --draft` builds every paper with a draft notice.
- `python site/build.py` builds only papers marked published, and stops if a `[[gap]]` is unfilled.

To add a paper: copy `site.json` from another paper folder into the new one, change its values, and set `published` to true when the post is live. The numbers and the grade come from `05_comparison.csv` and the chart's source file; the text comes from `06_writeup.md`.

The graphics on a paper's page and on the home page come from the `visuals` part of its `site.json` and four result tables: `robustness.csv`, `leave_one_country_out.csv`, `site_counts.csv` and the comparison. Without `visuals`, the page shows only the estimate chart. Drawings are SVG files in `site/art/`, named in `visuals.art` or after an indicator's `slug`. Titles in `visuals` are written by hand, so check them against the tables. On a page with several charts, tabs show one at a time (`.tabs` and `.panel` in `site.js`). Long text folds; `KEEP_OPEN` in `build.py` lists the sections that start open. Everything opens for printing. The typeface is Schibsted Grotesk, under the SIL Open Font License.

To add a dataset guide: make a folder in `guides/` with `guide.json`, `guide.md`, the check script and its result tables, and set `published` to true when Varun has approved it. In `guide.md`, each `###` heading under `## Steps` becomes one tab; the other `##` sections fold. The last paragraph is the note at the foot of the page. The chart in `{{chart}}` is drawn by `rows_chart` in `build.py`, which reads the first guide's table; another guide needs its own.

To add macro posts: `python site/import_macro.py <macro-tracker folder>`. It copies only posts that are published, audited and approved, without internal notes. Then build again.

To correct a published replication: change the text, set `updated_date` in its `site.json`, and add `{"date": "YYYY-MM-DD", "text": "What changed"}` to `corrections`.

A share image for a page is `site/assets/card-<slug>.png` (1200 x 630); without one, the home image is used.

To go live: set Pages to deploy from GitHub Actions in the repository settings, then run the "Publish website" workflow by hand.

## Add a video

After the video is public on YouTube, add an entry at the top of `site/videos.json`: the YouTube id, the title as on YouTube, the date, the length in seconds, one or two sentences, the transcript from the caption file and, if it is about a replication, the `paper` slug, `guide` for a guide, or `story` (the story page's slug) for a behind-the-scenes video, which links the two pages. An entry with an empty `youtube` id shows only in a draft. Put a 720 by 1280 WebP of the thumbnail in `site/assets/`. YouTube is contacted only when a visitor presses play.

## Phone version

`app.css` and `app.js` add the bottom tabs, the Today and Saved pages, study cards, saving, following, sharing and offline reading (`sw.js`). `landing.html` is the main address; the app opens on `/today/`. Saved items stay in the reader's browser.

- A new replication needs `one` (one line with the main limit) and `cards` (five: heading, large figure, sentence, small line, colour `dk`, `gn` or empty) in its `site.json`. Check each card against the result tables. The first paper whose `visuals.dots` has a `headline` opens Today.
- The landing page fills itself on every build: the three newest replications, the latest figures, every video, up to four guides and a link to the newest correction. A new replication needs `landing` in its `site.json`: `big` (two to four words) and `text` (the result and its main limit). The build stops without it.
- After each macro post, set the next expected date in `macro/releases.json`. A past date is hidden from readers.
- A new video needs a `short` title in `videos.json`.
- `goatcounter` in `site.json` is the GoatCounter code. Empty means no visits are counted. Before setting it, say so on the About page.
- The build stops if the first view of a page is above 100 KB compressed.

## Children's edition

A paper can have a `children/` folder with `index.html` (a step-by-step game at two age levels: one idea and one action on each screen, the result hidden until the child has guessed) and `facts.csv` (every number the level text may use, with its source). The build copies the page to `<slug>/children/` and links it from the paper's page. Run `python site/check_children.py papers/<paper>/children` first; it must print PASS. It tests English reading grade, length and numbers, not meaning. These pages load nothing from other sites and carry no login or visit counter. If a correction changes the paper's page, change the children's page too.
