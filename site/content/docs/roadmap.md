+++
title = "Roadmap"
description = "Now, next, later: make the seams real, prove them in journeys, then against the outside world."
weight = 30
[extra]
group = "Direction"
data = "calendar"
+++

Each member keeps its own roadmap. This page covers only what no single repository
can do alone: making the members behave as one stack, proving the seams between
platforms end to end, and proving them against implementations the stack has never met.

## Where we start

Eleven platforms and the crates in the [catalogue](@/docs/catalogue.md) exist and are
tested, and the stack covers an unusual share of a European utility's protocol and process surface.
Three things are missing:

1. **Coherence.** Members are versioned and tested on their own, and several depend on
   older versions of each other (see the [version matrix](@/docs/matrix.md)).
2. **Proof.** Most testing is against the stack's own implementations. Tests against
   independent implementations and real counterparties are the exception.
3. **Production.** No utility runs the stack in production yet.

## Now: one stack, not many repositories

- **The map.** The manifest, the version matrix with its quality scorecard, and this
  site are live.
- **The contracts.** The role contracts are data in the umbrella's `contracts/`
  catalogue, each with a probe ([Conventions](@/docs/conventions.md)). The platforms
  are moving onto them: the flexibility market between fms and flexpool already
  settles to the same digest on both sides, and konto issues bills that anyone can
  recompute.
- **Zero drift.** Every intra-stack dependency on the current minor version, checked on
  every run of the matrix.
- **Bronze for every member.** `forbid(unsafe_code)`, `cargo deny`, a declared MSRV,
  a changelog, a security contact, no drift and an honest status page
  ([Principles](@/docs/principles.md)).
- **A first release** for esales, the last platform without one.

## Next: journeys

A journey is a runnable end-to-end estate in the umbrella repository, green in CI: a
`compose` file plus a short list of steps and clocks. One at a time, smallest version
first. Beside them, the platforms' events land in a governed Iceberg lakehouse, with a
contract per table and a receipt for every erasure.

| Journey | Path |
|---|---|
| 24-hour supplier switch, through to settlement | esales → mako |
| Heat that informs: a wM-Bus reading to a heat bill the customer can recompute | mbus-kit → meterstore → mako → konto |
| A clearing case between supplier and grid operator | mako ↔ mako |
| Prosumer home: PV, battery, heat pump and wallbox, from offer to the first correct bill | esales → fieldlink → imsys → ems → emob → mako → konto |
| Grid-aware flexibility: a DSO limit reaches the device and the charging depot | fms → imsys → ems, emob → flexpool |
| Local flexibility market on one machine: request, pooled offers, order, delivery against a named baseline, settlement, the household's credit | fms ↔ flexpool → ems, emob → konto |
| Multi-utility move: power, gas, fibre and charging on one bill | esales → mako, telco, emob → fieldlink → konto |
| Charge to cash: Plug & Charge to a sealed posting | emob → konto |
| Energy sharing (§ 42c) with a published allocation key | esales → mako → meterstore → konto |
| The car as the home battery | iso15118 → emob → ems → imsys → mako → konto |

## Then: proof against the outside world

Free test suites that need no hardware (the Matter test harness) and open peers, run
in compose beside the journeys: EVerest's charger simulator and CitrineOS against the
charging platform, openLEADR's VTN and VEN against `openadr` both ways, Shapeshifter's
UFTP library, a second independent AS4 counterparty, Hubject QA and a live OCPI peer.
Differential corpora against EVerest, Josev, exificient, S.A.F.E., Gurux, libIEC61850,
lib60870, openLEADR, Shapeshifter, the S2 reference schemas and PowSyBl for CGMES.
Power Grid Model and OpenSTEF serve as reference oracles, never as dependencies. A § 14a field trial with a grid operator, in shadow mode.
Each new EDIFACT format release imported, validated and shipped within four weeks.

## Later

- A Stadtwerk runs one journey in shadow mode on its own data.
- A reproducible performance baseline at one million market locations and measuring
  points.
- One-command estates: compose and Helm profiles, one identity, one observability stack.
- A migration toolkit from incumbent systems, with shadow-run reconciliation.
- flexpool in one real market path; water and heat in metering and billing; the new
  grid-charge model (AgNes) once it is final.
- Austria, the Netherlands and Switzerland; the protocol layer is EU-wide already.
- A neutral home for the protocol layer, only if co-maintainers appear.

## The regulatory calendar behind the trains
