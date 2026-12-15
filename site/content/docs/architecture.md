+++
title = "Architecture of Open Utility Stack"
description = "How Open Utility Stack is built: platforms on protocol and library crates, sans-I/O cores, coupling through published versions and CloudEvents."
weight = 20
updated = 2026-12-15
[extra]
group = "The stack"
short = "Architecture"
+++

Open Utility Stack is layered: platforms on top, protocol crates grouped by domain below
them, and shared layers for quantities, money and security underneath. Members depend
on each other only through published versions and documented events.

## How is the stack structured?

<figure class="diagram">
<pre>
 ┌──────────────────────────────────── PLATFORMS ──────────────────────────────────────┐
 │ mako  imsys  ems  fms           │              │             │ esales     fieldlink │
 │ flexpool  quartier  gridplan    │     emob     │    telco    │ konto      nameplate │
 │                                 │              │             │ trasse               │
 │ ──────── energy ────────        │  e-mobility  │    telco    │ ── cross-domain ──   │
 └───────┬────────────────┬────────┴───────┬──────┴─────────┬───┴────────────┬─────────┘
         │                │                │                │                │
 ┌───────▼──────┐ ┌───────▼──────┐ ┌───────▼──────┐ ┌───────▼──────┐ ┌───────▼──────┐
 │ Market comm. │ │ Device &     │ │ Grid & field │ │ Charging &   │ │ Telecom      │
 │ edifact asx  │ │ building     │ │ iec61850     │ │ roaming      │ │ telco-interop│
 │ rubo4e …     │ │ eebus s2 …   │ │ gridflow …   │ │ iso15118 …   │ │ rutmf …      │
 └───────┬──────┘ └───────┬──────┘ └───────┬──────┘ └───────┬──────┘ └───────┬──────┘
         └────────────────┴────────────────┼────────────────┴────────────────┘
                    ┌──────────────────────▼──────────────────────┐
                    │ Quantities: metering · meterstore           │
                    │ Money & ledger: billing · en16931 · sepa    │
                    │                 · doubleentry · datev       │
                    │ Security: utility-pki                       │
                    └─────────────────────────────────────────────┘
</pre>
<figcaption>Platforms compose protocol crates. Quantities, money and security are shared by every domain. esales, fieldlink, konto, nameplate and trasse serve all three domains.</figcaption>
</figure>

## What are the building blocks? {#building-blocks-protocol-crates-domain-libraries-platforms}

| Block | What it is |
|---|---|
| **Protocol crate** | One standard: one wire format, one state machine, one conformance suite |
| **Domain library** | Rules that are not a wire format, as pure functions over exact types: quantities (`metering`), invoice arithmetic (`billing`), the e-invoice (`en16931`), payment files (`sepa`), the ledger (`doubleentry`) |
| **Platform** | Deployable services (daemons) for a market role, with a database, an operator desk, a customer portal, an evidence trail and, in most cases, an MCP surface for governed assistants |

Protocol crates have **sans-I/O cores**: logic consumes bytes and events and produces
bytes and events, with no sockets, threads or clocks inside. The same core runs:

- on a microcontroller (`no_std`, often without an allocator: `matter-kit`,
  `dlms-cosem-kit`, `sml-kit`);
- in a Tokio service with rustls (`ocpp-kit`, `eebus`, `openadr`);
- in a browser via WebAssembly (`mako`'s validator, `ocmf` verification);
- under a fuzzer or in a differential test against another implementation.

## How do the parts depend on each other?

1. **Only through published versions.** Members depend on crates.io versions, never on
   git or path dependencies. One member can be upgraded without rebuilding the rest.
2. **At runtime, only through documented interfaces.** Platforms talk through documented
   APIs and events and never share a database.
3. **CloudEvents between platforms.** Events carry published JSON Schemas. The rules
   every seam follows (contract ownership, the CloudEvents profile, idempotency,
   autonomy levels) are on [Conventions](@/docs/conventions.md). Role contracts (orders,
   product lifecycle, rated charges, bills, appointments, erasure, the flexibility
   market) are data in the umbrella's contracts catalogue; see
   [Contracts](@/docs/contracts.md). Each platform builds its event envelopes in its own
   services.
4. **Drift is visible.** `just check` lists every member that depends on an older
   version of another member; see the [version matrix](@/docs/matrix.md).

## How does the architecture meet the requirements? {#how-the-architecture-meets-the-requirements}

| Requirement ([background](@/docs/background.md)) | Answer |
|---|---|
| Composable, not monolithic | Platforms and crates release independently; seams are protocols and events |
| Regulation as tested code | Rules live in domain libraries with clause citations; format profiles are imported data, not hand-written code |
| Exact by construction | Decimal and integer types for energy and money; Europe/Berlin calendar types; CI gates against floats |
| Edge to ledger | One stack from the device protocol to the double-entry posting, so evidence follows the value |
| Evidence everywhere | Signed journals, OCMF receipts, a Merkle-log ledger, a decision record per control action |
| Open and verifiable | MIT OR Apache-2.0, conformance suites in the open, unproven items labelled |

## How are AI assistants governed? {#how-ai-assistants-are-governed}

Several platforms expose their operations as **MCP tools** (Model Context Protocol).
Assistants call them on agentplane, a durable, replayable, policy-governed runtime whose
journal is the plan of record. Every operation declares its **autonomy level**, and the
runtime enforces it. Most tools read, check and *propose* (a reply to a rejected
message, a correction to a clearing case); a person with the right role *decides*. An
assistant acts alone only up to the declared level, and takes a business step only
inside an envelope a person approved ([Conventions](@/docs/conventions.md#autonomy-levels),
AUT-1 to AUT-6). Every step is replayable.

## What is the security model? {#security-model}

The security rules are part of the quality tiers on [Principles](@/docs/principles.md),
whose table shows each member's Bronze result.

- **Bronze:** no `unsafe` in library crates (`forbid(unsafe_code)`, or scoped and
  documented where needed); dependencies checked with `cargo deny`; a security contact
  or threat model.
- **Silver:** every decoder of untrusted input fuzzed; an SBOM per release in
  CycloneDX ≥ 1.6 or SPDX ≥ 3.0.1 (BSI TR-03183-2), with provenance.
- TLS via rustls in most members; sector PKI where required (BDEW AS4 certificates,
  BSI TR-03109 Brainpool, Plug & Charge).
