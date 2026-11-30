# Math 124 smart search

Course UI, ranking, the local model, and embedding tools are shared through `surajrampure/course-search`. The site loads its stable `/v1/` app and supplies `assets/course-search/config.json`. UI deployments update Math 124 immediately; EECS 245 will share these updates after its pending migration.

The Pages workflow publishes the saved index from `main`. Run **Actions → Refresh course search → Run workflow** on `main`, or run `gh workflow run refresh-search.yml --repo math-124/math-124.github.io --ref main`. The refresh renders Jekyll pages for the importer, checks out the published notes and shared search tools, and runs `build_semantic_search.py`. It indexes only the published note TOC, linked homework/lab pages, released worksheets, and cached captions from published recordings. Homework due dates do not gate already published handouts. Future lecture entries are excluded.

Initial coverage is recordings 1–10, worksheets 6–10, 14 notes, homeworks 1–4, and labs 1–5. Lab 5 is a work session and links to its schedule entry. Practice Midterm 1 is indexed as an exam, with links to all seven problems.

Caption caches under `_data/lecture-transcripts` were captured read-only from the authenticated Chrome player's visible timestamped rows. `import_lecture_transcript.py` imports the captured row JSON into overlapping passages, with reviewed `--skip-before` and `--stop-after` bounds to exclude before/after-class chatter. Never commit credentials or raw browser session files. Builds use these caches offline and do not authenticate to Leccap. The generated metadata records source commits and caption-cache hashes.

Run the importer after Jekyll with Python packages from `search-requirements.txt`, passing `--notes` a clean public notes checkout and `--output` the shared checkout's `search-index.json`. Run `npm run embed` there; run the shared search tests, then copy its `public/data` to `assets/course-search/data` and `_site/assets/search-index.json` to `assets/search-index.json`. The refresh commits these files and requests a Pages deployment. A failed refresh leaves the previous index live. If a concurrent content push reaches main first, rerun the refresh from the newer main. To add recordings later, acquire authentic timed captions, review their class boundaries, import and commit the new cache, then rebuild.

Practice exams linked from the homepage or Resources page are indexed by problem, including published solutions. The Math 124 interface calls lecture PDFs “Lecture worksheets” and past exams “Exams”.

“Other videos” indexes only the titles and direct video links in `_data/other-videos.json`: the six reviewed videos from Kartik's “Linear Algebra, Visually” playlist and the standalone plane-equation video on Resources. Builds use this fixed list without fetching YouTube or indexing transcripts. Edit the list explicitly to change the searchable videos.

### Separate recording and caption buttons

The **124 Recording** Apple Shortcut runs `scripts/update_recording.py --recording-only --interactive-login`. It publishes the latest recording link and updates the selected CAEN recording titles. It never requests captions, so caption availability and caption download errors cannot block recording publication. `--title-count N` selects the number of recording titles to update.

The **124 Captions & Search** Apple Shortcut runs `scripts/update_recording.py --refresh-captions --interactive-login`. It downloads current WebVTT captions for all released lectures that already have recording links. It does not edit links or titles. Confirmed CAEN processing notices are reported and skipped; malformed or unauthenticated responses fail without replacing an existing cache. Existing reviewed lecture bounds are preserved; new caches use the complete available caption track.

Both shortcuts publish from a fresh temporary checkout of the website’s GitHub main branch. The desktop checkout can hold local drafts and staged edits while either shortcut runs.

The caption button publishes changed caption caches, then requests **Refresh course search** on GitHub. An unchanged caption refresh requests the same workflow without an empty commit. Wait for the website deployment to finish before expecting new captions in public search. Builds remain offline with respect to Leccap; no browser session or credentials are committed.
