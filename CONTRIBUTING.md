# Contributing

Anyone can [recommend a project](https://github.com/orange90/awesome-code2video/issues/new?template=resource.md) or [correct a price or result](https://github.com/orange90/awesome-code2video/issues/new?template=correction.md). Chinese or English is welcome. A useful nomination has a primary link, a reason to choose the project and one example. The maintainers can prepare the bilingual record.

For a direct catalog pull request, follow the steps below. For each entry, explain when a reader would choose it and identify the source behind that recommendation. Supply `selection.evidence_en/zh` and `selection.use_note_en/zh`. Distinguish a local run, a published sample, documentation and a paper result. Only use a local-run label when you can link the inputs, outputs and environment.

1. Update **data/resources.json** with a stable unique ID, category, concise English and Chinese descriptions, and primary links. Keep the topic in `category`. Choose one primary `layer` for the main list: `models`, `agents`, `resources`, `frameworks`, `execution` or `evaluation`. Omit `layer` for cost comparisons.
2. Prefer an author-maintained repository, official documentation, paper, conference proceedings or provider pricing page. Do not invent a code URL when only a paper is available.
3. Use first public dates only when the linked source establishes them. Distinguish preprint, conference, repository-creation and product-release dates.
4. Use the comparisons category for footage generators covered in the cost guide. Label adjacent work and closed models. Check code, weights, data and service terms separately before describing availability.
5. Keep benchmark claims with their task, version and evaluation setting. Do not convert Elo scores into success percentages or compare incompatible token units.
6. Update the relevant guide and run **python3 scripts/render_catalog.py** to regenerate both README lists, the video-model entries in the cost guide and llms.txt. Preserve scope notes and discovery provenance in the structured catalog.
7. Run **python3 scripts/validate_catalog.py** from the repository root. This validates metadata and local references without network requests or linked-project execution.

For pricing corrections, include provider, model ID or family, region, currency, input conditions, resolution, unit, date and official source. Distinguish list price, discount, subscription credits and full production cost.

For link corrections, provide the canonical replacement and explain redirects or access restrictions. A blocked HTTP request alone does not establish that a research project is unavailable.

For upstream images, include the original source URL, pinned commit, local path, license, retained license file and SHA-256 checksum in **data/media.json**. Update **THIRD_PARTY_NOTICES.md**. Identify author previews separately from local renders and conceptual illustrations. Do not redistribute media when the applicable permission is unclear; link to its original page instead.

For a new benchmark snapshot, keep the old dated JSON and add a new file following the same schema. Switch the snapshot links in the comparison page, update its methodology and historical commentary, and add matching table markers for new benchmarks. Run `python3 scripts/render_benchmarks.py` then `python3 scripts/render_benchmarks.py --check`. The checker derives the date, group count, row count and AA task denominator from the selected snapshot.

The [live ranking page](docs/leaderboards.md) is refreshed by the [daily workflow](.github/workflows/update-leaderboards.yml) at 00:17 UTC. Each successful sync publishes the full AA and Compass results on the ranking page and their first five rows on both READMEs, with the same Beijing-time timestamp even when scores are unchanged. A failed download or schema check leaves the previous page in place. Maintainers can rerun it with **Run workflow**. The dated benchmark comparison retains its original measurements.

The [Rapidata top five](docs/leaderboards.md#rapidata-llm-to-animation) is a separate, manually checked snapshot. Keep old JSON files. For a new snapshot, copy the dated file under `data/rapidata-YYYY-MM-DD.json`, record the source date, coverage, totals, scores and 95% confidence intervals from the Overall view with all models and categories, and point `RAPIDATA` in `scripts/update_leaderboards.py` to the new file. Recheck the methodology, settings and cost notes. Run `python3 scripts/update_leaderboards.py AA_HTML COMPASS_JS` with fresh downloads of the two daily sources, followed by `python3 scripts/validate_catalog.py`. Daily refreshes reuse the checked snapshot and preserve its own date.
