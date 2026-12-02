Title: Why Every Academic Hardware Project Needs a Systems Engineer from Day One
SEO_Title: Why Academic Hardware Needs a Systems Engineer on Day One
Category: Engineering
Tags: Systems Engineering, Hardware, Academia, Productization
CTA_Target: Engineering
slug: systems-engineer-day-one
Date: 2026-10-04
Modified: 2026-12-02
Summary: Why academic hardware projects need a systems engineer from day one: requirements, interfaces and design for manufacture that close the bench-to-product gap.

Academic hardware projects usually start with a physicist or chemist and a question. The first prototype answers the question, and every later version inherits its structure: wiring that grew around the experiment, software written for one person, mechanics designed for one optical table. By the time someone asks whether the instrument could be built ten times, most of the decisions that determine the answer have already been made.

A systems engineer's job is to make those decisions deliberately, early, while they are still cheap to change. This does not require a large team or heavy process. On an academic project, it can be one person spending part of their time on the right activities from the first week.

## What a Systems Engineer Actually Does

In a small hardware project, systems engineering comes down to a handful of concrete activities:

| Activity | Output | Why it matters early |
|---|---|---|
| Capture requirements | A short, prioritized list of what the instrument must do, with numbers | Stops the scope from drifting with every new experiment |
| Define the architecture | A block diagram of subsystems and how they connect | Makes it possible to split work and swap parts |
| Control interfaces | Interface control documents for mechanical, electrical, data and software boundaries | Lets people work in parallel without breaking each other's work |
| Manage risk | A living list of technical risks, with tests that retire them | Puts effort where uncertainty is highest |
| Plan verification | How each requirement will be tested | Turns "it works" into evidence |

None of this replaces the science. It gives the science a structure that can survive contact with a second user, a second unit and a regulator.

## Requirements: Write Them Before the Second Prototype

The most valuable document in an early project is often one page long. It states who will use the instrument, what measurement it must deliver, with what performance (range, resolution, stability, throughput), in what environment, and under which constraints (size, power, cost, safety). Separate **must-haves** from **nice-to-haves**, and tie each must-have to a user need.

This is also the strongest defence against the [Tech Trap]({filename}/escaping-tech-trap-why-perfect-prototypes-fail.md): when a new idea appears, the team can ask which requirement it serves, rather than adding it because it is interesting.

## Architecture and Interfaces: Separate the Novel From the Standard

Most of an instrument is not novel. Power distribution, data acquisition, control software, enclosure and safety systems are needed by every instrument, while the scientific payload is unique. A good early architecture draws a clear boundary between the two, so that the standard part can be built from proven modules, the novel part can keep evolving, and the boundary between them is documented.

That boundary is the core of our [Science Breadboard approach]({filename}/breadboard.md). In software, the same principle leads to a [hardware abstraction layer]({filename}/hardware-abstraction-layer.md) and to replacing monolithic [LabVIEW applications with layered Python]({filename}/labview-to-python.md).

Interface control documents need not be elaborate. A shared table of connectors, pinouts, voltages, data formats and mechanical mounting points, kept under version control, prevents most integration surprises.

## Risk-Driven Development

Early prototypes should be built to answer the riskiest questions first. List the technical unknowns (will the signal-to-noise ratio hold outside a shielded room? can the alignment survive transport? will the detector stay stable over an eight-hour run?) and plan small experiments that answer each one. This keeps prototypes focused and makes progress measurable, which also helps in grant reporting.

## Plan Compliance and Verification From the Start

CE marking, safety and EMC are system-level properties. They depend on grounding, enclosure design, cable routing and power architecture, all of which are fixed early. A systems engineer brings these constraints into the architecture instead of discovering them at the test house; see [when to start compliance testing]({filename}/when-to-start-compliance-testing-ce-marking-measuring-instruments.md). The same applies to verification in general: for each requirement, decide early how it will be tested and with what equipment.

## Configuration and Documentation

Version-control everything: CAD, schematics, firmware, software and the requirement and interface documents. Record which versions make up each prototype. It sounds like overhead until the first time a working prototype cannot be reproduced because nobody knows which firmware it ran.

## How to Do This Without a Full-Time Systems Engineer

Most academic groups cannot hire a dedicated systems engineer. Workable alternatives:

* **Assign the role.** Make one experienced postdoc or engineer responsible for requirements, interfaces and risks, with protected time for it.
* **Borrow the discipline.** Use design reviews at key points (concept, design freeze, before building the next prototype) with an external engineer present.
* **Build on a platform.** Starting from an existing, documented instrument architecture removes much of the systems work, because the standard subsystems and their interfaces already exist.

Researchers who take on this role themselves will find a structured learning path in [From Researcher to Systems Engineer: The 90-Day Transition Plan]({filename}/researcher-to-systems-engineer.md).

Explore how our [Science Breadboard & modular engineering platform]({filename}/pages/platform.md) supports scientific instrument development.

## Related Reading

* [From Researcher to Systems Engineer: The 90-Day Transition Plan for Academic Founders]({filename}/researcher-to-systems-engineer.md)
* [Systems Engineering Solutions to Break Free from the Tech Trap]({filename}/systems-engineering-solutions-break-free-tech-trap.md)
* [CE Marking for Measuring Instruments: When to Start Compliance Testing]({filename}/when-to-start-compliance-testing-ce-marking-measuring-instruments.md)
* [Best Practices for Custom Instrument Prototyping for Big Science Facilities]({filename}/best-practices-custom-instrument-prototyping-big-science.md)
