Title: Non-Dilutive Funding for Deep-Tech Hardware in Europe: NWO, EIC, Eurostars
SEO_Title: Non-Dilutive Funding for Deep-Tech Hardware in Europe
Category: Grants & Funding
Tags: Deep Tech, Grants, Non-Dilutive Funding, NWO Take-off, EIC Accelerator, Eurostars, Hardware Commercialization
CTA_Target: PI, TTO, Engineering
slug: funding-deep-tech-non-dilutive-grants
Date: 2026-10-25
Summary: Non-dilutive funding for deep-tech hardware in Europe: NWO Take-off, Eurostars, the EIC Transition and Accelerator, Dutch and German schemes, and sequencing.
Modified: 2026-12-03
Image: images/diagrams/deep-tech-funding-by-trl.png

Physical deep tech needs a lot of money before it earns any. The ["Platform Tax"]({filename}/nwo-takeoff-budget.md) of turning a prototype into a product, the long development cycles and the small markets of many scientific instruments all clash with what [venture capital expects]({filename}/startup_trap.md), and many projects stall in the [TRL 5 chasm]({filename}/surviving-trl5-chasm.md). European and national funders offer non-dilutive money designed for exactly this gap.

This guide covers the instruments most relevant to hardware teams in the Netherlands and neighbouring countries, how to sequence them by technology readiness, what evaluators look for, and when outside help makes sense. Figures were checked against the funders' own pages in December 2026; conditions change between calls, so always read the current call text.

## The Instruments at a Glance

