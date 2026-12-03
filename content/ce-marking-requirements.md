Title: CE Marking for Scientific Instruments: LVD, EMC (EN 61326) and the Technical File
SEO_Title: CE Marking for Scientific Instruments: LVD, EMC, EN 61010
Category: Engineering
Tags: Compliance, CE Marking, EN 61010-1, EN 61326-1, Low Voltage Directive, EMC Directive
CTA_Target: Engineering, PI, TTO
slug: ce-marking-requirements
Date: 2026-05-19
Summary: CE marking for scientific instruments: which EU directives apply (LVD, EMC, RoHS), EN 61010-1 and EN 61326-1, and how to make a bench prototype certifiable.
Modified: 2026-12-03
Image: images/diagrams/ce-marking-route-lab-instrument.png

When a scientific instrument reaches Technology Readiness Level (TRL) 4, it usually exists as a functional but fragile prototype on an academic bench: exposed wiring, unshielded boards, repurposed power supplies and a PhD student who knows which BNC cable to wiggle when the baseline drifts. The moment that instrument is placed on the market in the European Economic Area (EEA), whether sold or supplied to an industrial partner, it must carry a CE mark. Research-use informality stops applying at that point.

For most laboratory and measuring equipment, CE marking is a self-declaration: no notified body has to approve the instrument. That makes it look like paperwork. It isn't. The declaration has to be backed by test evidence against harmonised standards, and whether that evidence can be produced is decided by the physical architecture of the instrument: how mains power is segregated, how the enclosure is earthed, how cables leave the box. This guide covers what applies, what the standards test, and why bench prototypes so often fail.

## Which EU Directives Apply to a Scientific Instrument

You must declare conformity with every directive that applies to the product. For mains-powered laboratory and measuring equipment, three almost always apply:

