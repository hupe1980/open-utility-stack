+++
title = "Engineering principles and quality tiers"
description = "The six engineering principles of Open Utility Stack, and the Bronze, Silver and Gold tiers that show how far each member is proven."
weight = 24
updated = 2026-12-15
[extra]
group = "The stack"
data = "quality"
short = "Principles & quality"
+++

Every member of Open Utility Stack follows six engineering principles, and three quality
tiers, Bronze, Silver and Gold, say how far a member is proven. The table at the end
shows where each member stands.

## Which engineering principles apply? {#engineering-principles}

### Exact by construction
Energy and money are never floating-point values. Quantities are exact decimals or
integers in the smallest unit; arithmetic that could overflow is checked. Calendar types
know that a German day has 23, 24 or 25 hours and that the gas day starts at 06:00. The
Silver tier asks for a CI gate that fails if a float type appears.

### Sans-I/O cores
A protocol is a state machine, not a socket. Cores consume and produce bytes and events,
which makes them portable (microcontroller, server, browser), deterministic and
testable exhaustively.

### Regulation, cited
A rule from a regulation names its source: the Festlegung, the clause, the AHB table,
the PDF page. Citations are checked against the source documents where licences allow,
so a reviewer, auditor or regulator can check the code against the law.

### Proof over claims
Every member states what is proven and what is not. Proof means conformance suites,
interoperability statements (PICS), differential tests against independent
implementations (for example EVerest, Josev, exificient, Gurux, chip-tool, rs-matter,
libIEC61850, lib60870, pandapower), fuzzing, mutation testing and live peers. "Pre-1.0"
and "not tested against a peer" stay on the page until an artefact removes them.

### Evidence trails
Operations leave evidence a third party can check: signed meter values, signed event
journals with external witnesses, a ledger on an RFC 6962 Merkle log, a decision record
per control action.

### People decide
Assistants run on a governed runtime with policies, durable journals and replay. They
prepare, check and propose; a person with the right role decides. An assistant acts
alone only up to the level an operation declares, and takes a business step only inside
an envelope a person approved ([Conventions](@/docs/conventions.md#autonomy-levels),
AUT-1 to AUT-6). Every calculation of record is recomputed before it takes effect.

## What do Bronze, Silver and Gold mean? {#quality-tiers-bronze-silver-gold}

Each criterion can be checked from a member's repository. `just matrix` scores Bronze
for every member; the table below shows the result.

| Tier | Meaning | Criteria |
|---|---|---|
| **Bronze** | Safe to depend on | `forbid(unsafe_code)` in library crates, or scoped `unsafe` with each block documented · `cargo deny` configured · MSRV declared · MIT OR Apache-2.0 · CHANGELOG · security contact or threat model · no intra-stack version drift · a docs site with a status section |
| **Silver** | Proven by more than itself | Fuzzing of every untrusted decoder · exact-arithmetic gate · conformance suite or PICS · differential tests against an independent implementation · SBOM (CycloneDX ≥ 1.6 or SPDX ≥ 3.0.1, as BSI TR-03183-2 asks) and provenance on every release · clause citations for regulatory rules |
| **Gold** | Proven in the world | Interop report signed by a counterparty · published mutation score · production use by another organisation · 1.0 with a stability policy · two or more maintainers |

## How is a member repository laid out? {#repository-layout}

Member repositories share a layout. The rules between platforms are on
[Conventions](@/docs/conventions.md).

| Path | Holds |
|---|---|
| `README.md` | What it is, how to try it, status |
| `site/` | Zola documentation at `hupe1980.github.io/<repo>` |
| `CHANGELOG.md`, `SECURITY.md`, `THREAT_MODEL.md` | Releases, reporting, threats |
| `justfile` | Every routine task as one command |
| `fuzz/`, `conformance/`, `benches/` | Proof, where the member has it |