| Instrument | Who applies | Form and size | Typical stage |
|---|---|---|---|
| [NWO Take-off](https://www.nwo.nl/en/researchprogrammes/take-off) Phase 1 (NL) | Researchers at Dutch universities, UMCs and selected institutes | Subsidy of €30,000–€60,000, up to 6 months | Feasibility, TRL 3–4 |
| NWO Take-off Phase 2 (NL) | Newly founded start-ups | Loan with interest of €50,000–€450,000, project up to 2 years, repaid within 8 years | Early-stage route to market |
| [WBSO](https://english.rvo.nl/subsidies-financing/wbso) (NL) | Companies and self-employed doing R&D | Tax credit on R&D wages: 36% up to the first bracket, then 16%; 50% for start-ups in the first bracket (2026 rates) | Any stage with in-house R&D |
| [MIT R&D collaboration](https://www.rvo.nl/subsidies-financiering/mit) (NL) | At least two SMEs | 35% subsidy, €50,000–€350,000 depending on project size, up to 2 years | Joint development |
| [Innovation credit](https://english.rvo.nl/subsidies-financing/innovation-credit) (NL) | Companies with a high-risk development project | Loan covering 25–50% of costs depending on size and collaboration, up to €10M for technical development | Development to market within 5 years |
| [Eurostars](https://english.rvo.nl/subsidies-financing/eurostars) | Consortium led by an innovative SME, at least two independent organisations from two participating countries | Funded nationally; in NL 50% for SMEs and research organisations, 40% for large companies, max €500,000 for the Dutch share | Collaborative R&D, TRL 4–7, up to 36 months |
| [EXIST Forschungstransfer](https://exist.de/en/programm/forschungstransfer/) (DE) | Research teams at German institutions, before founding | Phase I: up to 4 FTE for typically 18 months, plus up to €250,000 non-personnel costs; Phase II: up to €180,000 after founding | Spin-out preparation |
| [EIC Transition](https://eic.ec.europa.eu/eic-funding-opportunities/eic-transition_en) | Start-ups, SMEs or research organisations building on eligible EU-funded results (e.g. EIC Pathfinder, ERC Proof of Concept) | Grant up to €2.5M | From TRL 4 towards TRL 5–6 |
| [EIC Accelerator](https://eic.ec.europa.eu/eic-funding-opportunities/eic-accelerator_en) | Single start-ups and SMEs, including spin-outs | Grant up to €2.5M (max 70% of costs, TRL 6–8) and/or investment of €1M–€10M | Industrialisation and scale-up |

Other countries have their own equivalents, such as VLAIO in Flanders or Innovate UK; the logic below applies to them too.

## Sequencing Grants by Technology Readiness

The abundance of public money creates its own hazard: "grant chasing", applying to whatever call is open and bending the business model to fit it. That drains engineering time and leads to misaligned projects. Match the instrument to your [TRL]({filename}/bench-trap.md) and your [real capital needs]({filename}/true-cost-hardware-mvp.md).

![Chart of funding schemes by TRL: NWO Take-off Phase 1 at TRL 3–4, Eurostars at TRL 4–7, EIC Transition at TRL 4–6, EIC Accelerator at TRL 6–8, WBSO throughout]({static}/images/diagrams/deep-tech-funding-by-trl.svg)

### Feasibility (TRL 3–5)

While the instrument is still a bench prototype held together with [3D-printed parts]({filename}/3d-printing-to-cnc.md) and [legacy LabVIEW scripts]({filename}/labview-to-python.md), you don't need €2 million. You need enough to validate the market, pay someone to lead the effort and show that a commercial route exists. Take-off Phase 1 and EXIST are built for this. Use them for customer discovery: visiting the fabs and labs that could buy the instrument, building a [bottom-up market size]({filename}/market-analysis-trap-generic-tam.md) and securing [letters of intent]({filename}/securing-first-5-customers.md). See [how to budget an NWO Take-off grant for hardware]({filename}/nwo-takeoff-budget.md). Apply when you have a working TRL 4 prototype, a patent application or clear [freedom to operate]({filename}/navigating-background-ip.md), and a decision to make between a spin-off and an [asset carve-out]({filename}/asset-carveout-vs-spinoff.md).

### Collaborative development (TRL 4–7)

Once the market is validated, the engineering burden arrives: standardising the prototype, writing a [hardware abstraction layer]({filename}/hardware-abstraction-layer.md), designing a compliant chassis. If you lack some of those skills in-house, collaborative instruments fit well. Eurostars, for example, lets a Dutch team with an optical payload work with a German precision machine shop and a Belgian software company on a project of up to 36 months, building industrial relationships and the [low-volume supply chain]({filename}/supply-chain-resilience-niche-scientific-instrument.md) early. National schemes such as MIT or the innovation credit cover domestic projects without the cross-border overhead. Results from EU research projects can move on through EIC Transition. Large consortium projects need their own discipline; see [managing Horizon Europe consortia]({filename}/managing-horizon-europe-consortia.md).

### Industrialisation (TRL 6–8)

With a product-like system tested in a relevant environment, the expensive steps remain: [CE marking]({filename}/ce-marking-requirements.md), [low-volume manufacturing]({filename}/low-volume-manufacturing.md) and sales. The [EIC Accelerator]({filename}/eic-accelerator-deep-tech.md) is built for this stage. It expects you to show [additionality]({filename}/proving-additionality-deep-tech-grants.md), that private investors won't fund this step on their own, and to defend your plan before a jury. Applying with a TRL 4 bench prototype will not succeed. You need solid [work packages]({filename}/writing-grant-work-packages-execution-plan.md), [industry letters of support]({filename}/letters_support.md) and the maturity to answer investors' questions in person.

A typical sequence for a Dutch hardware team: Take-off Phase 1 to validate the market and settle the IP route; WBSO throughout for in-house R&D hours; Eurostars or MIT for the heavy engineering with partners; then the EIC Accelerator for CE marking, production and scale-up.

## What Every Evaluator Looks For

Strip away the branding and portals, and EIC, Eurostars and NWO proposals are scored on the same four questions.

1. **Excellence: is it technically sound and new?** Define the bottleneck in the state of the art and why current methods hit a wall in resolution, throughput or cost. Quantify your advantage ("cuts calibration time from six hours to ten minutes", not "significantly faster"), and state honestly where you are on the TRL scale.
2. **Impact: does anyone care, and will it change the market?** This is the most heavily weighted and most often failed section. Build a bottom-up market (if your instrument has 50 potential customers worldwide, own that number and show how a [high-margin, low-volume model]({filename}/economics-commercializing-niche-scientific-instrument.md) works), map yourself against the workarounds customers use today, and show you have rights to the [foreground and background IP]({filename}/navigating-background-ip.md). See [writing the impact pathway]({filename}/write-horizon-impact.md).
3. **Implementation: can this team deliver?** Time-bound work packages with owners, deliverables and milestones (for example core hardware, [software architecture]({filename}/labview-to-python.md), [CE marking]({filename}/ce-marking-requirements.md), pilot deployment), a real risk register (such as a single-sourced component and its fallback), and a team whose gaps are covered, by hiring or by an engineering partner.
4. **Additionality: why public money?** Show why private capital won't fund this phase yet, usually the mismatch between [venture timelines and niche hardware]({filename}/startup_trap.md), and how the grant crowds in private co-investment or customers afterwards, backed by [letters of support]({filename}/letters_support.md).

## Should You Hire a Grant Consultant?

The application burden has created an industry of grant-writing consultancies, from large firms to boutiques. A good one adds real value: translating science into the structure evaluators score, managing the portal, partner registrations and formatting, and checking budgets against funding rates and eligible-cost rules.

The danger is treating them as a black box. Three things go wrong when the founding team doesn't own the content:

* **A generic market story.** Consultants working from standard databases tend to inflate the market, claiming the whole semiconductor industry instead of the 50 labs that need your tool. Expert reviewers notice; see [the market analysis trap]({filename}/market-analysis-trap-generic-tam.md).
* **Skipped customer discovery.** If someone else answers "who will buy this and why?", you may win the grant and spend it on a product nobody wants.
* **A collapsed jury defence.** At the EIC interview, the jury questions you, not your consultant. If you didn't build the pricing, the work packages and the additionality argument yourself, it shows.

The rule: own the core, outsource the polish. You write the user requirements and technical milestones; you decide the economics, including a low-volume model if that is what the product needs; the consultant formats, edits and fits it to the template. The plan you submit should be the plan you will actually execute.

## Planning Beyond the Grant

Grants fund development milestones, not the long tail of supporting deployed instruments. Plan early for service, calibration and upgrades; see [recurring revenue for scientific instruments]({filename}/recurring-revenue-hardware.md) and [scaling without equity dilution]({filename}/scaling-niche-scientific-instrument-without-equity-dilution.md).

Need a committed industrial partner for your proposal? See our [grant collaboration and valorisation support for researchers]({filename}/pages/researchers.md).

## Related Reading
* [How to Budget an NWO Take-off Grant for Physical Hardware]({filename}/nwo-takeoff-budget.md)
* [Navigating the EIC Accelerator for Deep Tech Hardware]({filename}/eic-accelerator-deep-tech.md)
* [Managing Horizon Europe Consortia for Hardware Projects]({filename}/managing-horizon-europe-consortia.md)
* [Proving "Additionality": How to Justify Public Deep Tech Funding to Reviewers]({filename}/proving-additionality-deep-tech-grants.md)
* [Demystifying the Execution Plan: Writing Work Packages That Survive Jury Scrutiny]({filename}/writing-grant-work-packages-execution-plan.md)
* [Securing Industry Letters of Support Early]({filename}/letters_support.md)
* [Grant Funding and the Tech Trap: Building for Reviewers vs. Customers]({filename}/grant-funding-tech-trap-building-for-reviewers-vs-customers.md)
