# SEO recommendations: venturi-labs.eu

*From the December 2026 follow-up audit (builds on `docs/seo-improvement-plan.md`). Evidence, the per-URL merge map and query data: [`../seo-reports/venturi.md`](../seo-reports/venturi.md). Owner decisions: [`../DECISIONS.md`](../DECISIONS.md). Repo rules: [`AGENTS.md`](AGENTS.md).*

## Where it stands

- **A new site (May 2026).** Impressions are growing: 892 in Oct, 1,460 in Nov. Clicks are not: 58 in Oct, 7 in Nov.
- **October's clicks were almost all brand searches.** 45 were for "venturi labs", and they stopped around 24 Oct. That points to outreach rather than a regression.
- **November's growth was long-tail articles with 0 clicks.** About 22 newly indexed articles produced ~550 non-brand impressions. GA's November growth is bot traffic.
- **Indexing:** 54 of 99 sitemap URLs are indexed, 17 are crawled but not indexed, and 28 have never been crawled, including 4 of the 5 category pages.
- **Quality risk: medium-high.** 60 of 87 articles were published on two days, with templated titles, no images and primary sources in only 3.

## Decisions that apply

- **D1: author, not founder.**
  - Never describe Aquiles as founder, and no `founder` in the schema.
  - The author byline and bio may link to `https://www.aquiles.me/` and use the shared Person `@id`.
  - www.aquiles.me will **not** link back.
- **D3: consolidation approved.** Pause new articles until it's done (don't use the `new-article` skill).
- **D4:** allow all AI search and training bots.
- **D6:** LinkedIn only: `https://www.linkedin.com/in/aquic/`.

## 1. Quick fixes

- [x] **Empty 404 body:** `/nonexistent-xyz/` returns 0 bytes. Fixed by `not_found_handling: "404-page"` in `wrangler.jsonc` (verified with `wrangler dev`; live after the next deploy). *S, M.*
- [x] **Claims policy:** the homepage (`index.html:179`) and platform page (`page_platform.html:231`) state "9 → 4 months time-to-market" and "break-even on the first unit" as fact. Reword them as design goals or remove them. *S, M.*
- [x] **Author entity (D1):**
  - `theme/venturi/templates/article.html:19-23`: `author` = `{"@type":"Person","@id":"https://www.aquiles.me/#person","name":"Aquiles Carattino","url":"https://www.aquiles.me/","sameAs":["https://www.linkedin.com/in/aquic/"]}`.
  - Bio card (`article.html:141-157`): link the name to www.aquiles.me and keep LinkedIn as the second link.
  - Give the Organization JSON-LD (`base.html:65-104`) an `@id`, but **no** `founder`. *S, M.*
- [x] **`llms.txt`** (404 today): `content/extra/llms.txt` with a description (product studio for niche academic instruments; status: model/in formation), services, one line per hub pillar, and contact. Follow the claims policy. *S, L–M.*
- [x] **`llms-full.txt`:** Done 2026-12-03. Generated at build time by `plugins/llms_full.py` from the six pillar articles (`LLMS_FULL_SLUGS`); `check_site.py` verifies it.
- [x] **301s for slashless landing pages** (`/resources`, `/platform`, `/researchers`, `/universities`, `/contact`): Cloudflare serves a 307 today. *S, L.*
- [ ] **GA4:** stop the tag firing on localhost, add a key event for the contact form, and filter bots. *S, L.*
  - Done in code: the tag loads only on `www.venturi-labs.eu`; `generate_lead` already fires on contact-form success.
  - Still manual in GA4 admin: mark `generate_lead` as a key event and add bot/internal-traffic filters.

## 2. Consolidation: 87 → ~48 articles in 5 hubs (D3)

*Status 2026-12-02: 87 → 59 articles. The remaining gap to ~48 is the Engineering spokes the map marked for merging that were rewritten on 2026-12-02; the owner has to decide whether to keep them.*

The full per-URL map (keep / merge-into / delete) is in `../seo-reports/venturi.md` §4.2. For each merge:
1. Fold the useful paragraphs into the surviving page.
2. Add a 301 in `content/extra/_redirects`.
3. Repoint internal links.
4. Run `scripts/check_site.py --strict`.

Use the same procedure as commit `c8a4bf3`, and merge into URLs that are already indexed.

