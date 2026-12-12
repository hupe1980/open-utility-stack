+++
title = "Where it fits"
description = "How Open Utility Stack runs beside a utility's existing systems, which integration point to adopt first, and which open-source projects it works with."
weight = 31
updated = 2026-12-12
[extra]
group = "Direction"
short = "Where it fits"
+++

Open Utility Stack does not replace a utility's core systems. Each platform runs beside
the systems already in place and takes over one integration point, and single crates
can be used without running any platform.

## Where to start

Three integration points are a good first step:

1. **Market communication in front of the back office.** Validation, the AS4 gateway and
   the deadline engine, kept current with every April and October format release.
2. **§ 14a end to end.** A legal duty for grid operators, with an open chain from the
   feeder to the heat pump and evidence at every step.
3. **Charging for a Stadtwerk.** A charging back office with Eichrecht and AFIR built in.

Single crates help without a platform: a device maker can embed `eebus`, a billing team
can use `edifact` or `metering`.

## Which open-source projects does it work with?

| Project | What it does | Relationship |
|---|---|---|
| **LF Energy** projects such as PowSyBl, Power Grid Model, OpenSTEF, SEAPATH and CoMPAS | Grid analysis, load flow, forecasting, substation virtualisation | **Complement.** Power Grid Model and pandapower serve as reference load-flow engines for the grid crates. |
| **EVerest** | Charger firmware (ISO 15118, OCPP station side) | **Complement.** `iso15118` tests against it; emob is a backend it can talk to. |
| **CitrineOS, SteVe** | Open-source CSMS | **Same role** as the CSMS in emob. |
| **OpenEMS** | Open-source energy management (Java) | **Same role** as ems. The ems test harness can test it with § 14a limits over EEBUS. |
| **BO4E ecosystem** | Open business objects for the German energy market | **Complement.** `rubo4e` implements the same schemas in Rust. |
| **libIEC61850, lib60870, Gurux DLMS, open62541, OpenLEADR, Josev, exificient** | Protocol libraries in C, Java and Python | **Reference peers** for differential testing. |
