# SEO Improvement Plan — venturi-labs.eu

Audit date: 2026-12-01. Based on a crawl of the production build (`publishconf.py`, 103 pages), live HTTP checks against www.venturi-labs.eu, and a content scan of all 90 articles. No Search Console or analytics data yet. See "Data we still need".

## Baseline (what is already fine)

- 103 pages, all with unique `<title>` (≤ 60 chars) and unique meta descriptions, canonical tags, `lang="en"`, OG/Twitter tags.
- Schema: Organization (global), BreadcrumbList (101 pages), Article (68) / TechArticle (22), CollectionPage, Service, ContactPage, WebSite.
- 0 broken internal links; sitemap (102 URLs) identical to the build; robots.txt allows all and points at the sitemap.
- HTTP → HTTPS and apex → www are 301s; HSTS and security headers set; legacy URLs (`/indexN.html`, `/author/*`, `/tag/*`) 301 to live pages.

## Findings and actions, by impact

Legend: **[auto]** = agent can do independently · **[you]** = needs your decision, access, or dashboard work.

### P0. Broken or blocking

| # | Issue | Action | Owner |
|---|---|---|---|
| 1 | Unknown URLs return **404 with an empty body** (0 bytes) for every user agent. `404.html` is deployed (reachable at `/404`, with a 200 status) but Cloudflare isn't serving it. Users following dead links see a blank page. | Check Cloudflare dashboard: Custom Error Rules, Workers routes, Pages project "404 handling". Nothing in `_redirects` explains it. | [you] |

### P1. High impact

| # | Issue | Action | Owner |
|---|---|---|---|
| 2 | **51 articles have no `Summary`**, so their meta descriptions are the first paragraph cut off with "...". 8 have no `SEO_Title`. Direct CTR loss in SERPs. | Write a 140–160 char, keyword-led Summary for each; add missing SEO_Titles (≤ 60 chars, keyword first). | [auto] |
| 3 | **Landing pages don't target the bottom-of-funnel keywords** in `content_strategy.json` ("commercializing scientific instruments", "alternatives to university spin-offs", "hardware valorisation partner", "deep tech venture studio europe"). H1s are slogans with no keywords ("Valorisation-as-a-Service.", "Hardware Acceleration & Synergies.", "Initialize Connection"). | Make each H1 keyword-bearing; keep the slogan as eyebrow/sub-line. Tune `<title>`s; fix `/researchers/` suffix ("\| Venturi" → "\| Venturi Labs"). | [auto], you review |
| 4 | **Keyword cannibalisation.** Clusters of near-duplicate articles: 8 × "big science instrument prototyping", 7 × "tech trap", 6 × "CE marking for measuring instruments", 4 × spin-off / carve-out / licensing. Google tends to rank one page per cluster and push the others down. | Per cluster: pick one main page, give siblings distinct sub-intents (retitle + re-angle), link siblings → main page with consistent anchors. Merge + 301 the weakest. Proposal in "Cluster proposal" below. | Retitling/linking [auto]; **merges need your OK** |
| 5 | **AI-writing signals in the prose.** 61 of 90 articles were published on two dates. Per 1,000 words: 4.7 em dashes, 3.9 bold "**Label:**" lead-ins; 93 × "navigate", 48 × "fatal/kill/dies", 29 × "it's not X, it's Y". Risk under helpful-content signals. | Edit the worst offenders first (`hardware-abstraction-layer`, `engineering-rigor-…big-science`, `deep-tech-brain-drain`, `navigating-low-voltage-directive…`, `asset-carveout-vs-spinoff`), then sweep the rest. | [auto] |
| 6 | **Thin evidence of expertise (E-E-A-T).** 0 images, 0 tables, 1 FAQ, external citations in only 4/90 articles. | Add authoritative citations (EU directives, EN standards, NWO/EIC/Horizon pages), comparison tables where content is comparative, FAQ blocks on the main page of each cluster. Real diagrams/photos and first-hand anecdotes need you. | citations/tables [auto]; experience & visuals [you] |

### P2. Medium impact

