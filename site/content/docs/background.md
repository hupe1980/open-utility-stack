+++
title = "Why utilities need a new software stack"
description = "Why German utilities need new software: liberalisation, decentralisation and new laws turned annual meter reading into a regulated real-time market."
weight = 10
updated = 2026-12-15
[extra]
group = "Background"
short = "Why a new stack"
+++

Utility software was built to read a meter once a year and send one invoice. Liberalisation,
decentralised generation and a steady stream of laws have turned that business into a
regulated, real-time market with many roles. This page names what changed and what the
software must do as a result.

## What changed? {#from-annual-readings-to-quarter-hours}

For most of the twentieth century a utility's IT read the meter once a year, sent an
invoice and kept the customer record. Power flowed one way. The software matched:
monolithic billing, batch jobs, integrations left alone for a decade. Three changes
ended that.

**Liberalisation (Germany, from 1998).** EU unbundling split one company into roles: the
*supplier* (Lieferant), the *grid operator* (Netzbetreiber) and later the *metering point
operator* (Messstellenbetreiber). They may sit in one Stadtwerk group but must talk like
strangers: standardised messages, regulated deadlines, no shortcuts. In Germany this is
the *Marktkommunikation*. See [The German energy market](@/docs/energy-market.md).

**Decentralisation.** Millions of rooftop PV systems, batteries, heat pumps and wallboxes
made consumers *prosumers*. The low-voltage grid sees reverse flows and evening peaks
when cars charge. Grid operators must now *see* and sometimes *steer* single devices
below the substation. See [Grid, metering and flexibility](@/docs/grid-flexibility.md).

**Digitalisation by law.** Smart-meter rollout (MsbG), §14a EnWG control, dynamic
tariffs, the 24-hour supplier switch, energy sharing and e-invoicing are legal duties
with deadlines. Each changes processes, formats and systems.

## What does a multi-utility run? {#the-multi-utility-one-company-many-regulated-businesses}

Germany has around 900 Stadtwerke, from a few thousand to more than a million customers.
A mid-sized one runs, under one roof:

| Business | Regulated by | Talks to |
|---|---|---|
| Electricity and gas supply | EnWG, StromStG/EnergieStG, BNetzA Festlegungen | Grid operators, balancing responsible parties, customers |
| Distribution grid (electricity and gas) | EnWG, ARegV, §14a, Redispatch 2.0 | Suppliers, TSO, metering point operators, connection customers |
| District heating and water ([more](@/docs/heat.md)) | AVBFernwärmeV, FFVAV, WPG, CO2KostAufG, AVBWasserV | Customers, landlords, the municipality's heat plan |
| Metering point operation (gMSB) | MsbG, BSI TR-03109 | Gateways, grid operators, suppliers |
| Public and depot charging | AFIR, LSV, PAngV, MessEG (Eichrecht) | Drivers, eMSPs, roaming hubs, the national access point |
| Energy services: PV, heat pumps, HEMS, tenant power | EEG, GEG, MsbG | Households, installers, the grid operator |
| Fibre (FTTH) | TKG | Other carriers (provider switch), open-access partners, end customers |

Each business usually runs on a different vendor's system, joined by file transfers and
manual work. The same customer sits in four databases; the same reading is validated
three times; every vendor re-implements the same invoice arithmetic.

## Which forces act at once? {#four-forces-arriving-at-once}

### 1 · Regulation every six months

The BDEW publishes new *format versions* (Formatversionen) every April and October: a
coordinated set of EDIFACT message guides, application handbooks and code lists. On top
come BNetzA *Festlegungen* on processes, balancing (MaBiS), Redispatch, e-mobility and
energy sharing; AS4 as transport (BDEW AS4 profile 1.2); and API web services beside
EDIFACT, while existing use cases stay in EDIFACT (BNetzA notice no. 58). Each release is
a project for every market participant.

### 2 · Flexibility becomes the business

Since 2024, §14a EnWG lets grid operators limit heat pumps, wallboxes and batteries in
exchange for lower grid charges. Suppliers must offer dynamic tariffs. Energy sharing
under §42c EnWG lets neighbours share generation through the public grid. The value lies
in coordinating devices behind the meter with the grid and the market, which today live
in separate systems.

### 3 · Software must be accountable

The EU Cyber Resilience Act requires manufacturers to report exploited vulnerabilities
from September 2026; its full obligations apply from December 2027. NIS2 and the German
KRITIS rules extend security duties across the energy sector. Eichrecht (MessEG/MessEV)
lets a driver verify every kilowatt-hour they pay for. GoBD requires immutable books.
B2B e-invoicing becomes mandatory between 2025 and 2028. Each asks: *can you prove it?*

### 4 · AI in operations, with a person in charge

Utilities work through large exception queues: rejected messages (APERAK), clearing cases
(*Klärfälle*), implausible readings, disputed invoices. Language models prepare such
cases well, but regulators and auditors do not accept "the model decided". The workable
pattern: an assistant *proposes* inside a governed, replayable runtime; a person
*decides*.

## What must utility software do? {#what-utility-software-must-do}

Six requirements follow, and the stack is built on them:

1. **Composable, not monolithic.** Adopt one part, such as market communication, §14a
   control or the charging back office, next to the existing core.
2. **Regulation as tested code.** Rules, deadlines and formats implemented once, cited
   to their source, tested against conformance suites, released on the regulator's
   calendar.
3. **Exact by construction.** No floating-point energy or money. Time in Europe/Berlin,
   including 23- and 25-hour days.
4. **Edge to ledger.** One stack speaks to the heat pump, the substation, the market
   partner and the bank, so no evidence is lost between systems.
5. **Evidence everywhere.** Signed readings, signed journals, a tamper-evident ledger,
   an evidence bundle per control action.
6. **Open and verifiable.** A regulator, an auditor or a council can read the code;
   anyone can run the conformance tests.

[Architecture](@/docs/architecture.md) shows how the stack meets each one.
