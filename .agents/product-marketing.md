# Venturi Labs — Product Marketing Context

Read before writing any copy or article. Source of truth for positioning; the live copy is in `theme/venturi/templates/index.html` and `page_*.html`.

## One-liner

Venturi Labs is a centralized deep-tech product studio in Amsterdam that turns niche, trans-disciplinary lab inventions into professional, CE-marked scientific instruments — **no startup required**.

## The problem we name

Niche scientific instruments (20–50 units/year globally) fall into the **missing middle** of commercialization:

- **The Startup Trap** — a VC-backed spin-off needs a CEO search and a huge TAM; the economics of low-volume hardware rarely work.
- **The Bench Trap** — the tool lives only in a paper and dies on the bench when the postdoc who built it leaves.
- Related recurring concepts: the **Tech Trap** (TRL 4 over-engineering before validation), the **Platform Tax** (re-engineering power, DAQ, enclosures, software and CE marking for every instrument), **support debt** (LabVIEW, undocumented prototypes), the deep-tech **brain drain**.

## How we solve it

Centralization and modularity: **20% novel science** (custom optics, fluidics, algorithms) on top of the **80% Venturi Core**:
- Hardware Abstraction Layer (HAL) and PyQt component library (object-oriented Python)
- Universal DAQ / power backplane
- Modular extrusion + sheet-metal enclosures that pre-solve much of CE marking (thermal, EMI)
- Shared supply chain (vetted machine shops, opto-mechanical vendors)
- Automated "Flight Recorder" telemetry for remote support

We productize instruments; we do **not** incubate startups.

## Audiences and offers

| Audience | `CTA_Target` | What they want | Our offer | Landing page |
|---|---|---|---|---|
| Principal Investigators | `PI` | Impact without becoming a CEO; grant success; keep their postdoc | Pre-award Letters of Support (NWO, Horizon Europe "Knowledge Utilization"), licensing, Serial #001 back in their lab, fractional Scientific Advisor role, postdoc hired to lead the product | `/researchers/` |
| Tech Transfer Offices | `TTO` | Monetize the long tail of IP, hit valorisation/impact KPIs | Valorisation-as-a-Service: pre-award collaboration → licensing on standard 4TU frameworks → productization sprint → commercial asset carve-out to distributors (royalty multipliers) | `/universities/` |
| Engineers / postdocs | `Engineering` | Scale a bench prototype (TRL 4 → 8) | Technical collaboration on the Science Breadboard platform | `/platform/` |
| Ecosystem / policy / grant writers | `Ecosystem` | Structural models, funding strategy | Thought leadership | `/contact/` |

Primary conversions: "Discuss Your Next Grant" (PI), "Schedule a Portfolio Review" (TTO), "Discuss Technical Collaboration" (Engineering) — all land on the contact form.

## Geography and ecosystem vocabulary

Netherlands / Europe. Use precise local terms: NWO (Take-off, Open Technology), Horizon Europe, EIC Accelerator, 4TU, HTSM, TTO, valorisation (British/Dutch spelling in that word), CE marking, TRL.

## Claims policy

- The quantitative statements on the site (time-to-market 9 → 4 months, R&D time cut in half, a fleet of 150+ instruments, "Serial #001" delivery) describe **the model and its targets**, not a published track record. In articles, frame them as what the architecture is designed to achieve ("the model targets…", "a shared core is designed to…").
- Never invent customers, named universities as partners, case studies, testimonials, revenue or unit numbers.
- Third-party facts (grant budgets, regulations, standards like EN 61326 / IEC 61010) must be accurate; if unsure, say so in a comment to the user rather than guessing.

## Voice

- Byline/voice: **Venturi Labs, "we"**.
- Peer-to-peer: reads like a whitepaper by an engineer who understands both laser alignment and TTO licensing.
- Highly specific ("we build the PyQt UI, DAQ drivers and enclosures", not "we build tech").
- Confident but understated; no hype, no exclamation marks, no emoji.
- Avoid AI tells (see `.agents/skills/copywriting/references/ai-tells.md`): no "it's not X, it's Y" reflexes, no triplet lists by default, no "In today's fast-paced world".
