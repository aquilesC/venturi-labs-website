---
name: new-article
description: Write and publish a new Venturi Labs article (Pelican Markdown in content/) end to end — pick the topic and keyword from content_strategy.json, check it doesn't cannibalise an existing article, write it in the house voice with correct frontmatter and internal links, validate with scripts/check_site.py --strict, and commit. Use when the user asks for a new article, blog post, insight, guide or "content for keyword X".
---

# New article

## 1. Brief

Establish (ask only for what the user didn't give):
- **Topic / primary keyword** — if none, propose 3 from `content_strategy.json` gaps (keywords with no `mapped_content`) and the audience the user cares about.
- **Audience** → `CTA_Target` (`PI`, `TTO`, `Engineering`, `Ecosystem`; comma-separate if several) and **Category** (`Researchers`, `TTOs`, `Engineering`, `Ecosystem`, `Insights`, `Grants & Funding`). The category decides the schema type and bottom CTA (see AGENTS.md).

Read `.agents/product-marketing.md` (positioning, claims policy, voice) before writing.

## 2. Avoid cannibalisation

```bash
grep -il "<keyword>" content/*.md
grep -h '^\(Title\|SEO_Title\):' content/*.md | grep -i "<keyword stem>"
```
If an existing article already targets the keyword, tell the user and propose either a distinct angle or improving that article instead. Pick 3–6 related articles to link to (read their titles/summaries).

## 3. Write `content/<slug>.md`

```
Title: <descriptive H1>
SEO_Title: <≤60 chars, primary keyword first>
Category: <category>
Tags: <4–6 comma-separated>
CTA_Target: <targets>
Date: <today, YYYY-MM-DD>
slug: <short-keyword-slug>
Summary: <~150–160 chars, includes keyword, states the payoff>

<opening: 2–4 short paragraphs stating the concrete problem; no H1>

## <section>
...
```

Requirements:
- 1,200–2,000 words; `##` sections, `###` subsections; keyword in the first paragraph and at least one `##`.
- Specific and technical: name standards, grant schemes, components, failure modes. Peer-to-peer "we" voice.
- 3+ internal links via `[anchor]({filename}/other.md)`, including the matching landing page (`{filename}/pages/researchers.md`, `universities.md` or `platform.md`). Anchor text descriptive, not "click here".
- Claims policy: Venturi metrics are model targets, never track record; no invented customers, case studies or numbers. Flag any external fact you're unsure of to the user.
- No closing CTA block — `article.html` renders one from the Category.
- Run the text against `.agents/skills/copywriting/references/ai-tells.md` and remove tells.

Optionally add one or two backlinks: edit an existing related article to link to the new one where it genuinely fits (one sentence, not a new section).

## 4. Validate

```bash
.venv/bin/python scripts/check_site.py --strict content/<slug>.md
```
Must exit 0. If you added Tailwind classes in Markdown, also `npm run build:css`.

Optionally preview: `.venv/bin/pelican content -s pelicanconf.py -o output` and open `output/<slug>/index.html`.

## 5. Commit

If the keyword was in `content_strategy.json`, add the filename to that stage's `mapped_content`.

```bash
git add content/<slug>.md content_strategy.json <any backlinked articles>
git commit -m "Add article: <Title>"
```
Commit to `main`. Do not push unless the user asks (pushing deploys to production).

Report: title, URL `https://www.venturi-labs.eu/<slug>/`, SEO_Title, Summary, internal links added, and any facts that need the user's check.
