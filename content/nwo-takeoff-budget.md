Title: How to Budget an NWO Take-off Grant for Physical Hardware
SEO_Title: NWO Take-off Grant Budget for Hardware: Phase 1 Guide
Category: Researchers
Tags: NWO Take-off, Grant Budgeting, Deep Tech Prototyping, Valorisation, Hardware Scaling, Knowledge Utilisation
CTA_Target: PI, TTO
Date: 2026-06-16
Modified: 2026-12-02
slug: how-to-budget-an-nwo-take-off-grant-for-physical-hardware
Summary: How to budget an NWO Take-off grant and other valorisation grants for physical hardware: the platform tax, CE marking, budget allocation and the justification.

NWO Take-off is one of the most useful instruments for Dutch researchers who want to commercialise their work. It has two phases. Phase 1 is a subsidy of €30,000 to €60,000 for a feasibility study of at most six months, for researchers at Dutch universities, university medical centres and a set of research institutes. Phase 2 is an interest-bearing loan of €50,000 to €450,000 for a newly founded start-up, for a project of up to two years (figures from NWO, checked December 2026; conditions change between calls). For a software idea, a Phase 1 budget goes a long way: a developer can build a prototype and test demand. For a physical scientific instrument, it is a thin margin. If you try to design a commercial enclosure, write a software stack and work through compliance from scratch, the money runs out before the first unit leaves the lab.

This guide covers how to allocate a Take-off budget, and other valorisation and prototyping grants, so that the money de-risks the commercial path for hardware instead of extending the research.

## The Platform Tax and the Redundant-R&D Trap

Moving software from an academic server to a commercial product is mostly a matter of engineering time and hosting. Moving a physical instrument from bench to product means paying the **Platform Tax**: power backplanes, standard enclosures, stable control software, a supply chain and CE marking. None of it is the science, and bench prototypes leave all of it out.

The most common mistake is to treat a valorisation grant as an extension of the research budget. The science is already proven; that is why the grant was awarded. Yet the reflex is to hire a generalist postdoc to make the bench setup "look commercial". Three months go to redesigning the enclosure, two to a half-finished [LabVIEW-to-Python migration]({filename}/labview-to-python.md), and the rest to a few machined parts. The result looks better and is still not reproducible. The money has gone into engineering that already exists elsewhere.

## A Budget Allocation for Hardware

Treat Phase 1 as an investment in commercial de-risking and architectural leverage. An indicative split:

| Line | Share | What it buys |
|---|---|---|
| Market validation and customer discovery | 15–20% | 15–20 structured interviews with potential users (other research groups, QA labs, industrial R&D), documented pain points, willingness to pay and alternatives, and a product specification based on what customers need |
| Productization engineering | 50–60% | Integrating your payload into an existing, reusable hardware and software architecture, via a productization partner or a platform you already have, rather than designing an enclosure and software stack from scratch |
| Regulatory pre-assessment | 10–15% | A CE gap analysis with a test house: which standards apply and which design choices would be expensive to fix later; see the [CE marking requirements guide]({filename}/ce-marking-requirements.md) |
| IP strategy and licensing | 5–10% | With your TTO: exclusive or non-exclusive licence, [asset carve-out or spin-off]({filename}/asset-carveout-vs-spinoff.md), and royalties that fit low-volume economics |

Validation comes first: too many grantees build a product nobody asked for. The productization line is the largest because it is where architectural reuse pays off. When the enclosure, power, DAQ and software layers already exist, the grant pays for integrating your novel part, your optics, cartridge or measurement algorithm, instead of rebuilding the common 80% for one product.

## Don't Leave CE Marking Out of the Budget

The most underestimated line in hardware valorisation is regulatory compliance. Research prototypes used in your own lab are generally outside CE marking, but the moment you plan to supply a first unit to an external lab, the instrument needs it. EMI shielding, thermal management, safety interlocks and third-party testing take specialised engineering and real money, and projects that leave them out run out of funding just short of the finish. Plan the pre-assessment in Phase 1 and the full compliance work in Phase 2 or the next funding round; [CE marking cost and timeline]({filename}/when-to-start-compliance-testing-ce-marking-measuring-instruments.md) gives the budget lines. Building on a standardised enclosure and power architecture shrinks this work, because the platform side of the compliance problem is solved once.

## Writing the Budget Justification

Reviewers look for evidence that you understand the gap between research and commercial deployment. Say explicitly that the Platform Tax exists and how your plan avoids paying it twice. Frame a productization partnership as de-risking and capital efficiency, not outsourcing: shared infrastructure, reuse and a shorter path to a first unit.

Include a [letter of support]({filename}/letters_support.md) from your execution partner with the technical deliverables, timeline and cost basis, so the committee can map each budget line to a milestone.

## For TTOs: Build the Path Before the Award

The same logic applies to larger proposals. In NWO programmes and Horizon Europe, the knowledge utilisation and impact sections now carry real weight, and "we will explore a spin-off after the project" is one of the fastest ways to lose points. A proposal that plans four years of prototyping and only then looks for a company or licensee ignores the Platform Tax; reviewers know a bench tool doesn't become a CE-marked instrument on its own.

TTOs can change that by matching PIs with an execution partner while the proposal is being written. A letter of support that sets out a division of labour, with the lab proving the science and the partner providing the enclosure, DAQ and software architecture and the route to market, turns the impact section into a plan. It also lets the proposal promise impact measures that go beyond patents and papers:

1. **Deployment:** a target date for supplying a first CE-marked unit to an external validation lab.
2. **Use:** measuring actual use of deployed instruments through [telemetry]({filename}/automated-telemetry-early-stage.md), with the customer's consent.
3. **People:** a route for the postdoc who built the prototype to move into the product team rather than out of hardware altogether.

See [moving beyond "patent and pray"]({filename}/patent-and-pray.md) for more on impact metrics and the [Horizon Europe impact pathway]({filename}/write-horizon-impact.md) for how to write it.

Stop treating Take-off and other prototyping grants as research extensions. Budget for execution, and give the hardware a real path to market. For the wider landscape, see the [guide to non-dilutive funding for deep-tech hardware]({filename}/funding-deep-tech-non-dilutive-grants.md).

Learn how Venturi Labs helps Principal Investigators [commercialize lab instruments without launching a startup]({filename}/pages/researchers.md).

## Related Reading
* [Non-Dilutive Funding for Deep-Tech Hardware in Europe: NWO, EIC, Eurostars]({filename}/funding-deep-tech-non-dilutive-grants.md)
* [Securing Industry Letters of Support Early: The Key to Winning NWO Grants]({filename}/letters_support.md)
* [Beyond "Patent & Pray": Why University Hardware IP Is Abandoned]({filename}/patent-and-pray.md)
* [The True Cost of a Hardware MVP]({filename}/true-cost-hardware-mvp.md)
* [CE Marking Cost and Timeline: When to Start Compliance Testing]({filename}/when-to-start-compliance-testing-ce-marking-measuring-instruments.md)
* [Proving "Additionality": How to Justify Public Deep Tech Funding to Reviewers]({filename}/proving-additionality-deep-tech-grants.md)
