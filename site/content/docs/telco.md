+++
title = "Telco and fibre"
description = "How German fibre operators work: NetCo and ServiceCo, S/PRI ordering, WBCI provider switch under §59 TKG, mediation, TM Forum APIs and transparent bills."
weight = 14
updated = 2026-12-12
[extra]
group = "Background"
short = "Telco & fibre"
+++

Many Stadtwerke build and run **fibre-to-the-home** (FTTH) networks, which makes them telecom
operators under the Telecommunications Act (TKG), with their own carrier interfaces and
billing. The customer, contract account, SEPA mandate and ledger are often the same as for
energy, so `telco` shares the stack's money layer (`billing`, `en16931`, `sepa`,
`doubleentry`) with `mako` and `emob`: one customer, one ledger, three domains.

## NetCo, ServiceCo and open access

Fibre networks are often split into roles:

- **NetCo**: owns and runs the passive and active network.
- **ServiceCo**: sells internet, phone and TV to end customers.
- **Open access**: other providers rent access to the NetCo's lines and serve their own
  customers.

The German industry interfaces for ordering and provisioning such access are **S/PRI**
(supplier/partner interfaces), specified by the industry working group AK S&P.
`telco-interop` implements them.

## Provider switching under §59 TKG (WBCI)

Customers in Germany may switch telecom provider without losing service for more than one
working day and keep their number (§59 TKG). Carriers coordinate the switch through **WBCI**
(Wechselprozess bei Carrier-Interconnection), a standardised message exchange between the old
and the new provider with deadlines, much like the supplier switch in energy.
`telco-interop` implements WBCI as sans-I/O crates.

## Mediation: from usage records to billable data

Networks produce raw usage records: call detail records (CDRs), data sessions and roaming
records (GSMA TAP). Before billing they must be deduplicated, correlated, validated and
reconciled so that the totals balance. That is **mediation**, implemented by the zero-I/O
`mediation` crate (3GPP TS 32.298, GSMA TAP).

## TM Forum Open APIs

The TM Forum standardises the industry's business APIs: product catalogue, product ordering,
customer bill, usage and many more. `rutmf` provides Rust types and clients, v5 first, so
`telco` can integrate with OSS/BSS systems that speak them.

## Transparent telecom bills

The TKG sets what a bill must contain (§62 TKG) and gives customers the right to an itemised bill
(*Einzelverbindungsnachweis*, §65 TKG). `telco` turns contract, tariff and usage into a sealed
invoice with a plain-German explanation per charge, issues it as an EN 16931 e-invoice where
required, collects via SEPA and books it into a tamper-evident ledger.
