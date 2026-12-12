+++
title = "Introduction"
description = "What Open Utility Stack is: open-source software for multi-utilities, made of fourteen platforms and standalone Rust crates, and how membership is decided."
weight = 1
updated = 2026-12-12
[extra]
group = "Start"
+++

## What is Open Utility Stack?

Open Utility Stack is open-source software for running a **multi-utility**. It consists
of **fourteen platforms** built from **open Rust protocol and library crates**, and each
crate is usable on its own.

- **Multi-utility:** a company, typically a German *Stadtwerk*, that is at once
  electricity and gas supplier, distribution grid operator, metering point operator,
  charge point operator and often fibre provider.
- **Platform:** a deployable set of services for one market role or one cross-domain
  function.
- **Crate:** a Rust package published on crates.io. Protocol crates implement one
  standard each; library crates hold domain rules such as exact quantities or invoice
  arithmetic.

## The fourteen platforms

| Platform | Domain | Runs | Takes the place of |
|---|---|---|---|
| **mako** | Energy | Market communication and settlement for electricity and gas: EDIFACT over AS4, GPKE, WiM, GeLi Gas, MaBiS, Redispatch 2.0, grid, EEG and supplier billing, a ledger and a customer portal | The market-communication modules of a back office, or the whole back office |
| **imsys** | Energy | Smart-meter gateway administration (GWA) under BSI TR-03109-1 | A licensed GWA system |
| **ems** | Energy | Energy management for homes (hemsd), buildings (bemsd) and industrial sites, with §14a control, dynamic tariffs, PV, battery, heat pump and EV | Closed HEMS boxes and building management silos |
| **fms** | Energy | DSO flexibility management: estimating low-voltage feeder load, computing §14a limits and recording every decision as evidence | Spreadsheets and vendor-specific control-box portals |
| **flexpool** | Energy | Virtual power plant: pooling sites for day-ahead, intraday, balancing (aFRR/mFRR) and Redispatch | Closed aggregator platforms |
| **quartier** | Energy | The rented building: the Betriebskostenabrechnung derived down to the receipt, a tenant portal, rooftop PV shared among tenants (§ 42b, Mieterstrom) | Spreadsheets, statement modules of property-management software, separate tenant apps |
| **gridplan** | Energy | Low-voltage grid planning: until which year a street's grid holds as heat pumps, cars and solar arrive, what breaks first, and the cheapest fix that lasts; hundreds of possible futures, each an unbalanced power flow | Planning studies in spreadsheets and one-off load assumptions |
| **emob** | E-mobility | CPO and eMSP back office: stations, driver cards, tariffs, Eichrecht-verified billing, roaming, AFIR compliance | A CSMS licensed per connector |
| **telco** | Telco | Fibre and telco billing: contracts, tariffs, usage, sealed invoices, provider switching | Telco-only billing systems |
| **esales** | Cross-domain | Sales for every product line: tariff comparison against the Grundversorgung, signed recomputable offers, checkout, a seller's CRM, lawful calls, partner commission and SEPA payout | Sales and partner-commission tools bolted onto the billing system |
| **fieldlink** | Cross-domain | Contracted field work (meter exchange, fibre repair, commissioning, inspection): who may do the job, whether the visit is complete, what is owed, and a signed Akte per job | E-mail, spreadsheets and the contractor's own portal |
| **konto** | Cross-domain | One customer account for every sector: party, contract account, ledger, payments, dunning and one bill that proves itself; it bills the engines' rated charges and proposes, never decides, a suspension | A separate billing and dunning system per sector |
| **nameplate** | Cross-domain | The installed base: which device is installed where, its Eichfrist and due dates, replacement rounds and rollout waves, and the work requests that carry them out; meters first | Equipment management in an ERP, spreadsheets of meter lots |
| **trasse** | Cross-domain | The network in the ground, electricity and fibre first: where it lies, what it is connected to and how that is known; its first function reviews the network plan of a funded fibre build-out, down to which home has a path to the PoP | Network-documentation GIS and plan reviews by hand |

Details per platform are on [Platforms](@/docs/platforms.md).

## What the crates cover

The platforms are built from crates, grouped into layers:

| Layer | Examples |
|---|---|
| Device & building | EEBUS, S2, Matter, KNX, BACnet, OPC UA, Modbus, SunSpec, DLMS/COSEM, SML, M-Bus, CLS |
| Grid & field | IEC 61850, IEC 60870-5, OpenADR, CIM/CGMES, power flow; UFTP (experimental) |
| Charging & roaming | ISO 15118, OCPP, OCPI, OICP, OCMF, DATEX II |
| Market communication | EDIFACT, AS2/AS4, BO4E |
| Telecom interfaces | WBCI, S/PRI, TM Forum, mediation |
| Quantities | Metering quantities, hot/cold meter storage, flexibility arithmetic |
| Money & ledger | Invoice arithmetic, EN 16931, SEPA, a double-entry ledger |
| Security | Shared TLS and certificate profiles |
| Runtime | The agent runtime agentplane, a hash-chained journal with failover, Kafka, a schema registry client, time-series storage, raw Ethernet |
| Lakehouse (experimental) | An Iceberg catalog that enforces row and column policy, table maintenance, change data capture, a read-only query face with metrics and data-contract checks, OpenLineage |

Every crate is published on crates.io, documented on its own site and useful without
the rest: a device maker can embed `eebus` in a heat pump without running `mako`. The
full list is the [catalogue](@/docs/catalogue.md).

## How is membership decided?

The stack is the hand-maintained list in the umbrella repository's `stack.toml`: the
fourteen platforms and the protocol, library and runtime crates.

- A crate belongs because it serves the multi-utility, not because a platform depends
  on it. Some crates have no platform user yet.
- Every crate is a standalone product, useful without any platform.
- The platforms are reference implementations. You can run their services as they are,
  build your own services on the same crates (each platform publishes its `-events`
  and `-service` crates for that), or replace a platform with any system that speaks
  the same [contracts](@/docs/contracts.md).

## What it is not

- **Not a monorepo.** Every member has its own repository, release cadence and
  documentation. The umbrella holds the map, not the code.
- **Not a finished product.** Every member is pre-1.0. The [roadmap](@/docs/roadmap.md)
  says what is proven and what is not, and each member's site has a status section.
- **Not affiliated** with any standards body, regulator or vendor. Standards are
  implemented from their public or purchased specifications.

## Where to go next

- [Why utilities need a new stack](@/docs/background.md): the background.
- [Platforms](@/docs/platforms.md) and the full [catalogue](@/docs/catalogue.md).
- [Architecture](@/docs/architecture.md): how the parts connect.
- [Getting started](@/docs/getting-started.md): check out the workspace.
