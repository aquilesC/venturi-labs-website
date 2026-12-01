# Venturi Labs Website — Agent Guide

Single source of truth for every coding agent working in this repo (Claude Code loads it via `CLAUDE.md`).

## What this is

Marketing and content site for **Venturi Labs** (https://www.venturi-labs.eu), a Dutch (Amsterdam) deep-tech productization studio that turns niche academic lab instruments into CE-marked commercial products — "no startup required". The site is an SEO/content engine aimed at three audiences: **PIs** (researchers), **TTOs** (tech transfer offices) and **engineers / ecosystem builders**.

- **Generator**: Pelican 4 (Python, Markdown content, Jinja2 theme)
- **Styling**: Tailwind CSS 3 (`tailwind.config.js`), custom theme in `theme/venturi/`
- **Hosting**: Cloudflare Pages, auto-builds on push to `main`. `content/extra/_redirects` and `_headers` are Cloudflare config. Apex → www redirect lives in the Cloudflare dashboard, not here.

Context files to read when relevant:

| File | Read it when |
|---|---|
| `.agents/product-marketing.md` | Writing any copy or article: positioning, audiences, offers, claims policy |
| `.agent/design_brief.json` | Touching templates, CSS, imagery: palette, typography, motion, tone |
| `content_strategy.json` | Choosing article topics: funnel stages, target keywords, mapped content |

## Environment

- Python virtualenv is at **`.venv/`** (created with `uv`). Never run bare `pelican`/`python`; use `.venv/bin/...`, `source .venv/bin/activate`, or `uv run ...`.
- Setup from scratch: `uv venv && uv pip install -r requirements.txt && npm install`

```bash
.venv/bin/python scripts/check_site.py          # validate content + production build (the verify step)
.venv/bin/pelican content -s pelicanconf.py -o output   # dev build
.venv/bin/pelican -lr                           # dev server with live reload
npm run build:css                               # rebuild Tailwind (minified)
npm run watch:css
```

## Verify before every commit

Run `.venv/bin/python scripts/check_site.py`. It must exit 0. For new or edited articles add `--strict <files>` so their warnings (missing `Summary`/`SEO_Title`, unfilterable `CTA_Target`, long `SEO_Title`) fail too. It checks frontmatter, `{filename}` links, root-relative links and `_redirects` targets against a real `publishconf.py` build, and fails on any Pelican WARNING/ERROR.

If you changed `input.css`, `tailwind.config.js`, or added Tailwind classes in templates/Markdown, also run `npm run build:css` and commit the regenerated `main.css` — **Cloudflare does not build CSS; the committed `main.css` is what ships.**

## Git workflow

- Commit directly to `main` (pushing deploys to production — only push when asked).
- One article per commit, message `Add article: <Title>`; other commits describe the change plainly.
- Never commit `output/`, `.venv/`, or secrets.

## Architecture

```
pelicanconf.py      dev config: URLs, direct templates, disabled archives, theme
publishconf.py      production: absolute SITEURL, feeds, DELETE_OUTPUT_DIRECTORY
content/*.md        articles (≈90)
content/pages/*.md  landing pages; copy lives in the matching theme template
content/extra/      robots.txt, _redirects, _headers (copied to site root)
theme/venturi/templates/  Jinja2 templates
theme/venturi/static/css/input.css  Tailwind source  → main.css (generated, committed, never hand-edit)
theme/venturi/static/js/main.js     dark mode, mobile menu, /resources/ audience filter
scripts/check_site.py               validation + build check
.agents/skills/                     agent skills (symlinked into .claude/skills/)
```

Template inheritance: `base.html` ← `index`, `article`, `page` (← `page_contact|platform|researchers|universities`), `resources`, `category`, `tag`, `notfound`, `sitemap`.
`base.html` blocks: `title`, `description`, `keywords`, `og_*`, `tw_*`, `canonical`, `structured_data` (JSON-LD injection), `content`. Organization JSON-LD is global in `base.html`; pages add their own `Service` + `BreadcrumbList`.

URLs: articles and pages at `/{slug}/`, categories at `/category/{slug}/`, `/resources/`, `/sitemap.xml`, `/404.html`. Author/tag/archive/pagination pages are intentionally disabled (thin content) — don't re-enable them. When a URL changes or a page is removed, add a 301 in `_redirects`.

Landing-page copy is in `theme/venturi/templates/page_*.html` and `index.html`, not in `content/pages/*.md` (those only hold Title/SEO_Title/Slug/Template/Summary).

## Content model (articles)

```
Title: Stop Prototyping in LabVIEW: Why Python and PyQt are Mandatory for Commercial Hardware
SEO_Title: LabVIEW to Python & PyQt: Migrating Commercial Hardware
Category: Engineering
Tags: LabVIEW Migration, Python, PyQt, Software Architecture
CTA_Target: Engineering
Date: 2026-06-16
slug: labview-to-python
Summary: One or two sentences, ~150–160 chars, used as meta description.
```

| Field | Rule |
|---|---|
| `Title` | H1 and schema headline. Long, descriptive is fine. |
| `SEO_Title` | ≤ 60 chars, primary keyword first. Required for new articles. |
| `Category` | One of `Researchers`, `TTOs`, `Engineering`, `Ecosystem`, `Insights`, `Grants & Funding` |
| `Tags` | Comma-separated; feed schema `keywords` |
| `CTA_Target` | Comma-separated from `PI`, `TTO`, `Engineering`, `Ecosystem` (the `/resources/` filter values) |
| `Date` | ISO `YYYY-MM-DD` |
| `slug` | Short, keyword-based, lowercase-hyphenated. Set it explicitly; never change a published slug without a redirect. |
| `Summary` | Required for new articles. |

Category drives behaviour in `article.html`: `Engineering` → `TechArticle` schema, everything else `Article`; bottom CTA: `Researchers`/`Grants & Funding` → `/researchers/`, `TTOs`/`Insights` → `/universities/`, `Engineering` → `/platform/`, else contact. Category hub copy lives in `category.html` — a new category needs an entry there and in `check_site.py`.

Body conventions: start with prose (no H1 — the template renders it), sections as `##`, subsections `###`. Link other articles with `[text]({filename}/other-article.md)` and landing pages with `{filename}/pages/universities.md`; aim for 3+ internal links per article, including one to the matching landing page.

## Rules

- **CSS**: edit `input.css` or Tailwind classes; never `main.css` directly.
- **Design**: follow `.agent/design_brief.json` — Dutch, pragmatic, grid-oriented; animations 150ms linear, never bouncy; linear monoweight schematic icons; no stock imagery.
- **Claims**: quantitative claims on the site (9→4 months time-to-market, R&D time halved, 150+ instrument fleet, Serial #001) describe the *model and targets*. In new copy present them as the model's design goals, never as achieved track record. Never invent customers, case studies, testimonials, partner universities or numbers.
- **Voice**: articles are written as Venturi Labs ("we"), peer-to-peer, highly specific engineering/TTO terminology, confident but understated. See `.agents/product-marketing.md`.
- **Schema**: add page-specific JSON-LD via `{% block structured_data %}`.

## Skills

In `.agents/skills/` (exposed to Claude Code through `.claude/skills/` symlinks):
- `new-article` — research, write, validate and commit a new article
- `copywriting` — landing/page copy
- `seo-audit` — diagnose SEO issues
- `programmatic-seo` — templated page sets at scale
