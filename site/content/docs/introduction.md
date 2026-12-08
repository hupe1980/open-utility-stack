+++
title = "Introduction"
description = "What Open Utility Stack is, what it contains, and how membership is decided."
weight = 1
[extra]
group = "Start"
+++

## In one paragraph

Open Utility Stack is an open-source operating system for a **multi-utility**: the
kind of company, typically a German *Stadtwerk*, that is at once an electricity and gas
supplier, a distribution grid operator, a metering point operator, a charge point
operator and often a fibre provider. It consists of **twelve platforms**, which are
deployable sets of services, one per market role or cross-domain function. They are built from **open Rust
protocol and library crates**, and each crate is usable on its own.

## The twelve platforms

| Platform | Domain | Runs | Replaces or complements |
|---|---|---|---|
| **mako** | Energy | Market communication and settlement for electricity and gas: EDIFACT over AS4, GPKE, WiM, GeLi Gas, MaBiS, Redispatch 2.0, grid, EEG and supplier billing, a ledger and a customer portal | The MaKo modules of an IS-U, Schleupen or Wilken estate, or the whole back office |
| **imsys** | Energy | Smart-meter gateway administration (GWA) under BSI TR-03109-1 | A licensed GWA system |
| **ems** | Energy | Energy management for homes (hemsd), buildings (bemsd) and industrial sites, with §14a control, dynamic tariffs, PV, battery, heat pump and EV | Closed HEMS boxes and building management silos |
| **fms** | Energy | DSO flexibility management: estimating low-voltage feeder load, computing §14a limits and recording every decision as evidence | Spreadsheets and vendor-specific control-box portals |
| **flexpool** | Energy | Virtual power plant: pooling sites for day-ahead, intraday, balancing (aFRR/mFRR) and Redispatch | Closed aggregator platforms |
| **quartier** | Energy | The rented building: the Betriebskostenabrechnung derived down to the receipt, a tenant portal, rooftop PV shared among tenants (§ 42b, Mieterstrom) | Spreadsheets, statement modules of property-management software, separate tenant apps |
| **emob** | E-mobility | CPO and eMSP back office: stations, driver cards, tariffs, Eichrecht-verified billing, roaming, AFIR compliance | A CSMS licensed per connector |
| **telco** | Telco | Fibre and telco billing: contracts, tariffs, usage, sealed invoices, provider switching | Telco-only billing systems |
| **esales** | Cross-domain | Sales for every product line: tariff comparison against the Grundversorgung, signed recomputable offers, checkout, a seller's CRM, lawful calls, partner commission and SEPA payout | Sales and partner-commission tools bolted onto the billing system |
| **fieldlink** | Cross-domain | Contracted field work (meter exchange, fibre repair, commissioning, inspection): who may do the job, whether the visit is complete, what is owed, and a signed Akte per job | E-mail, spreadsheets and the contractor's own portal |
| **konto** | Cross-domain | One customer account for every sector: party, contract account, ledger, payments, dunning and one bill that proves itself; it bills the engines' rated charges and proposes, never decides, a suspension | A separate billing and dunning system per sector |
| **nameplate** | Cross-domain | The installed base: which device is installed where, its Eichfrist and due dates, replacement rounds and rollout waves, and the work requests that carry them out; meters first | The equipment and device management of SAP PM or IS-U, Maximo, spreadsheets of meter lots |

## The protocol and library crates

Below the platforms sit the crates they are built from, grouped into layers:
*device & building* (EEBUS, S2, Matter, KNX, BACnet, OPC UA, DLMS/COSEM, SML, M-Bus, CLS),
*grid & field* (IEC 61850, IEC 60870-5, OpenADR, CIM/CGMES and, experimental, UFTP), *charging & roaming*
(ISO 15118, OCPP, OCPI, OICP, OCMF, DATEX II), *market communication* (EDIFACT, AS2/AS4, BO4E),
*telecom interfaces* (WBCI, S/PRI, TM Forum, mediation), *quantities* (metering
quantities, hot/cold meter storage, flexibility arithmetic) and *money & ledger* (invoice arithmetic, EN 16931,
SEPA, a double-entry ledger), *security* (shared TLS and certificate profiles) and
*runtime* (the agent runtime agentplane, a hash-chained journal with failover, Kafka, a
schema registry client, time-series storage, raw Ethernet) and, experimental, a
*lakehouse* (an Iceberg catalog that enforces row and column policy, table maintenance,
change data capture, a read-only query face with metrics and data-contract checks,
OpenLineage).

Each crate is published on crates.io, documented on its own site, and useful
without the rest. An OEM can embed `eebus` in a heat pump without ever running
`mako`.

## How membership is decided

The stack is the list in the umbrella repository's `stack.toml`, maintained by hand:
the twelve platforms and the protocol, library and runtime crates. Every crate is a
standalone product, useful without any platform. A crate belongs to the stack because
it serves the multi-utility, not because a platform happens to depend on it today, so
some crates have no platform user yet. The platforms are reference implementations,
compositions of the crates: run their services as they are, build your own services on
the same crates (each platform publishes its `-events` and `-service` crates for that),
or replace a platform with any system that speaks the same contracts.

## What it is not

- **Not a monorepo.** Every member has its own repository, release cadence and
  documentation. The umbrella holds the map, not the code.
- **Not a finished product.** Every member is pre-1.0. The [roadmap](@/docs/roadmap.md)
  says what is proven and what is not, and each member's site carries an honest status
  section.
- **Not affiliated** with any standards body, regulator or vendor. Standards are
  implemented from their public or purchased specifications.

## Where to go next

- Read [Why utilities need a new stack](@/docs/background.md) for the background.
- Browse the [platforms](@/docs/platforms.md) and the full [catalogue](@/docs/catalogue.md).
- See how the parts connect in [Architecture](@/docs/architecture.md).
- Check out the workspace with [Getting started](@/docs/getting-started.md).
