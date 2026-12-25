# Canonical URL contract (2026-12-25)

The primary Russian repair articles live on https://service36.ru/. Pages is a technical archive: Russian case adaptations marked as derivatives of the WordPress article use that article's exact URL as the canonical hint; independent technical notes and English-language adaptations are distinct editorial works and keep their Pages self-canonical URL. A source attribution link does not by itself imply canonical equivalence.

Jekyll SEO Tag accepts `canonical_url` in page front matter; the former `canonical` key was ignored. The normal Minima head already invokes `{% seo %}`, so do **not** inject a second canonical tag. Older Markdown documents without a layout now use `layout: default` to obtain that head (existing Markdown body headings remain unchanged). The separate English iPhone pairing case keeps the Russian article as `source_url`, not canonical. Explicit `lang: en` is set where English was previously unlabelled.

Migration: 56 explicit Russian legacy canonical fields, 7 old Russian case summaries with a unique, already-existing full-case source link, 10 formerly headless documents. 4 English documents had language metadata corrected; no body text, asset, slug, permalink or source link is rewritten. Source URLs are existing attribution, not copied from inferred slug guesses. No blanket canonical assignment to `_notes` or translations.

Verify against an actual built site with Python 3 (no additional dependencies):
```sh
python _scripts/verify_canonicals.py --site-dir _site
python _scripts/verify_canonicals.py --live
```
The checker compares the public/build HTML head to the source contract for every case and note. It checks one canonical tag and the expected target, matching Open Graph URL and Jekyll SEO Tag JSON-LD URL, plus the visible source link for cross-domain derivatives. Local custom layouts and includes do not reference the legacy canonical field. The independent Service/LocalBusiness provider schema in the case layout keeps the business homepage URL; it is not the page canonical. Jekyll SEO Tag v2.8.0 derives `og:url`, JSON-LD `url` and (when present) `mainEntityOfPage.@id` from the same canonical field. A commit to Git is not evidence that the site has finished deploying. Search engines may ultimately select a different canonical.

References: [Jekyll SEO Tag advanced usage](https://github.com/jekyll/jekyll-seo-tag/blob/master/docs/advanced-usage.md), [Google canonical consolidation](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls).
