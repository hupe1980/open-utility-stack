+++
title = "Telco and fibre"
description = "How German fibre operators work: NetCo and ServiceCo, S/PRI ordering, WBCI provider switch under §59 TKG, mediation, TM Forum APIs and transparent bills."
weight = 14
updated = 2026-12-15
[extra]
group = "Background"
short = "Telco & fibre"
+++

A Stadtwerk that builds **fibre-to-the-home** (FTTH) networks becomes a telecom operator under
the Telecommunications Act (TKG), with its own carrier interfaces and billing. The `telco`
platform bills it with the stack's money crates (`billing`, `en16931`, `sepa`, `doubleentry`), as
`mako` does; `konto` can put the rated charges of all three on one bill per customer.

## What are NetCo, ServiceCo and open access?

Fibre networks are often split into roles:

- **NetCo**: owns and runs the passive and active network.
- **ServiceCo**: sells internet, phone and TV to end customers.
- **Open access**: other providers rent access to the NetCo's lines and serve their own
  customers.

The German industry interfaces for ordering and provisioning such access are **S/PRI**
(supplier/partner interfaces), specified by the industry working group AK S&P.
`telco-interop` implements them.

## How does a provider switch work under §59 TKG (WBCI)?

Customers in Germany may switch telecom provider without losing service for more than one
working day and keep their number (§59 TKG). Carriers coordinate the switch through **WBCI**
(Wechselprozess bei Carrier-Interconnection), a standardised message exchange between the old
and the new provider with deadlines, much like the supplier switch in energy.
`telco-interop` implements WBCI as sans-I/O crates.

## What does mediation do with usage records?

Networks produce raw usage records: call detail records (CDRs), data sessions and roaming
records (GSMA TAP). Before billing they must be deduplicated, correlated, validated and
reconciled so that the totals balance. That is **mediation**, implemented by the zero-I/O
`mediation` crate (3GPP TS 32.298, GSMA TAP).

## What are the TM Forum Open APIs?

The TM Forum standardises the industry's business APIs: product catalogue, product ordering,
customer bill, usage and many more. `rutmf` provides Rust types and clients, v5 first, so
`telco` can integrate with OSS/BSS systems that speak them.

## What must a telecom bill show?

The TKG sets what a bill must contain (§62 TKG) and gives customers the right to an itemised bill
(*Einzelverbindungsnachweis*, §65 TKG). `telco` turns contract, tariff and usage into a sealed
invoice with a plain-German explanation per charge, issues it as an EN 16931 e-invoice where
required, collects via SEPA and books it into a tamper-evident ledger.
