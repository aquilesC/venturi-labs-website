Title: Custom Instrument Prototyping for Big Science and Research Institutes: Best Practices
SEO_Title: Big Science Instrument Prototyping: Best Practices Guide
Category: Engineering
Tags: Big Science, Metrology, Prototyping, Systems Engineering, EPICS, Productization
CTA_Target: Engineering, PI, TTO
slug: best-practices-custom-instrument-prototyping-big-science
Date: 2026-10-31
Summary: Best practices for custom instrument prototyping for synchrotrons, accelerators and metrology institutes, and turning one-off builds into repeatable products.
Modified: 2026-12-03
Image: images/diagrams/big-science-core-and-adapter.png

Delivering a specialised measurement instrument to a university lab is forgiving. Delivering one to a synchrotron beamline, a high-field magnet lab, a fusion experiment or a national metrology institute is not. In a university basement, if a mount drifts or a USB serial port drops out, a graduate student walks in and resets the controller. At a Big Science facility, beamtime is allocated months ahead, the hall may be closed to people during operation, and one unrecoverable fault can cost an entire experimental campaign.

Whether the job is an ultra-high-vacuum diffractometer, a cryogenic beam diagnostic or a multi-channel plasma interferometer, the instrument has to be engineered as a facility subsystem from the first sketch. This guide covers the engineering practices that make that work, how to pass facility safety review, and how to avoid the most common commercial mistake: rebuilding every instrument from scratch.

## What Facilities Expect: A Checklist