| # | Issue | Action | Owner |
|---|---|---|---|
| 7 | Weak internal linking to some articles (3–4 inbound links): `4tu-deal-terms…`, `moving-beyond-patent-pray…`, `distributors-vs-direct-sales`, `fractional-founder-pi`, `licensing-vs-spinoffs`, `open-source-hardware-academia`, `royalty-structures-carve-outs`, `saas-playbooks-kill-hardware`, `the-hidden-career-cost…`, `sustainable-deep-tech…`, `maximizing-public-rd-roi…`. `/contact/` has only 8 inbound links. | Add contextual links from related articles; bring each to ≥ 6 inbound. | [auto] |
| 8 | All pages share the logo as `og:image`. | Per-category OG images (schematic style per design brief) | [you] / later |
| 9 | No `Modified:` dates; articles never signal freshness. | Add `Modified:` when an article is materially edited (template already supports `dateModified`). | [auto], ongoing |

### P3. Low impact / hygiene

| # | Issue | Action | Owner |
|---|---|---|---|
| 10 | Unused 875 KB `theme/venturi/static/Aquiles_Carattino.jpg` deployed (templates use the 1.7 KB webp). | Delete it. | [auto] |
| 11 | `/platform` → `/platform/` is a 307 (Cloudflare default). Harmless given canonicals. | None. | — |
| 12 | Render-blocking Google Fonts + gtag in `<head>`; CWV not measured. | Measure with PageSpeed/CrUX once data is available; consider self-hosting fonts. | later |

## Cluster proposal (for item 4, needs your OK before any merge)

| Cluster | Proposed main page | Siblings: keep with distinct angle | Merge candidates |
|---|---|---|---|
| Big science prototyping | `best-practices-custom-instrument-prototyping-big-science` | procurement cycles, IP, grant consortiums, remote telemetry, to-standardized-products | `custom-instrument-prototyping-big-science-bridging-academia-fabs`, `engineering-rigor-custom-instrument-prototyping-big-science` → main page |
| CE marking | `ultimate-guide-ce-marking-measuring-instruments` | technical file, LVD, EMI, modular chassis, hidden costs, when to test | `ce-marking-requirements` → main page |
| Tech trap | `escaping-tech-trap-why-perfect-prototypes-fail` | customer discovery, grant funding, startup trap, systems engineering | `deep-tech-trap-over-engineering-before-validation`, `identifying-tech-trap-university-spin-offs` (decide after GSC data) |
| Spin-off alternatives | `asset-carveout-vs-spinoff` | licensing flowchart, royalty structures, 4TU deal terms | none |

Merges are deferred until GSC data shows which URL in each cluster already gets impressions. Merging the wrong way throws away rankings.

## Data we still need

- **Search Console**: Performance export (Queries + Pages, 16 months) and Indexing → Pages report. Enables: striking-distance (positions 8–20) pushes, cannibalisation confirmation, indexation problems.
- **GA4**: landing-page report (sessions, engagement, conversions to `/contact/`).

Drop CSV exports in `seo-data/` (gitignored) or set up a read-only service account.

## Execution order

