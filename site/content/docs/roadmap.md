+++
title = "Roadmap"
description = "Four horizons: cohere, prove, produce, ecosystem — with release trains on the BDEW calendar."
weight = 30
[extra]
group = "Direction"
+++

Each member keeps its own roadmap. This page covers only what no single repository
can do alone: making the members behave as one stack, proving the seams between
platforms, reaching production with utilities, and building an ecosystem.

<figure class="diagram">
<pre>
            2026-12      2027-04      2027-10      2028-04      2028-10      2029 →
   H0 Cohere   ██████████▌
   H1 Prove                ████████████████████████▌
   H2 Produce                           ███████████████████████████████████▌
   H3 Ecosystem                                     ░░░░░░░░░░░░░░░░░░░░░░███████
   BDEW FV   FV2026-10   FV2027-04    FV2027-10    FV2028-04    FV2028-10
   OUS train              OUS 27.04    OUS 27.10    OUS 28.04    OUS 28.10
</pre>
<figcaption>Horizons overlap on purpose: proof work starts before coherence is complete, and production starts with the first design partner.</figcaption>
</figure>

## Where we start

All nine platforms and 37 crates exist and are tested, and the stack covers an
unusual share of a European utility's protocol and process surface. Three things are
missing:

1. **Coherence.** Members are versioned and tested on their own. Several depend on
   older versions of each other (see the [version matrix](@/docs/matrix.md)).
2. **Proof.** Most testing is against the stack's own implementations. External
   certification and counterparty interoperability are the exception.
3. **Production.** No utility runs the stack in production yet.

The horizons address these three in order.

## H0 · Cohere (Dec 2026 – Mar 2027)

*Make 40 repositories behave like one product.*

- **One map.** The manifest, version matrix and this site. *(done)*
- **Zero drift.** Every intra-stack dependency on the current minor version, checked nightly.
- **One name per member.** Repository name = crate name = docs path.
- **One quality bar.** Bronze, Silver and Gold tiers, scored automatically for every member.
- **One event contract.** A CloudEvents envelope with published JSON Schemas for
  meter readings, flexibility limits, closed sessions, issued invoices and sealed postings.
- **Release trains.** `OUS YY.MM` is a tested set of member versions, cut four weeks after
  each BDEW format release in April and October.
- **SBOMs and provenance** on every member release.

## H1 · Prove (Apr 2027 – Mar 2028)

*Show that the seams work, then let others confirm it.*

**Journeys.** Runnable end-to-end estates in the umbrella repository, green in CI:

| Journey | Path |
|---|---|
| §14a end to end | fms → imsys → cls-eedi → eebus → ems → metering evidence |
| Charge to cash | iso15118 → ocpp-kit → ocmf → emob → ocpi-kit → billing → en16931 → sepa → doubleentry |
| Switch to settlement | asx → edifact → mako (GPKE, LFW24, MaBiS) → meterstore → billing → doubleentry |
| Grid limit to charging site | fms → openadr → emob → ocpp-kit 2.1 limits on each station → ocmf evidence |
| Flex to market *(stretch)* | ems sites via S2 → flexpool → market replay → mako MaBiS |
| One customer, one ledger *(stretch)* | energy, charging and fibre invoices for one customer in one ledger |

**External proof.** OCPP test tool runs, an EEBUS test lab, OpenADR 3.1 certification,
the Matter test harness, a second independent AS4 counterparty, Hubject QA and a live
OCPI peer. Published differential corpora against EVerest, Josev, exificient,
S.A.F.E., Gurux, libIEC61850 and lib60870. A §14a field trial with a grid operator, in
shadow mode.

**New protocols, in this order.**

1. **SML** for German electricity meters at the gateway and behind optical readers:
   started as `sml-kit`.
2. **Wired and wireless M-Bus with OMS** for gas, water and heat meters: started as
   `mbus-kit`; OMS decryption next.
3. **A shared TLS profile crate** for the grid protocols and the gateway: started as
   `utility-pki`; verifying each profile against its standard next.
4. **The DIN 70121 message set** in `iso15118`, for the installed base of DC chargers.

**Gaps the platforms already feel.** A common flexibility model (limit, schedule,
envelope) across EEBUS, S2, OpenADR, CLS.EEDI and IEC 104; a shared conformance
harness; dunning and collections in the money layer.

**Format releases in four weeks.** FV2027-04 and FV2027-10 imported, validated and shipped
on the train within 28 days.

## H2 · Produce (Oct 2027 – 2028)

*Real utilities, real traffic.*

- **Design partners:** two or three Stadtwerke, each starting on one seam: the market
  communication sidecar, §14a, or e-mobility.
- **Scale baseline:** published, reproducible benchmarks at one million market locations
  and measuring points; high availability.
- **Distribution:** Helm charts and compose profiles, one identity (OIDC), one
  observability stack (OpenTelemetry).
- **Migration toolkit:** master data, open items and meter history from incumbent systems,
  with shadow-run reconciliation.
- **LTS train** with security advisories and Cyber Resilience Act documentation, ready
  by December 2027.
- **Markets:** flexpool's first real bid; water and heat in the metering and billing
  layers; the new grid-charge model (AgNes) as soon as it is final.

## H3 · Ecosystem (2029 →)

*A stack that does not depend on one maintainer.*

- A neutral home for governance (for example LF Energy for the protocol layer).
- Certified partners who operate and integrate the stack.
- Further European markets: Austria, the Netherlands and Switzerland. The e-mobility
  and protocol layers already work across the EU.
- Energy data space connectors and hardware reference designs with OEMs.

## The regulatory calendar behind the trains

<ul class="timeline">
<li><b>since 2024-01</b>§14a EnWG controllable consumers (BK6-22-300)</li>
<li><b>since 2024-04</b>AS4 mandatory for electricity market communication</li>
<li><b>since 2025-01</b>B2B e-invoice reception obligation; dynamic tariffs offered by all suppliers</li>
<li><b>since 2025-06</b>24-hour supplier switch (LFW24)</li>
<li><b>since 2026-06</b>Energy sharing under §42c EnWG within a grid area</li>
<li><b>since 2026-09</b>Cyber Resilience Act reporting obligations</li>
<li><b>2026-10-01</b>BDEW AS4-Profil 1.2 binding; format version FV2026-10</li>
<li><b>2027-01</b>E-invoice issuing obligation for larger companies</li>
<li><b>2027-04</b>FV2027-04</li>
<li><b>2027-12</b>Cyber Resilience Act fully applicable; SAP ECC mainstream maintenance ends</li>
<li><b>2028-01</b>E-invoice issuing obligation for all B2B</li>
<li><b>2029</b>New grid-charge system (AgNes) expected</li>
</ul>

<p class="note">Dates are orientation only. Check them against the BNetzA, BDEW and EU originals before relying on them.</p>
