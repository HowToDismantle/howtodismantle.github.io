# Editor Guide: Homepage Collections & Learning

The homepage uses post front‑matter to display articles in collections, learning paths, and the featured hero. If nothing is defined, it falls back to newest posts matching tag fallbacks.

## Quick Reference

**Curation Overview:** `/admin/curation-overview/` (shows all curated posts, weights, URLs)

**Data Files:**
- `_data/collections.yml` - collection definitions & tag fallbacks
- `_data/learning.yml` - learning path definitions & tag fallbacks  
- `_data/ui_text.yml` - copywriting/text labels

## How to Curate

### Featured Hero Post
```yml
home_featured: true
home_featured_order: 10  # Lower number wins
```
Falls back to latest post if none marked.

### Collections
```yml
collections:
  api-integrations: 10      # Order: lower = first
  hardware-devices: 30
  developer-guides: 20
```
**IDs:** `api-integrations`, `hardware-devices`, `developer-guides`  
**Homepage:** Shows 3 posts max per row. Posts appear only once (hero → rows → latest grid).  
**Pages:** `/collections/`, `/collections/<collection-id>`  
**Fallback:** Newest posts matching `tags_fallback` in `_data/collections.yml`

### Learning Paths
```yml
learning:
  hub-flows: 10            # Step order: lower = first
  sap: 20
  ui-design: 30
```
**IDs:** `hub-flows`, `hardware-sensors`, `sap`, `ui-design`  
**Homepage:** 4-card grid with START HERE buttons.  
**Pages:** `/learning/`, `/learning/<learning-id>`  
**Fallback:** Newest posts matching `tags_fallback` in `_data/learning.yml`

## Examples

**Hero + Collection:**
```yml
home_featured: true
home_featured_order: 10
collections:
  api-integrations: 10
```

**Learning Path Step 2:**
```yml
learning:
  hardware-sensors: 20
```

## Notes
- **Ordering:** Use 10, 20, 30… to allow inserting steps later
- **Single placement:** Posts appear only once on homepage (hero → rows → latest grid)
- **Hub-only:** Posts with `collections`/`learning` appear on hub pages even if not on homepage rows



## German Translations (`/de/`)

English is the main language and keeps its URLs. Every German article is one file in `_de/`, published at `/de/<German-slug>.html`.

- **Filename:** `_de/YYYY-MM-DD-German-Title-Slug.md`, same date prefix as the English post. ASCII only (ä → ae, ö → oe, ü → ue, ß → ss); the filename becomes the German URL.
- **Front matter:** same as the English post (`date`, `tags`, `image`, `image_header`, `bg_alternative`, `downloads`) with a German `title` (and `description`, if any), plus `en_url: /<English-URL>.html`. `layout: post` and `lang: de` are set automatically.
- **Pairing:** `en_url` is the only link between the two versions. From it the site builds the EN | DE switcher in the header (shown only when both versions exist) and the `hreflang` tags on both pages.
- **Drafts:** the German file follows the same date convention as the English one; publish both on the same day.
- **Links:** `read_more_links` and links in the body point to the German version when one exists, otherwise to the English article.
- **Whole site in German:** every page has a German twin under `de/` (home `/de/`, `de/category/*`, `de/collections/*`, `de/learning/*`, archive, search, about, hardware guide). Each carries `lang: de` and `en_url:` pointing to its English page. A new category, collection or learning path needs its German page there too.
- **Switcher:** EN | DE is shown on every page. On an English article without a German version, DE leads to `/de/` (no hreflang tags then).
- **German lists show German articles only:** home, categories, collections, learning paths, archive and search on `/de/` are fed from `_de/`. An empty German category links to its English page.
- **Labels and texts:** short UI labels in `_data/i18n.yml` (en/de), longer texts in `_data/ui_text.yml` and `_data/ui_text_de.yml` (same structure). Templates get them via `_includes/lang-alternates.html` (`t`, `ui`, `i18n_prefix` for internal links, `i18n_posts` for the article list).
- Feed and `llms-full.txt` stay English.