| Directive | What it covers | Harmonised standard used for lab equipment | Conformity route |
|---|---|---|---|
| [Low Voltage Directive (LVD) 2014/35/EU](https://eur-lex.europa.eu/eli/dir/2014/35/oj) | Electrical safety of equipment rated 50–1000 V AC or 75–1500 V DC: shock, fire, mechanical and thermal hazards | **EN 61010-1** (safety of electrical equipment for measurement, control and laboratory use) | Internal production control (Module A): self-declaration, no notified body |
| [EMC Directive 2014/30/EU](https://eur-lex.europa.eu/eli/dir/2014/30/oj) | Electromagnetic emissions the instrument produces and its immunity to interference from its surroundings | **EN 61326-1** (EMC requirements for measurement, control and laboratory equipment) | Module A; a notified body is optional (Module B + C) |
| [RoHS Directive 2011/65/EU](https://eur-lex.europa.eu/eli/dir/2011/65/oj) | Restricted substances (lead, cadmium, mercury, hexavalent chromium and others) in every homogeneous material | **EN IEC 63000** (technical documentation for RoHS assessment) | Module A |

Depending on the design, others may also apply: the Machinery Directive for instruments with significant moving parts, the Radio Equipment Directive (which replaces the LVD and EMC routes) if the instrument contains Wi-Fi or Bluetooth, and the Pressure Equipment Directive for some fluidic systems. Note that the LVD's lower voltage limit refers to the supply rating, not the payload: a 5 V sensor board inside a box with a 230 V mains inlet still falls under the LVD.

Whatever the route, the manufacturer compiles a [technical file]({filename}/creating-technical-file-ce-marking-measuring-instruments.md), signs an EU Declaration of Conformity, affixes the CE mark and keeps the documentation available for ten years after the last unit is placed on the market.

![Diagram: the Low Voltage, EMC and RoHS directives map to EN 61010-1, EN 61326-1 and EN IEC 63000, which feed the technical file, the EU Declaration of Conformity and the CE mark]({static}/images/diagrams/ce-marking-route-lab-instrument.svg)

## EN 61010-1: Electrical and Mechanical Safety

EN 61010-1 is how you show conformity with the LVD for laboratory equipment. It is prescriptive about how an instrument must be built, and it evaluates:

* **Protection against electric shock:** insulation, creepage (the shortest path between conductors along a surface) and clearance (the shortest path through air).
* **Protection against mechanical hazards:** enclosure stability, sharp edges and moving parts.
* **Resistance to mechanical stresses:** impact and drop tests on the enclosure.
* **Protection against the spread of fire:** flame-retardant materials and containment of single-fault failures.
* **Surface temperatures:** limits on what users can touch, which are lower for metal than for plastic.
* **Fluid hazards:** spills and leaks, relevant for microfluidics or liquid cooling.

The [Low Voltage Directive guide]({filename}/navigating-low-voltage-directive-ce-marking-measuring-instruments.md) goes deeper on bonding, creepage and single-fault analysis.

## EN 61326-1: Electromagnetic Compatibility

EN 61326-1 tests two things. **Emissions:** conducted emissions on the mains lead and radiated emissions from the enclosure and cables must stay under the limits for the instrument's class. **Immunity:** the instrument must keep working, or recover within the behaviour it declares, when hit with electrostatic discharge (ESD), fast transients, surges and RF fields.

Measuring instruments are caught on both sides. FPGA clocks, switching regulators and stepper drivers turn internal ribbon cables into antennas, while femtoampere transimpedance amplifiers and photodetector arrays next to them need a quiet environment to meet their specified signal-to-noise ratio during immunity testing. Safety errors are usually visible in an inspection; EMC failures are found in a chamber at day rates, which is why they dominate CE budgets.

Passing first time means treating the enclosure as a continuous Faraday cage: conductive gaskets along panel seams to remove slot antennas, filtered or 360-degree shield-bonded bulkhead connectors on every cable that leaves the box, and software that recovers cleanly from a disturbed bus. See [EMI shielding for EN 61326-1]({filename}/demystifying-emi-shielding-ce-marking-measuring-instruments.md), [standardised I/O]({filename}/standardizing-io.md) and the [hardware abstraction layer]({filename}/hardware-abstraction-layer.md).

## Why Bench Prototypes Fail Compliance

Academic funding rewards novelty. A postdoc gets no career credit for an LVD-compliant power bay or continuous shielding, so every shortcut taken to publish faster becomes regulatory debt that has to be paid back during productization:

* **Open-frame, non-conductive construction:** optical breadboards, 3D-printed PLA brackets and acrylic covers fail flammability, impact and radiated-emissions tests.
* **Improvised grounding and power:** daisy-chained wall-wart supplies and arbitrary signal grounds create ground loops and fail protective-earth bonding.
* **Fragile control software:** LabVIEW VIs wired straight to DAQ registers with no fault states lock up under ESD and fast-transient immunity tests. [Moving to Python]({filename}/labview-to-python.md) with a hardware abstraction layer is rarely in the original budget.

Putting a sheet-metal box around a TRL 4 setup does not fix any of this. Spin-offs that try it typically spend their first year and a large share of their seed money re-engineering the enclosure, power and I/O, the 80% of the instrument that is not their science, and then underestimate [when to start testing and what it really costs]({filename}/when-to-start-compliance-testing-ce-marking-measuring-instruments.md). For TTOs this is worth checking during a [TRL 4 audit]({filename}/trl-4-audit-tto.md), before a spin-off is incorporated.

## The TRL 4 to Commercial Hardware Compliance Checklist

Before booking a certified test house, make sure the engineering team has addressed the following.

### Ground Pathways (Protective Earth)

Under EN 61010-1, any accessible conductive part that could become live if basic insulation fails must be connected to the protective earth terminal.

* Rate the protective earth (PE) conductor to carry the maximum fault current until the overcurrent protection trips.
* Verify continuity of the bonding path. The resistance between the PE terminal and accessible metal parts must typically stay below 0.1 Ω under the test current.
* Never rely on a structural screw, hinge or anodised extrusion as the earth path; use dedicated studs, serrated washers and braided straps.

### Fuse Selection and Fault Protection

* Place overcurrent protection on all ungrounded mains conductors.
* Size fuses for the maximum normal operating current and the start-up inrush current.
* Select fuses with adequate breaking capacity for the mains voltage.
* Use internal supplies (for example 24 V DC DIN-rail units) with built-in short-circuit and thermal overload protection.

### Power and Voltage Zoning

* Keep mains wiring in a separate, finger-safe (IP2X) earthed compartment with a filtered IEC inlet and pre-certified AC-DC supplies.
* Let only safety extra-low voltage (SELV) DC rails into the payload bay, so changes to the science boards cannot break primary-to-secondary creepage and clearance.
* Set EN 61010-1 creepage and clearance rules (pollution degree 2 for a typical lab) in the PCB design tool before layout starts.

### Thermal Calculations and Heat Resistance

* Check that handles, knobs, touchscreens and panels stay below the standard's touch-temperature limits in normal use and under single faults such as a blocked fan.
* Calculate the internal thermal load and keep components within their ratings; see [thermal management for deep tech payloads]({filename}/thermal-management-deep-tech.md).
* Use wire insulation and structural plastics rated for the internal ambient temperature and the standard's flammability requirements (for example UL 94 V-0).

### EMC Pre-Screening

* Scan seams and cable penetrations with near-field probes before the formal test.
* Apply ESD to every user-accessible surface and connector and confirm the software recovers without a restart.

## Designing Compliance In

A failed CE test costs more than the lab fee: it costs the months of redesign and the delayed first delivery. That is why engineering a custom enclosure and power backplane for every low-volume instrument is such a drain on capital. A shared, modular architecture, with an earthed and gasketed extrusion chassis, a separate mains compartment and standard filtered I/O plates, is designed to solve most of the platform side of EN 61010-1 and EN 61326-1 once, so that each new instrument only has to verify its own payload. We describe that approach in [design for CE compliance with a modular chassis]({filename}/modular-chassis-design-ce-marking-measuring-instruments.md), and it is the basis of [the Science Breadboard]({filename}/breadboard.md).

## FAQ

**Does a research prototype need a CE mark?**
CE marking applies when a product is placed on the EU market or put into service, including when it is supplied to another organisation, paid or not. An instrument built and used only inside your own lab is generally not placed on the market. Check the specific situation with your compliance advisor or test house before supplying a prototype to a partner.

**Do I need a notified body?**
Not for the LVD, and not for the EMC Directive if you test against the harmonised standards yourself or through a test house. The manufacturer self-declares. A notified body becomes relevant under other directives or if you choose the EMC Module B route.

**Which standards apply to a laboratory instrument?**
For most mains-powered lab and measuring equipment: EN 61010-1 for safety, EN 61326-1 for EMC and EN IEC 63000 for RoHS documentation. Some product types have additional parts of EN 61010 (for example, part 2-010 for laboratory heating equipment).

**What goes in the technical file?**
Design drawings and schematics, a risk assessment, test reports, a list of applied standards, the bill of materials with RoHS evidence, user instructions and the signed Declaration of Conformity. See [creating the technical file]({filename}/creating-technical-file-ce-marking-measuring-instruments.md).

**When should testing start?**
Compliance decisions start at the TRL 4 architecture freeze; pre-compliance screening belongs at TRL 5, while there is still budget for a PCB revision. See [when to start compliance testing and what it costs]({filename}/when-to-start-compliance-testing-ce-marking-measuring-instruments.md).

Explore how our [Science Breadboard & modular engineering platform]({filename}/pages/platform.md) is designed to speed up scientific instrument development.

## Related Reading

* [CE Marking Cost and Timeline: When to Start Compliance Testing]({filename}/when-to-start-compliance-testing-ce-marking-measuring-instruments.md)
* [Navigating the Low Voltage Directive for Measuring Instruments]({filename}/navigating-low-voltage-directive-ce-marking-measuring-instruments.md)
* [EMI Shielding and EN 61326-1 Compliance for Measuring Instruments]({filename}/demystifying-emi-shielding-ce-marking-measuring-instruments.md)
* [Creating the Technical File for CE Marking]({filename}/creating-technical-file-ce-marking-measuring-instruments.md)
* [Design for CE Compliance: Modular Chassis for Measuring Instruments]({filename}/modular-chassis-design-ce-marking-measuring-instruments.md)
* [Thermal Management for Deep Tech Payloads]({filename}/thermal-management-deep-tech.md)