- [x] **Hub A, commercialising niche scientific instruments.** Pillar: `economics-commercializing-niche-scientific-instrument` (positions 1–5). Done 2026-12-02: `low-volume-monetization` and `niche-hardware-centralized-studios` → pillar; `direct-sales-strategies` → `distributors-vs-direct-sales`; `funding-maintenance-phase` → `recurring-revenue-hardware`.
- [x] **Hub B, CE marking for scientific and measuring instruments.** Pillar: **`ce-marking-requirements`**. This reverses the old plan; `ultimate-guide` gets 13 impressions at position 21. Done 2026-12-02: `ultimate-guide` and `why-academic-spin-offs-fail-ce` → pillar; `budgeting-hidden-costs-ce` → `when-to-start-compliance-testing` (now cost and timeline); `science-breadboard-accelerates-ce` → `modular-chassis` (now design for compliance).
- [x] **Hub C, instrument prototyping for Big Science and research institutes.** Pillar: `best-practices-custom-instrument-prototyping-big-science` (position 2.9). Done 2026-12-02: `bridging-academia-fabs`, `engineering-rigor`, `to-standardized-products` → pillar; `remote-telemetry` → `automated-telemetry-early-stage`; `grant-consortiums-big-science` → `managing-horizon-europe-consortia`.
- [x] **Hub D, non-dilutive funding for deep-tech hardware (NWO Take-off, Horizon Europe, EIC).** Pillar: `funding-deep-tech-non-dilutive-grants`. Done 2026-12-02: `mapping-non-dilutive-landscape`, `anatomy-of-a-winning-deep-tech-grant`, `outsourcing-deep-tech-grants` → pillar; `de-risking-NWO`, `budgeting` → `nwo-takeoff-budget`.
- [x] **Hub E, alternatives to university spin-offs (for TTOs).** Pillar: `asset-carve-outs-vs-spin-offs-…`. Done 2026-12-02: `licensing-vs-spinoffs` → pillar; `abandoning-ip` → `patent-and-pray`; `valorization-as-a-service` → `/universities/`; `fractional-founder-pi` → `commercial-co-founder-myth`; `paths-postdocs`, `career-cost` → `scipreneur-gap`.
- [x] **Tech-trap articles:** fold into A and E. Keep an Engineering hub (LabVIEW → Python, HAL, standardising I/O, low-volume manufacturing). Done 2026-12-02: `navigating_trl` → `bench-trap`; `deep-tech-trap-over-engineering`, `identifying-tech-trap`, `systems-engineering-solutions` → `escaping-tech-trap`. Engineering spokes rewritten on 2026-12-02 (3D printing, thermal, micro-cluster, UX, circular economy, systems-engineer pair) were kept standalone.
- [x] **Category pages → real topic hubs:** Done 2026-12-03 (`category_hubs.json`: overview, reading path, FAQ + FAQPage/ItemList schema; homepage topic grid). add a unique intro, a reading path and an FAQ, and link them from the homepage (`category.html`, `resources.html`, `index.html`). *M, M.*
- [x] **Old plan items still open:** two of the three cluster merges (big-science, CE marking). Done.

## 3. Content upgrades (on the surviving pillars)

- [x] **New service page** `/instrument-prototyping-services/`: Done 2026-12-03 (Service + FAQPage schema; linked from homepage, platform, Big Science pillar, llms.txt; contact form `?type=prototyping`). "Custom scientific instrument prototyping and productization for research institutes in Europe".
  - Targets buyer queries that currently land on `/resources` or blog posts at positions 13–75: "turnkey scientific instrument builder", "metrology instrument prototype for research institute", "prototype assembly for large scientific instruments".
  - Add `Service` schema, a scope/process/deliverables table and a contact CTA. No invented track record. *M, H.*
- [x] **`economics-commercializing-niche-scientific-instrument`** (positions 1–5, 0 clicks):
  - Retitle "Niche Scientific Instruments: The Economics of Selling 20–50 Units/Year".
  - Add a comparison table and a short FAQ. *S, M.*
- [x] **`ce-marking-requirements`:**
  - Retitle "CE Marking for Scientific Instruments: LVD, EMC (EN 61326) & Technical File".
  - Add a requirements table linking EUR-Lex 2014/35/EU and 2014/30/EU, and an FAQ. *S, M.*
- [x] **`funding-deep-tech-non-dilutive-grants`** (position 62.7): Done 2026-12-02 (figures checked against NWO, RVO, EIC, EXIST pages).
  - Narrow it to "Non-Dilutive Funding for Deep-Tech Hardware in Europe: NWO, EIC, Eurostars".
  - Fact-check the grant figures (Eurostars, EXIST, Take-off caps). *M, M.*
- [x] **On each pillar:** primary-source citations and one table or diagram. The Article `image` is always the logo today. *M, H.* Done 2026-12-03: a diagram per pillar (also the Article `image`/og:image), sources added to Big Science, LabVIEW and economics; LabVIEW gained a comparison table and corrected claims.
- [ ] **"From experience" author boxes** (Dispertech, NWO Take-off, Python for the Lab): allowed under D1 as the author's personal experience, never as founder or company track record. **Confirm the wording with Aquiles before publishing.** *M, H.*
- [ ] Confirm the correct name of the 4TU deal-terms framework (open since the first plan).

## 4. Manual tasks

- [ ] **Search Console:**
  - Resubmit `https://www.venturi-labs.eu/sitemap.xml` (drop the `?v2` entry).
  - Request indexing for the 6 pillars and the `www` homepage (about 10 a day).
- [ ] **Brand profiles:** create a LinkedIn company page and other official profiles for `sameAs`. Without the hub linking here, brand disambiguation has to come from these.
- [ ] **EU/NL ecosystem listings** (Venturi has zero external referrers today): EIC/EEN/EIT service-provider directories, Techleap.nl, YES!Delft, RVO, university TTO "service providers for spin-outs" pages. *M, H.*
- [ ] **Talks and posts at TTO events** (ASTP, 4TU/SURF networks).
- [ ] **Cloudflare:** "Block AI bots" off; AI Crawl Control set to allow; Crawler Hints on (D4).

## Success measures

- ≥ 80% of the sitemap indexed.
- Non-brand clicks above 0 for the pillar queries.
- The service page ranking for "scientific instrument prototyping Europe"-type queries.
