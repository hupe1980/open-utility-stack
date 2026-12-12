+++
title = "Platforms"
description = "The fourteen Open Utility Stack platforms: what each one runs, for which market role, and how to deploy it as is or build your own on the same crates."
weight = 21
updated = 2026-12-12
[extra]
data = "platforms"
group = "The stack"

[extra.prose]
mako = """
**Market communication and settlement for the German electricity and gas markets.**


mako is the largest platform and the backbone of the energy domain. It validates
EDIFACT against imported BDEW profiles, follows each process from incoming message to
reply under its deadlines, and settles: grid charges and MaBiS balancing
(netzbilanzd), EEG payments (einsd), supplier billing (billingd), invoices and payment
advice (invoicd), and the ledger (accountingd). Contracts, products, documents and a
customer portal complete the estate.

- **Roles:** supplier, DSO, metering point operator, energy service provider,
  balancing responsible party, TSO-facing roles, Redispatch EIV/BTR
- **Processes:** GPKE incl. the 24-hour switch, WiM, GeLi Gas, GaBi Gas, MaBiS,
  Redispatch 2.0, §14a, NZR-EMob, energy sharing
- **Desk:** one inbox per role, clearing cases (Klärfälle) and approvals (Freigaben)
  linked to the exact process; assistants propose, people send
- **Try it:** the [browser validator](https://hupe1980.github.io/mako/validator/)
  checks an EDIFACT message locally, and nothing leaves the tab
"""
imsys = """
**Smart-meter gateway administration under BSI TR-03109-1.**


The gateway administrator (GWA) side of the intelligent metering system: gateway
inventory and configuration, certificates, tariff and communication profiles, delivery
orders, and the CLS channel to control boxes and energy managers. The administrator
never sees a reading: the gateway seals the values and sends them to the metering data
system, which receives them with the published `smgw-wan` crate. Simulators for the
gateway and meters let the whole chain run without hardware.
"""
ems = """
**Energy management behind the meter: homes, buildings, industrial sites.**


`hemsd` manages a home: PV, battery, heat pump, hot water, wallbox. It follows the
grid operator's §14a limits, the customer's dynamic tariff and comfort constraints.
`bemsd` does the same for buildings over KNX, BACnet and OPC UA. A fleet desk and a
household portal sit on top. ems is where `eebus`, `s2-kit`, `openadr`, `ocpp-kit` and
`matter-kit` meet real devices.
"""
fms = """
**Flexibility management for distribution grid operators.**


fms estimates low-voltage feeder loading from the CIM grid model, measurements and
registered §14a devices. It computes limits when a feeder approaches its rating, sends
them over the CLS channel, OpenADR or IEC 60870-5-104, and records every decision as
evidence. It runs in shadow mode first: it reads and proposes but does not control.
"""
flexpool = """
**A virtual power plant: pooling sites for markets.**


flexpool pools homes and buildings run by ems and larger plants reached over IEC 104
and SunSpec. It forecasts prices with quantiles and plans bids for day-ahead,
intraday, balancing (aFRR/mFRR) and Redispatch. It runs against a market replay
sandbox: market days are replayed on a test clock, orders are paper orders, and no
exchange is connected.
"""
quartier = """
**The rented building and the Quartier, for landlords, property managers and tenants.**


The Betriebskostenabrechnung under the BetrKV, HeizkostenV and CO2KostAufG, every amount
derived down to the receipt or the meter reading; a tenant portal with the statement,
the receipts and the monthly consumption information; rooftop PV shared among tenants
under § 42b EnWG, as Mieterstrom or through energy sharing. Meter values arrive through
the market processes and the smart-meter gateway instead of a reading round.
"""
gridplan = """
**Until when a street's grid holds, and the cheapest fix that lasts.**


Which home gets a heat pump, a car or solar, and when, is uncertain. gridplan draws
hundreds of possible futures of a street, calculates each with three-phase, unbalanced
power flows on `gridflow`, and counts those in which a limit breaks: too low a voltage,
an overloaded cable or transformer. It names the year, the place and the hour, and
compares fixes by cost and by how long they hold. It reads pandapower and SimBench
exports as they are, and says what an import had to assume. The report recalculates in
the browser as a planner moves a slider; a service shows many streets to a team.
"""
emob = """
**A self-hosted CPO and eMSP platform.**


Stations, reservations and driver cards; published prices; signed meter readings
verified on every receipt; roaming via OCPI and OICP; partner settlement; EN 16931
invoices and SEPA collection. AFIR, the Ladesäulenverordnung, PAngV, Eichrecht, THG
quota and NIS2 are coded as executable rules. `just demo` starts seven services, three
simulated stations and a local roaming peer.
"""
telco = """
**Fibre and telco billing for the Stadtwerk.**


Contracts, tariffs and usage (through `mediation`) become sealed invoices with a
plain-German explanation per charge. Provider switching and open-access orders go
through `telco-interop`, and OSS/BSS integration through TM Forum APIs (`rutmf`). It
shares the money layer with mako and emob.
"""
esales = """
**Sales for every product line, from the first offer to the partner's payout.**


Postcode and consumption give three tariffs side by side, with the saving against the
local Grundversorgung as the headline. Every offer carries a signed receipt that anyone
can recompute to the cent. The same price reaches every channel: an embeddable
checkout, field sales, partners, the telephone and AI agents over MCP. A CRM built for
the seller shows one page per customer with what to sell next and the channels the law
leaves open. Commission, statements, Gutschrift and SEPA payout run on their own.
Signed contracts go to the billing system in use, or to mako.
"""
fieldlink = """
**Contracted field work with an answer for every job.**


A spreadsheet row or an API request becomes a job; frameworks route it to a firm by
postcode, and the firm takes it from a link, without an account. Three questions are
answered with reasons: „Darf er?" (may this firm and this Monteur do it on this day),
„Ist es fertig?" (is the visit's evidence complete) and „Was ist geschuldet?" (what the
week's sealed statement owes). The Monteur works in a phone's browser. Each job ends in
a signed Akte that verifies offline, and every change is a CloudEvent. One service runs
meter exchange, fibre repair, commissioning and site inspection side by side.
"""
konto = """
**One customer account for every sector, and the bill that proves itself.**


Party, contract account, ledger, payments, dunning and the bill. The engines (mako for
energy, telco for fibre, emob for charging) keep their contracts and rate their usage;
konto takes the rated charges and their bill sections and issues one bill per account.
Every bill can be recomputed by anyone: its totals add up line by line, and its digest
is published, so a customer, an auditor or a probe can check it. Dunning ends in a
proposed suspension that the engine carries out under its own law; konto never decides
it.
"""
nameplate = """
**The installed base, with every Eichfrist and its Herleitung.**


The register of devices, where they are installed and when their legal verification
period ends (MessEG § 37, MessEV § 34 and Anlage 7). Each date names the provision that
produces it, and the independent `metering` crate recomputes it. The ERP's device list
comes in through an import with a preview; findings, visit plans under a capacity and
the lots a sample test could save follow from the register.
"""
trasse = """
**The network in the ground, and how we know where it is.**


An open GIS for utility networks, electricity and fibre first: where each cable, duct
and joint lies, what it is connected to, since when, and on what evidence. Every change
is a proposal with its evidence, whoever makes it: a drafter, an import, a measurement
or an assistant. A person accepts it.

Its first function reviews the network plan of a funded fibre build-out: it checks the
plan against the GIS-Nebenbestimmungen 5.1 and 6.0 with `fibreplan` and traces every
home to the PoP with `utilnet`. The review says how many homes have a path and how many
of those paths rest on the drawing alone. It runs in the browser without uploading the
plan.
"""
+++

A **platform** is a reference implementation for one or more market roles: a set of deployable services built from the published crates listed under it. Each platform runs on its own.

## Run a platform or build your own

Every platform publishes what its services are made of:

- the domain and protocol crates;
- a `-events` crate with its event types and schemas;
- a `-service` crate with the runtime its own services use (configuration, health probes, telemetry).

A team can deploy a platform as it is, replace one of its services with its own, or build a different system on the same crates. The [contracts](@/docs/contracts.md) keep the pieces interchangeable: a system that speaks them can take a platform's place. The journeys across platforms are described on the [roadmap](@/docs/roadmap.md).