| Facility requirement | What it means for the design |
|---|---|
| Integration with the control system | A clean API that can be exposed as EPICS process variables or a TANGO device server |
| Hardware timing | Acceptance of facility triggers (TTL, NIM, [White Rabbit](https://white-rabbit.web.cern.ch/)) directly in hardware, not in software polling loops |
| Unattended, hands-off operation | Motorised, encoded axes and remote calibration; nobody can enter the hutch during beam |
| Electrical safety review | EN 61010-1 and EN 61326-1 compliance, segregated mains, documented interlocks |
| Vacuum and cleanliness | Low-outgassing materials, vented fasteners, no particle-shedding fans near the beam |
| Fast repair | Line-replaceable modules that a technician can swap in a short access window |
| Data formats | Output in [HDF5](https://www.hdfgroup.org/solutions/hdf5/)/[NeXus](https://www.nexusformat.org/) or the facility's standard format, with metadata |
| Remote diagnosis | Telemetry and fault logs that support engineers can read without being on site |

## Decouple the Physics Payload From the Control Infrastructure

The most common failure in experimental hardware is point-to-point coupling between the novel sensing geometry and the control electronics: custom conditioning boards wired straight into consumer acquisition cards and driven by one monolithic [LabVIEW program]({filename}/labview-to-python.md).

When such an instrument arrives at a facility, integration engineers immediately ask how it exposes its process variables to their supervisory control system, typically [EPICS](https://epics-controls.org/) or [TANGO Controls](https://www.tango-controls.org/). If the state machine is trapped inside a GUI event loop, integration stalls. The architecture that avoids this has three layers:

* **Deterministic low-level control.** Interlocks, fast PID loops and trigger synchronisation run on a microcontroller or FPGA backplane, independent of the host operating system.
* **A protocol-agnostic software boundary.** A [hardware abstraction layer (HAL)]({filename}/hardware-abstraction-layer.md) exposes calibrated physical quantities in SI units through a documented API. Wrapping that API as an EPICS IOC or a TANGO device server is then a configuration job, not a rewrite.
* **Industrial I/O.** Instead of ribbon cables and BNC patch panels, use [positive-locking industrial connectors]({filename}/standardizing-io.md) (M12, LEMO, vacuum Sub-D feedthroughs) with 360-degree shielded backshells.

## Deterministic Timing and Data Acquisition

In a university setup, reading a sensor over USB every 50 ms from a desktop OS is normal. At a pulsed source or storage ring with MHz repetition rates, operating-system jitter makes software polling useless.

* **Hardware-timed triggers:** facility timing signals go directly into hardware counters and FPGA state machines, with nanosecond-level determinism.
* **Streaming decoupled from the interface:** high-rate detector data flows through DMA ring buffers into HDF5 or NeXus files without waiting for a GUI thread to redraw a plot.
* **Explicit state contracts:** every sensor and actuator driver behind the HAL follows the same state machine, so the facility network sees consistent, asynchronous interfaces.

## Electromagnetic Immunity and Signal Integrity

Experimental halls contain pulsed supplies switching thousands of amperes, RF cavities and large vacuum pumps on noisy mains. A prototype built with unshielded jumpers and single-ended coax will be swamped by noise before the beam is on. Treat [EN 61326 and CE requirements]({filename}/ce-marking-requirements.md) as survival rules rather than paperwork:

1. **Galvanic isolation and star grounding:** isolate the analog front-end from the digital control plane with low-capacitance digital isolators and isolated DC-DC converters, so facility ground loops don't inject mains hum into transimpedance amplifiers.
2. **Differential signalling and shielded enclosures:** replace single-ended analog runs with differential links through shielded bulkheads, inside [machined, gasketed enclosures]({filename}/3d-printing-to-cnc.md).
3. **Placement against radiation:** digitise close to the detector unless the radiation field forbids it; then bridge to a protected rack with differential analog over twinax or with optical fibre.

## Thermal and Mechanical Budgets

When an instrument needs nanometre stability or picometre path-length control, thermal gradients are mechanical errors. A 5 W DC-DC converter next to a kinematic mirror mount can cause hours of creep after power-up. Set a formal thermal and structural budget before cutting metal, with a [systems engineer involved from day one]({filename}/systems-engineer-day-one.md). Put dissipating electronics in thermally isolated bays or on liquid-cooled plates, avoid vibrating, particle-shedding fans near optics, and use conductive paths and isolated thermal zones; see [thermal management for deep tech]({filename}/thermal-management-deep-tech.md).

## Safety Review and Zero-Access Maintenance

No custom instrument is energised on a national laboratory floor without an electrical and mechanical safety review, usually against [EN 61010-1 and EN 61326-1]({filename}/ce-marking-requirements.md). Build compliance into the prototype rather than a post-delivery checklist:

1. **Segregated mains and high voltage:** physical barriers, documented creepage and clearance, certified supplies with overcurrent protection.
2. **Hardwired fail-safe interlocks:** vacuum gate valves, class 3B/4 laser shutters and cryogenic heaters wired to safety relays that de-energise when the facility interlock opens.
3. **Independent watchdogs:** hardware watchdog timers and thermal cut-outs that close valves, disarm lasers and ramp down high voltage even if the host computer freezes.
4. **Line-replaceable units:** when the hall is locked for radiation safety or cleanliness, maintenance windows are short. Group wear parts and high-stress electronics into kinematic, drop-in modules a technician can swap quickly.

## Remote Operation and Telemetry

The hall is often closed during operation and the instrument may run unattended for days. Every alignment axis, calibration routine and gain setting must be motorised and remotely controllable, and the instrument must record enough of its own health to explain what happened when a run fails. The [telemetry and remote diagnostics guide]({filename}/automated-telemetry-early-stage.md) covers the flight-recorder design, publishing health channels on EPICS or TANGO, and working with air-gapped facility networks.

## From One-Off Builds to Repeatable Products

The commercial danger of Big Science work is the bespoke contract-engineering trap. Spin-offs win two or three prestigious contracts for synchrotrons or metrology labs, design a new chassis, PCB set and software stack for each, and plateau at five employees selling engineering hours at thin margins. The contracts are valuable, bringing revenue and credibility without dilution, but only if the second and third builds reuse the first.

Even exotic facility instruments are mostly recurring infrastructure. Separate the two layers deliberately:

* **The standard core, never redesigned:** power distribution and interlock backplane, timing and DAQ controller, HAL, thermal management and a compliant rack enclosure.
* **The application adapter, configured per customer:** the flange that mates to the facility's chamber, the wavelength-specific optics, and the thin EPICS or TANGO mapping on top of the HAL.

![Diagram: a per-customer application adapter (chamber flange, payload optics, EPICS or TANGO mapping) on top of a frozen standard core (power and interlocks, timing and DAQ, HAL, thermal management, rack enclosure)]({static}/images/diagrams/big-science-core-and-adapter.svg)

Then follow three rules:

1. **Freeze the datasheet after unit two.** Use the first deployment, often won through a [public tender]({filename}/navigating-procurement-cycles-custom-instrument-prototyping-big-science.md), to find edge cases. After the second unit commissions, stop modifying the core and offer option packages (a UHV option, a cryogenic stage) with fixed part numbers instead.
2. **Price the product, not the hours.** Replace itemised engineering quotes with a datasheet, a base price and support tiers, as described in [pricing niche instruments]({filename}/how-to-price-niche-scientific-instrument.md). Facility scientists and PIs can then write the instrument into [Horizon Europe consortium proposals]({filename}/managing-horizon-europe-consortia.md) directly.
3. **Keep the platform IP unencumbered.** Make sure no early customer gets co-ownership of, or a veto over, the standard core; see [managing IP in Big Science collaborations]({filename}/managing-ip-custom-instrument-prototyping-big-science.md).

## Big Science as a Bridge to Industry

For metrology and inspection hardware, the largest commercial prize is often industry: semiconductor fabs, photonics lines, advanced manufacturing. Jumping from a university breadboard straight into a fab rarely works. Labs optimise for peak sensitivity and flexibility; fabs optimise for uptime, automated handling and contamination control, and will disqualify a TRL 4 apparatus on sight. See [selling to fabs vs. labs]({filename}/selling-to-fabs-vs-labs.md).

National metrology institutes (PTB, NIST, VSL), synchrotron sources and industrial pilot lines (imec, CEA-Leti, Fraunhofer institutes) sit in between. They demand physics performance beyond catalogue tools, while enforcing remote operation, safety review, cleanliness and documentation close to what a fab requires. An instrument built to these practices arrives at its first industrial evaluation with operating logs, safety sign-offs and data cross-checked against reference standards rather than plots from an open optical table. And if the HAL was built protocol-agnostic, the same core that speaks EPICS at a beamline can speak SECS/GEM or OPC UA in a fab through another thin adapter, without touching the measurement code. Industrial safety guidelines such as SEMI S2 then become a manageable step instead of a redesign.

## FAQ

**Which control systems do Big Science facilities use?**
Most accelerator and synchrotron facilities use EPICS or TANGO Controls. Design the instrument's software around an API that can be exposed through either.

**Does an instrument for a research facility need CE marking?**
If it is supplied to another organisation in the EU, CE marking generally applies, and facility safety reviews check against the same standards (EN 61010-1, EN 61326-1). See the [CE marking guide]({filename}/ce-marking-requirements.md).

**How do I stop each facility contract becoming a new R&D project?**
Separate a standard core from a per-customer adapter, freeze the core after the second unit, and price option packages instead of engineering hours.

**Who owns the IP from a facility collaboration?**
That depends on the contract and consortium agreement. Negotiate it before work starts so the reusable platform stays yours; see [managing IP in Big Science projects]({filename}/managing-ip-custom-instrument-prototyping-big-science.md).

If you need an instrument built to these practices, see our [custom instrument prototyping services for research institutes]({filename}/pages/instrument-prototyping-services.md). The shared modules behind them are described on the [Science Breadboard platform page]({filename}/pages/platform.md).

## Standards and Sources
* [EPICS](https://epics-controls.org/) and [TANGO Controls](https://www.tango-controls.org/): the open-source control systems used at most accelerator and synchrotron facilities.
* [White Rabbit](https://white-rabbit.web.cern.ch/): CERN's open Ethernet-based timing and synchronisation technology.
* [NeXus](https://www.nexusformat.org/) data format, built on [HDF5](https://www.hdfgroup.org/solutions/hdf5/).
* EU [public procurement thresholds](https://single-market-economy.ec.europa.eu/single-market/public-procurement/legal-rules-and-implementation/thresholds_en), which decide when a facility must run an open tender.
* The [Low Voltage](https://eur-lex.europa.eu/eli/dir/2014/35/oj) and [EMC](https://eur-lex.europa.eu/eli/dir/2014/30/oj) directives, behind EN 61010-1 and EN 61326-1.

## Related Reading
* [Telemetry and Remote Diagnostics for Scientific Instruments]({filename}/automated-telemetry-early-stage.md)
* [Navigating Procurement Cycles in Custom Instrument Prototyping for Big Science]({filename}/navigating-procurement-cycles-custom-instrument-prototyping-big-science.md)
* [Managing IP in Big Science Hardware Collaborations]({filename}/managing-ip-custom-instrument-prototyping-big-science.md)
* [Managing Horizon Europe Consortia for Hardware Projects]({filename}/managing-horizon-europe-consortia.md)
* [Why We Built a Hardware Abstraction Layer for Niche Instruments]({filename}/hardware-abstraction-layer.md)
* [CE Marking for Scientific Instruments: LVD, EMC and the Technical File]({filename}/ce-marking-requirements.md)
* [Crossing the Divide: Selling Deep Tech to Industrial Fabs vs. Academic Labs]({filename}/selling-to-fabs-vs-labs.md)