1. [auto] Summaries + SEO_Titles for all articles missing them (#2)
2. [auto] Landing-page H1/title keyword alignment (#3)
3. [auto] Internal linking for under-linked pages + cluster sibling → main-page links (#7, #4 partial)
4. [auto] Prose cleanup, worst offenders first, with citations/tables where useful (#5, #6)
5. [auto] Remove unused image (#10)
6. [you] Fix the 404 in Cloudflare (#1); provide GSC/GA4 data; approve cluster merges (#4)
7. Merges + 301s, striking-distance optimisation, once data arrives

## Findings added during execution

- **Claims-policy breaches in articles.** Some articles stated model targets or unsourced figures as fact. Examples: driver reuse "across deployed instruments" in the HAL article; "R&D timelines drop from nine months to four"; "upward of 70% of first-time submissions fail"; "eliminates 90% of field-service travel"; "reduced by an estimated 60%". Fixed where found by pattern scan (commit `3a1e5d3`). Every article rewrite should keep checking for this.
- **Factual errors.** `securing-first-5-customers` expanded NWO as "Novel, Weird, and Obscure" (fixed). `deep-tech-brain-drain` claimed an €85k job triples a postdoc salary (fixed). `asset-carveout-vs-spinoff` cited "4TU.CRIS deal terms", a name found nowhere else (changed to "4TU deal terms"). Resolved 2026-12-02: it is the **National IP Deal Term Principles** (v1 2023, v2.0 Nov 2025), used by 4TU with joint templates; `4TU-deals` rewritten from official 4TU/UT/TU Delft sources.
- **Third-party grant figures need a fact check.** `funding-deep-tech-non-dilutive-grants` and the NWO Take-off articles quote specific funding caps and percentages (Eurostars, EXIST, Danish programmes, Take-off Phase 1/2). These are verifiable but unverified. [auto with web access]
- **Thin, unstructured articles.** 11 articles had no `##` headings (headings added, commit `c125ad5`). Eight of them are 450–700-word five-paragraph essays ("Furthermore…", "In conclusion…"): `3d-printing-to-cnc`, `eic-accelerator-deep-tech`, `managing-horizon-europe-consortia`, `micro-cluster-manufacturing`, `standardizing-io`, `sustainable-deep-tech-circular-economy`, `thermal-management-deep-tech`, `ux-for-scientists`, plus `automated-telemetry-early-stage`, `researcher-to-systems-engineer` and `systems-engineer-day-one`. **These are the top rewrite candidates**: expand with specifics, standards, tables and citations, or merge into stronger pages.
- `/researchers/` title keeps the "| Venturi" suffix on purpose: "| Venturi Labs" would make it 62 chars.

## Search Console findings (2026-12-01)

Source: Search Console API (16 months), URL Inspection API on all 102 sitemap URLs, both `www` and apex.

- **Traffic is almost all brand.** 16 months: 107 clicks; "venturi labs" makes up ~75 clicks at average position 5.1, spread over 19 URLs. "Venturi lab sa" and similar names compete for the brand. Non-brand visibility is tiny, apart from "niche scientific instrument(s)", where `economics-commercializing-niche-scientific-instrument` ranks 1–4 with 0 clicks from ~300 impressions. Its meta description was cut off; fixed in `8afba59`.
- **Host migration in progress.** The 2026-11-22 switch to `www` canonical + apex→www 301 is still being processed: 20 URLs are indexed on `www`, 36 are still indexed on the apex host and move across as Google recrawls them. No action needed beyond patience. Sitemap `https://www.venturi-labs.eu/sitemap.xml?v2` was read on 2026-11-27 without errors.
- **46 of 102 URLs are not indexed on either host.**
  - **18 "Crawled – currently not indexed"**: Google fetched them and declined. They are mostly the May–June thesis pieces, which argue overlapping points: `abandoning-ip`, `asset-carveout-vs-spinoff`, `paths-postdocs`, `de-risking-NWO`, `nwo-takeoff-budget`, `low-volume-manufacturing`, `1-year-sprint`, `career-cost`, `low-volume-monetization`, `breadboard`, `scipreneur-gap`, `public-rnd`, `patent-and-pray`, `navigating_trl`, `deep-tech-brain-drain`, `valorization-as-a-service`, `hardware-abstraction-layer`, `write-horizon-impact`. This is a quality and duplication signal and the strongest argument for consolidating thesis pieces (#4).
  - **28 not yet crawled** ("Discovered" or "unknown"): mostly October articles plus 5 category pages. Normal for a young, low-authority site; better internal links (done) and quality help, and so do external links.
- **Redirects are healthy.** All 115 URLs Google knows about resolve to 200; about half take 2 hops (apex→www, then old slug→new slug), which is fine.
- **Correction:** the GA4 property first provided (458508482) belongs to **scipreneurs.org**. The "~35 dead legacy URLs" reported from it are scipreneurs.org pages, not venturi-labs.eu. No redirect work is needed. **[you]** Provide the GA4 property that owns measurement ID `G-3HWR0R12MW`.

### Actions from this data

| # | Action | Owner |
|---|---|---|
| 13 | In Search Console, **Request indexing** (URL Inspection, ~10/day) for `/`, `/researchers/`, `/universities/`, `/platform/`, and the cluster main pages: `ultimate-guide-ce-marking…`, `best-practices-…big-science`, `escaping-tech-trap…`, `asset-carve-outs-vs-spin-offs…`, `funding-deep-tech-non-dilutive-grants`, `economics-commercializing…` | [you] |
| 14 | **Done 2026-12-01.** Consolidate the overlapping thesis pieces. Proposal: **Startup/VC** `startup_trap` ← `vc-funding-mismatch`, `how-startup-trap-feeds-tech-trap…`; **talent** `scipreneur-gap` ← `deep-tech-brain-drain` (keep `paths-postdocs` as the TTO angle and `1-year-sprint` as the mechanism). Each merge = content folded in + 301. | approve, then [auto] |
| 15 | **Done 2026-12-02.** Rewrite the thin articles with real specifics. | [auto] |
| 16 | **Done 2026-12-02 (LinkedIn).** Brand entity: add `sameAs` (LinkedIn company page, other official profiles) to the Organization JSON-LD; create or verify a Google Business Profile if eligible. | [you] give the URLs, then [auto] |

## Progress log

- 2026-12-01: Plan written.
- 2026-12-01: #2 done: Summary added to all 51 articles, SEO_Title to all 8; all 90 articles pass `check_site.py --strict`.
- 2026-12-01: #3 done: landing-page H1s and homepage title carry the target keywords; slogans kept as eyebrows. Not yet visually checked in a browser.
- 2026-12-01: #7 done: every article has ≥ 3 inbound links from other articles (most ≥ 4); 4 missing reading lists added; empty Related Reading on `recurring-revenue-hardware` filled.
- 2026-12-01: #10 done: unused JPG removed.
- 2026-12-01: #5/#6 started: claims scan across all articles; style + accuracy edits on `hardware-abstraction-layer`, `deep-tech-brain-drain`, `asset-carveout-vs-spinoff`.
- 2026-12-01: Search Console + GA4 API access set up (see "Search Console findings").
- 2026-12-01: 39 over-long Summaries (220–375 chars, cut off in SERPs) shortened; `check_site.py` now warns on Summary > 160.
- 2026-12-01: Cluster sibling → main-page links verified (one missing link added).
- 2026-12-01: `standardizing-io` rewritten (580 → 1,200 words, connector policy table, standards, EMC and safety).
- 2026-12-01: #14 done: merged `vc-funding-mismatch` + `how-startup-trap-feeds-tech-trap…` into `startup_trap`, and `deep-tech-brain-drain` into `scipreneur-gap` (retitled toward "deep tech brain drain"; URL unchanged). 301s added, older redirects repointed to avoid chains, all inbound links repointed. Build diff: only the 3 merged URLs removed.
- 2026-12-02: `4TU-deals` rewritten from official sources (National IP Deal Term Principles).
- 2026-12-02: #15 done: all 11 thin articles rewritten (450–700 → 750–1,200 words) with standards, tables and citations: `standardizing-io`, `eic-accelerator-deep-tech`, `managing-horizon-europe-consortia`, `thermal-management-deep-tech`, `ux-for-scientists`, `3d-printing-to-cnc`, `automated-telemetry-early-stage`, `systems-engineer-day-one`, `researcher-to-systems-engineer`, `sustainable-deep-tech-circular-economy`, `micro-cluster-manufacturing`. Each has `Modified: 2026-12-02` (or -01).
- 2026-12-02: Contact form sends GA4 `generate_lead` (tested). Tables hyphenate and scroll on phones; all 92 pages checked for horizontal overflow at 360/390/1280 px.
- 2026-12-01: Pinned explicit `slug:` on the 19 articles that derived their URL from the title, so title edits can no longer change URLs.

### Next up (auto)

1. Rewrite the 11 thin articles listed above (deeper, cited, no AI tells).
2. Style pass on remaining high em-dash articles: `navigating-low-voltage-directive-ce-marking-measuring-instruments`, then sweep the rest (target < 1 em dash and < 1 bold "Label:" lead-in per 1,000 words).
3. Fact-check third-party grant figures.
4. Sibling → main-page links within clusters (#4), once you approve the cluster proposal.
