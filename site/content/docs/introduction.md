+++
title = "Introduction to Open Utility Stack"
description = "Open Utility Stack is open-source software for multi-utilities: platforms for energy, e-mobility and telco, built from standalone Rust crates."
weight = 1
updated = 2026-12-15
[extra]
group = "Start"
short = "Introduction"
+++

Open Utility Stack is open-source software for running a multi-utility: deployable
platforms for energy, e-mobility and telco, built from Rust protocol and library crates
that each work on their own.

## What is Open Utility Stack?

- **Multi-utility:** a company, typically a German *Stadtwerk*, that is at once
  electricity and gas supplier, distribution grid operator, metering point operator,
  charge point operator and often fibre provider.
- **Platform:** a deployable set of services for one market role or one cross-domain
  function.
- **Crate:** a Rust package published on crates.io. Protocol crates implement one
  standard each; library crates hold domain rules such as exact quantities or invoice
  arithmetic.

## Which platforms does the stack have? {#the-fourteen-platforms}

| Platform | Domain | What it runs |
|---|---|---|
| **mako** | Energy | Market communication and settlement for electricity and gas: EDIFACT over AS4, GPKE, WiM, GeLi Gas, MaBiS, Redispatch 2.0, grid, EEG and supplier billing, a ledger, a customer portal |
| **imsys** | Energy | Smart-meter gateway administration (GWA) under BSI TR-03109-1 |
| **ems** | Energy | Energy management for homes, buildings and industrial sites: §14a control, dynamic tariffs, PV, battery, heat pump, EV |
| **fms** | Energy | DSO flexibility management: low-voltage feeder load from the grid model, §14a limits, every decision recorded as evidence |
| **flexpool** | Energy | Virtual power plant: pools sites for day-ahead, intraday, balancing (aFRR/mFRR) and Redispatch |
| **quartier** | Energy | The rented building: the Betriebskostenabrechnung down to the receipt, a tenant portal, rooftop PV shared among tenants (§ 42b, Mieterstrom) |
| **gridplan** | Energy | Low-voltage grid planning: hundreds of possible futures per street, each an unbalanced power flow; the year a limit breaks and the cheapest fix that lasts |
| **emob** | E-mobility | CPO and eMSP back office: stations, driver cards, tariffs, Eichrecht-verified billing, roaming, AFIR |
| **telco** | Telco | Fibre and telco billing: contracts, tariffs, usage, sealed invoices, provider switching |
| **esales** | Cross-domain | Sales for every product line: signed recomputable offers, checkout, a seller's CRM, lawful calls, partner commission, SEPA payout |
| **fieldlink** | Cross-domain | Contracted field work: who may do the job, whether the visit is complete, what is owed, a signed Akte per job |
| **konto** | Cross-domain | One customer account for every sector: party, contract account, ledger, payments, dunning, a bill that proves itself |
| **nameplate** | Cross-domain | The installed base: which device is where, its Eichfrist, replacement rounds, rollout waves; meters first |
| **trasse** | Cross-domain | An open GIS for utility networks, electricity and fibre first; checks the network plan of a funded fibre build-out down to which home reaches the PoP |

Details and status per platform: [Platforms](@/docs/platforms.md).

## What do the crates cover? {#what-the-crates-cover}

| Layer | Covers |
|---|---|
| Device & building | EEBUS, S2, CLS, DLMS/COSEM, SML, M-Bus, Matter, KNX, BACnet, OPC UA, Modbus, SunSpec |
| Grid & field | IEC 61850, IEC 60870-5, OpenADR, CIM/CGMES, UFTP (experimental); power flow and state estimation, flow in heat and gas networks, one network model for every sector, the ALKIS land register, GeoPackage |
| Charging & roaming | ISO 15118, OCPP, OCPI, OICP, OCMF, DATEX II |
| Market communication | EDIFACT, AS2/AS4, BO4E, EDI@Energy, DVGW gas messages, Redispatch 2.0 XML, BDEW API web services, Marktstammdatenregister, ENTSO-E |
| Telecom interfaces | WBCI, S/PRI, TM Forum Open APIs, mediation, network plans of funded fibre projects |
| Quantities | Exact metering quantities, hot/cold meter storage, flexibility arithmetic, PV and wind yield, EEG payments, Redispatch lost energy, probabilistic forecasts |
| Money & ledger | Invoice arithmetic, energy taxes and levies, EN 16931, SEPA, EBICS, a double-entry ledger, DATEV |
| Security | Shared TLS and certificate profiles |
| Runtime | The agent runtime agentplane, a hash-chained fact journal, CloudEvents, Kafka, a schema registry client, time-series storage, raw Ethernet |
| Lakehouse & data sharing | Experimental Iceberg crates (a policy-enforcing catalog, table maintenance, change data capture, a read-only query lens, OpenLineage); the Dataspace Protocol |

Every crate is released on crates.io and useful without the rest: a device maker can
embed `eebus` in a heat pump without running `mako`. Full list: the
[catalogue](@/docs/catalogue.md).

## How is membership decided?

Membership is the hand-maintained list in the umbrella repository's `stack.toml`.

- A crate belongs because it serves the multi-utility, not because a platform depends
  on it.
- Every crate is a standalone product.
- Platforms are reference implementations. Run their services as they are, build your
  own on the same crates (platforms publish `-events` and `-service` crates for this),
  or replace a platform with any system that speaks the same
  [contracts](@/docs/contracts.md).

## What is it not? {#what-it-is-not}

- **Not a monorepo.** Each member has its own repository, releases and documentation.
  The umbrella holds the map, not the code.
- **Not finished.** Every member is pre-1.0. The [roadmap](@/docs/roadmap.md) and each
  member's status section say what is proven.
- **Not affiliated** with any standards body, regulator or vendor. Standards are
  implemented from their public or purchased specifications.

## Where to go next

- [Why utilities need a new stack](@/docs/background.md)
- [Platforms](@/docs/platforms.md) and the [catalogue](@/docs/catalogue.md)
- [Architecture](@/docs/architecture.md)
- [Getting started](@/docs/getting-started.md)
