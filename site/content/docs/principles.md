+++
title = "Principles & quality bar"
description = "The six engineering principles every Open Utility Stack member follows, and the Bronze, Silver and Gold tiers that show how far each member is proven."
weight = 24
updated = 2026-12-12
[extra]
group = "The stack"
data = "quality"
short = "Principles & quality"
+++

Every member of the stack follows six engineering principles. Three quality tiers,
Bronze, Silver and Gold, say how far a member is proven; the table at the end of this
page shows where each member stands.

## Engineering principles

### Exact by construction
Energy and money are never floating-point values. Quantities are exact decimals or
integers in the smallest unit; arithmetic that could overflow is checked. Calendar
types know that a German day can have 23, 24 or 25 hours and that the gas day starts at
06:00. Members that handle money or energy have a CI gate that fails if a float type
appears.

### Sans-I/O cores
A protocol is a state machine, not a socket. Cores consume bytes and events and
produce bytes and events, which makes them portable (microcontroller, server, browser),
deterministic, and easy to test exhaustively.

### Regulation, cited
A rule that comes from a regulation names its source: the Festlegung, the clause, the
AHB table, the PDF page. Citations are checked against the source documents where
licences allow. This lets a reviewer, an auditor or a regulator check the code against
the law.

### Proof over claims
Every member says plainly what is proven and what is not. Proof means conformance
suites, interoperability statements (PICS), differential tests against independent
implementations (EVerest, Josev, exificient, OpenSSL, Gurux, chip-tool, rs-matter …),
fuzzing and mutation testing, and live peers. "Pre-1.0" and "not tested against a
peer" stay on the page until an artefact removes them.

### Evidence trails
Operations leave evidence that a third party can check: signed meter values, signed
event journals with external witnesses, a ledger built on an RFC 6962 Merkle log, and a
decision record for every control action.

### People decide
Assistants run on a governed runtime with policies, durable journals and replay. They
prepare, check and propose; a person with the right role decides. An assistant acts
alone only up to the level an operation declares, and takes a business step only inside
an envelope a person approved ([Conventions](@/docs/conventions.md), AUT-1 to AUT-6).
Every calculation of record is recomputed before it takes effect.

## Quality tiers: Bronze, Silver, Gold

Each criterion can be checked from a member's repository. `just check` scores Bronze for
every member; the table at the end of this page shows the result.

| Tier | Meaning | Criteria |
|---|---|---|
| **Bronze** | Safe to depend on | `forbid(unsafe_code)`, or a few scoped `unsafe` blocks, each with its reason · `cargo deny` green · MSRV declared · MIT OR Apache-2.0 · CHANGELOG with semver · threat model and security contact · no intra-stack drift · docs with honest status |
| **Silver** | Proven by more than itself | Fuzzing of every untrusted decoder · exact arithmetic gate · conformance suite or PICS · differential tests against an independent implementation · SBOM (CycloneDX ≥ 1.6 or SPDX ≥ 3.0.1, as BSI TR-03183-2 asks) and provenance on every release · clause citations for regulatory rules |
| **Gold** | Proven in the world | Interop report signed by a counterparty · published mutation score · production use by another organisation · 1.0 with a stability policy · two or more maintainers |

## Repository layout

Every member repository has the same layout, so moving between them is easy. The rules
between platforms are on [Conventions](@/docs/conventions.md).

| Path | Holds |
|---|---|
| `README.md` | What it is, how to try it, status |
| `site/` | Zola documentation at `hupe1980.github.io/<repo>` |
| `CHANGELOG.md`, `THREAT_MODEL.md`, `SECURITY.md` | Releases, threats, reporting |
| `justfile`, `xtask/` | Every routine task as one command |
| `fuzz/`, `conformance/`, `benches/` | Proof |
