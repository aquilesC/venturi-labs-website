Title: From Researcher to Systems Engineer: The 90-Day Transition Plan for Academic Founders
SEO_Title: Researcher to Systems Engineer: 90-Day Hardware Transition
Category: Researchers
Tags: Talent, Engineering, Systems Engineering, Career
CTA_Target: PI
slug: researcher-to-systems-engineer
Date: 2026-10-04
Modified: 2026-12-02
Summary: A 90-day plan for academic founders moving from researcher to systems engineer: the mindset shift, requirements, interfaces and design for reliability.

Researchers who decide to turn their instrument into a product discover that the skills that made the prototype possible are not the same skills that make a product possible. A PhD trains you to make something work once, under ideal conditions, and to explain why. A product has to work every time, for someone else, in conditions you do not control, and keep working for years.

The good news is that systems engineering can be learned on the job, and a researcher who built the prototype brings something no hired engineer has: a deep understanding of the physics. This plan describes how to make the shift in roughly 90 days, alongside real project work. For the project-level practices themselves, see [Why Every Academic Hardware Project Needs a Systems Engineer from Day One]({filename}/systems-engineer-day-one.md).

## Days 1–30: Change the Questions You Ask

The first month is about perspective. Practise asking different questions about your own instrument:

* Not "what is the best performance we can reach?" but "what performance does the user need, and how much margin do we have?"
* Not "does it work?" but "how do we know it works, and would someone else get the same result?"
* Not "what else could it measure?" but "what is the one measurement we must deliver reliably?"

Concrete tasks for this month:

1. **Write the requirements.** One page: users, the measurement they need, performance numbers, environment, constraints. Show it to two potential users and revise.
2. **Draw the architecture.** A block diagram of every subsystem, marking which parts are novel and which are standard.
3. **Start a risk list.** Ten technical risks, each with a way to test it.
4. **Put everything under version control.** CAD, schematics, code and documents.

## Days 31–60: Build the Engineering Habits

The second month introduces the discipline that turns a prototype into something reproducible:

1. **Interface documents.** Write down each boundary between subsystems: connectors, signals, data formats, mounting.
2. **Failure modes and effects analysis (FMEA).** For each subsystem, ask how it can fail, what the effect would be, and how you would detect or prevent it. Even a simple spreadsheet FMEA changes how you see the design.
3. **A verification plan.** For each requirement, define the test, the equipment and the pass criterion.
4. **Design reviews.** Present the design to people outside the project, ideally including an experienced hardware engineer, at a defined point such as before ordering parts for the next prototype.
5. **Learn the regulatory frame.** Read the essentials of CE marking for instruments (the Low Voltage and EMC directives, EN 61010-1 and EN 61326-1) and understand what goes into a [technical file]({filename}/creating-technical-file-ce-marking-measuring-instruments.md).

## Days 61–90: Connect Engineering to the Market

The third month links engineering decisions to customers and costs:

1. **Talk to users.** Run structured interviews about workflows and pain points, not feature wish lists; the [customer discovery guide]({filename}/avoiding-tech-trap-customer-discovery-guide-hardware.md) explains how.
2. **Cost the design.** Build a bill of materials with real quotes and estimate assembly and test time per unit. Identify the cost drivers.
3. **Make trade-offs explicit.** Use the requirements, risks and costs together to decide what to simplify, what to buy instead of build, and what to postpone to a later version.
4. **Plan the next build.** Define what the next prototype must prove and when the design will be frozen.

## Where to Learn More

Structured resources help: the INCOSE Systems Engineering Handbook is the standard reference, and short courses on systems engineering, FMEA and design for manufacture are widely available. The fastest learning, however, comes from working next to experienced engineers on a real product, which is why we built our productization model around postdocs leading their own instrument with an engineering team around them (see [Building Commercial Pathways for Postdocs]({filename}/paths-postdocs.md)).

## What Does Not Change

Becoming a systems engineer does not mean giving up scientific rigour. It means applying it to a different question: not only "is this effect real?" but "can this instrument deliver it, reliably, for someone else?" Researchers who make that shift often become the most effective product leads, because they can judge both the physics and the engineering.

Learn how Venturi Labs helps Principal Investigators [commercialize lab instruments without launching a startup]({filename}/pages/researchers.md).

## Related Reading

* [Why Every Academic Hardware Project Needs a Systems Engineer from Day One]({filename}/systems-engineer-day-one.md)
* [Systems Engineering Solutions to Break Free from the Tech Trap]({filename}/systems-engineering-solutions-break-free-tech-trap.md)
* [Creating the Technical File for CE Marking for Measuring Instruments]({filename}/creating-technical-file-ce-marking-measuring-instruments.md)
* [Building Commercial Pathways for Postdocs: How TTOs Can Stop the Deep Tech Brain Drain]({filename}/paths-postdocs.md)
* [The "Scipreneur" Gap: Why Europe's Hardware Postdocs Leave Deep Tech]({filename}/scipreneur-gap.md)
