Title: Telemetry and Remote Diagnostics for Scientific Instruments: Flight Recorders, Field Data and Iteration
SEO_Title: Telemetry & Remote Diagnostics for Scientific Instruments
Category: Engineering
Tags: Telemetry, Remote Diagnostics, Engineering, Iteration, Big Science
CTA_Target: Engineering
slug: automated-telemetry-early-stage
Date: 2026-10-04
Modified: 2026-12-02
Summary: Telemetry for scientific instruments: what to log, the flight-recorder pattern, remote diagnostics at air-gapped facilities and using field data to iterate.

The first instruments to leave the lab are the most informative ones you will ever build. They run in conditions you did not test, operated by people who did not design them, and they fail in ways you did not predict. Without telemetry, almost all of that information is lost. You hear about a problem weeks later, in an email that says "it stopped working", and you try to reconstruct what happened from memory.

Automated telemetry, meaning the systematic, continuous recording of an instrument's health and usage, turns those early units into a source of engineering data. This article covers what to record, how to build it into an early-stage instrument, and how to use it without creating problems for customers.

## What to Record

Telemetry for a scientific instrument is not the measurement data itself. It is the context around it:

| Category | Examples | What it tells you |
|---|---|---|
| Health | Internal temperatures, supply voltages and currents, fan speeds, vacuum or pressure, laser diode current | Drift, degradation, environmental stress |
| Events | Errors, warnings, interlock trips, restarts, firmware and software updates | Failure modes and their frequency |
| Usage | Operating hours, measurement counts, methods used, source hours | Wear, duty cycles, which features matter |
| Configuration | Serial number, hardware revision, software and firmware versions, calibration state | Which units and versions are affected by a problem |

Record health values at a steady rate, events as they happen, and configuration whenever it changes. Always use timestamps in UTC so logs from different instruments and sites line up.

## The Flight Recorder Pattern

The most useful design for early instruments is a **flight recorder**: the instrument continuously writes telemetry to local storage, keeping a rolling window of recent history plus a permanent record of events. When something goes wrong, the minutes before the fault are already captured.

A practical implementation:

* **Local first.** Write structured records (for example one JSON object per line) to a rotating log on the instrument PC or embedded controller. Telemetry must keep working when there is no network.
* **One collection point.** Collect values through the [hardware abstraction layer]({filename}/hardware-abstraction-layer.md), so every driver reports health in the same format and new components are covered automatically.
* **Low overhead.** Telemetry should never slow down acquisition. Run it in a separate thread or process with bounded buffers.
* **Easy export.** Provide a one-click "support bundle" that packages recent logs and configuration, so a customer without a network connection to you can still send it.
* **Pre-fault capture.** Alongside the slow health log, keep a short high-rate ring buffer (for example the last 60 seconds of sensor and actuator states at full bandwidth) and freeze it to disk the moment a fault or interlock trips. That window usually explains the failure.

## Getting Data Off the Instrument

Many labs and almost all fabs restrict network access, so plan for several routes:

1. **Opt-in online upload** over HTTPS or a lightweight messaging protocol such as MQTT, to a server you control, when the customer agrees.
2. **Manual export** of support bundles when the instrument is offline or behind strict firewalls.
3. **Service visits** where the engineer pulls the full log history.

Design for the most restrictive case first. A telemetry system that only works with an internet connection will not work in many of the places scientific instruments are installed.

## Respect the Customer's Data

Customers will ask what leaves their instrument, and they are right to. A few principles avoid trouble:

* **Separate telemetry from scientific data.** Do not send measurement results, sample information or images unless the customer explicitly chooses to.
* **Minimize personal data.** Usernames and operator IDs are personal data under the GDPR. Leave them out of uploaded telemetry or pseudonymize them.
* **Be transparent.** Document exactly what is collected, show it in the software, and make uploading something the customer can switch off.
* **Secure the channel.** Encrypt data in transit and authenticate devices, so telemetry cannot become an entry point into the customer's network.

## Using Telemetry to Iterate

The value of telemetry comes from closing the loop between field data and the next design revision:

* **Prioritize fixes.** Count events across units to see which failure modes actually happen, instead of fixing the ones that seem most interesting.
* **Find environmental causes.** Correlating faults with internal temperatures or supply voltages often reveals that a "random" failure only happens on hot afternoons or with a particular mains supply.
* **Plan maintenance.** Source hours, filter clogging trends and pump behaviour make it possible to schedule service before a failure, which customers value and which supports service contracts (see [recurring revenue for scientific instruments]({filename}/recurring-revenue-hardware.md)).
* **Guide the UX.** Usage data shows which features are used and where operators get stuck, which feeds directly into [interface design]({filename}/ux-for-scientists.md).
* **Build reliability evidence.** Accumulated operating hours and failure records are the basis for credible reliability figures when you sell to industrial customers.

## Instruments at Big Science Facilities

Instruments at synchrotrons, accelerators or underground labs are the extreme case. Picture a lead beamline scientist emailing at midnight: the signal dropped to zero during run 42 and the stage controller threw an error. The operator has closed the GUI, the hall is locked under radiation interlocks for the next two days, and without telemetry the only option is to fly an engineer out to troubleshoot blind. A few additions make the flight recorder work in that environment:

* **Expect air-gapped networks.** Facility control networks are heavily firewalled or isolated to protect accelerator infrastructure. Cloud upload is usually impossible; local storage and exportable bundles are the default route.
* **Publish health on the facility's control system.** Through the hardware abstraction layer, expose key health values (an optics temperature, a supply current, the current fault code) as read-only EPICS process variables or TANGO attributes, so beamline operators see instrument health on their existing alarm screens.
* **Sign and scope the support bundle.** Make the exported bundle tamper-evident (signed), and include the pre-fault buffer, the software configuration hash and calibration files, but none of the user's physics data.
* **Log interlocks and state changes with precise timestamps.** In a facility, "what happened first" is often the whole diagnosis.

Over time, the same data gives you operating hours, mean time between failures and drift records from demanding environments: evidence that matters when the instrument later goes to industrial customers. The [Big Science prototyping guide]({filename}/best-practices-custom-instrument-prototyping-big-science.md) covers the rest of the facility engineering.

## Start Small, Start Early

Telemetry is far easier to design in than to add later. For a first field unit, a modest set is enough: a few key temperatures and voltages, every error and restart, operating hours and the software version, written locally and exportable as a bundle. Expand it as you learn what you need.

Explore how our [Science Breadboard & modular engineering platform]({filename}/pages/platform.md) supports scientific instrument development.

## Related Reading

* [Custom Instrument Prototyping for Big Science: Best Practices]({filename}/best-practices-custom-instrument-prototyping-big-science.md)
* [Why We Built a Hardware Abstraction Layer for Niche Instruments]({filename}/hardware-abstraction-layer.md)
* [Designing UX for Scientists: Moving Beyond Cluttered LabVIEW Interfaces]({filename}/ux-for-scientists.md)
* [Beyond the Box: Creating Recurring Revenue Streams for Scientific Instruments]({filename}/recurring-revenue-hardware.md)
