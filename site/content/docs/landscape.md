+++
title = "Market landscape"
description = "Three ways a utility gets its software, where the stack fits beside the system it runs, and the open-source projects it works with."
weight = 31
[extra]
group = "Direction"
short = "Market landscape"
+++

## Three ways to get utility software

| | Migrate | Rent | Verify |
|---|---|---|---|
| **Model** | One incumbent suite for the whole company | A closed cloud platform, licensed per customer | Open components, adopted one seam at a time |
| **Strength** | Completeness, ecosystem of partners | Speed, customer experience, product iteration | Openness, verifiability, no lock-in, regulatory depth cited to source |
| **Cost of change** | A multi-year migration | A big-bang move into someone else's platform | One seam at a time, next to what you run |
| **Who controls the roadmap** | The vendor | The vendor | You, the community, and the regulator's calendar |

The stack does not ask a utility to replace its core on day one. It offers seams that
remain useful whichever core the utility picks:

1. **Market communication sidecar.** Validation, AS4 gateway and deadline engine in front
   of an existing back office. There is a new reason to adopt it with every format
   release.
2. **§14a end to end.** A legal obligation for grid operators, with an open chain
   from feeder to heat pump.
3. **Stadtwerk e-mobility.** A charging back office with Eichrecht and AFIR included, no
   per-connector licence.

## Open-source neighbours

The open projects the stack works with or tests against:

| Project | What it does | Relationship |
|---|---|---|
| **LF Energy** (≈ 40 projects): PowSyBl, Power Grid Model, OpenSTEF, SEAPATH, CoMPAS and others | Grid analysis, load flow, forecasting, substation virtualisation | **Complement.** Power Grid Model and pandapower are reference load-flow engines for the grid crates. |
| **EVerest** | Charger firmware (ISO 15118, OCPP station side) | **Complement.** `iso15118` tests against it; emob is the backend it talks to. |
| **CitrineOS, SteVe** | Open-source CSMS | **Overlap** with emob's CSMS; a test counterpart. |
| **OpenEMS** | Open-source energy management (Java) | **Overlap** with ems; a device end for § 14a tests over EEBUS. |
| **BO4E ecosystem** | Open business objects for the German energy market | **Complement.** `rubo4e` implements the same schemas in Rust. |
| **libIEC61850, lib60870, Gurux DLMS, open62541, OpenLEADR, Josev, exificient** | Protocol libraries in C, Java and Python | **Reference peers** for differential testing. |
