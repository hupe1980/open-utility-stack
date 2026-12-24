+++
title = "Telco and fibre"
description = "How German fibre operators work: NetCo and ServiceCo, S/PRI ordering, WBCI provider switch under §59 TKG, mediation, TM Forum APIs and transparent bills."
weight = 14
updated = 2026-12-24
[extra]
group = "Background"
short = "Telco & fibre"
+++

A Stadtwerk that builds **fibre-to-the-home** (FTTH) networks becomes a telecom operator under
the Telecommunications Act (TKG), with carrier interfaces such as S/PRI and WBCI and its own
billing. The `telco` platform rates fibre and telephony and explains every charge; `konto`
issues the invoice and puts the charges of `telco`, `mako` and `emob` on one bill per customer.

## What are NetCo, ServiceCo and open access?

Fibre networks are often split into roles:

- **NetCo**: owns and runs the passive and active network.
- **ServiceCo**: sells internet, phone and TV to end customers.
- **Open access**: other providers rent access to the NetCo's lines and serve their own
  customers.

Such access is ordered and provisioned over **S/PRI** (supplier/partner interfaces),
specified by the industry working group AK S&P and implemented by `telco-interop`.

## How does a provider switch work under §59 TKG (WBCI)?

Customers may switch telecom provider with at most one working day without service and keep
their number (§59 TKG). The old and new provider agree the switch over **WBCI**
(Wechselprozess bei Carrier-Interconnection), a standardised message exchange with deadlines.
`telco-interop` implements WBCI and S/PRI as sans-I/O crates.

## What does mediation do with usage records?

**Mediation** turns raw usage records (call detail records, data sessions, GSMA TAP roaming
records) into billable usage: deduplicated, correlated, validated and reconciled so that the
totals balance. The `mediation` crate implements it; `telco` uses it for fixed-line switch
records.

## What are the TM Forum Open APIs?

The TM Forum standardises the industry's business APIs, such as product catalogue, product
ordering, customer bill and usage. `rutmf` provides Rust types and clients, v5 first; `telco`
uses them for bills and usage.

## What must a telecom bill show?

The TKG sets what a bill must contain (§62 TKG) and gives customers the right to an itemised
bill (*Einzelverbindungsnachweis*, §65 TKG). `telco` turns contract, tariff and usage into rated
charges with a plain-German explanation each and hands every closed month to `konto`, which
issues the invoice (PDF, XRechnung, ZUGFeRD) and collects it. Prepaid credit stays in `telco`.
