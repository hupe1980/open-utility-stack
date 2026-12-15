+++
title = "Where Open Utility Stack fits"
description = "How Open Utility Stack runs beside a utility's existing systems, which integration point to adopt first, and which open-source projects it tests and works with."
weight = 31
updated = 2026-12-15
[extra]
group = "Direction"
short = "Where it fits"
+++

Open Utility Stack runs beside a utility's core systems rather than replacing them: each
platform takes over one integration point, and single crates work without any platform.

## Where to start

Three integration points make a good first step:

1. **Market communication in front of the back office.** Validation, the AS4 gateway and
   the deadline engine, kept current with each April and October format release.
2. **§ 14a end to end.** A legal duty for grid operators, with an open chain from the
   feeder to the heat pump and evidence at every step.
3. **Charging for a Stadtwerk.** A charging back office with Eichrecht and AFIR built in.

Without a platform, a device maker can embed `eebus`, a billing team can use `edifact`
or `metering`.

## Which open-source projects does it work with?

| Project | What it does | Relationship |
|---|---|---|
| **Power Grid Model, pandapower** | Load flow | `gridflow` reads their input files and is tested against them; `pipegrid` reads pandapipes networks. |
| **PowSyBl** | Grid analysis | `cim-kit` output is checked against it. |
| **EVerest, Josev, exificient** | Charger firmware, ISO 15118 stacks, EXI codec | `iso15118` tests against them, including EVerest's station with Plug & Charge. |
| **OpenEMS and other HEMS** | Home energy management | `emstest` (from ems) tests any HEMS with § 14a limits over EEBUS and SunSpec devices over Modbus. |
| **BO4E** | Open business objects for the German energy market | `rubo4e` is generated from the upstream JSON Schemas. |
| **libIEC61850, lib60870, Gurux DLMS, OpenLEADR, chip-tool, rs-matter** | Protocol libraries and tools | Reference peers for differential and interoperability tests. |
