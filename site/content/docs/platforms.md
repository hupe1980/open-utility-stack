+++
title = "Platforms"
description = "The Open Utility Stack platforms: what each runs, for which market role, and how to deploy it as is or build your own on the same crates."
weight = 21
updated = 2026-12-24
[extra]
data = "platforms"
group = "The stack"

[extra.prose]
mako = """
**Market communication and settlement for the German electricity and gas markets.**


mako validates EDIFACT against BDEW profiles, runs each market process from incoming message
to reply under its deadlines, and settles: grid charges and MaBiS (netzbilanzd), EEG and KWKG
feed-in (einsd), retail billing (billingd), checks of incoming invoices (invoicd) and the
ledger with SEPA and dunning (accountingd). Contracts, products, documents and a customer
portal complete it.

- **Roles:** supplier, DSO, metering point operator, energy service provider,
  balancing responsible party, TSO-facing roles, Redispatch EIV/BTR
- **Processes:** GPKE incl. the 24-hour switch, WiM, GeLi Gas, GaBi Gas, MaBiS,
  Redispatch 2.0, §14a, NZR-EMob, energy sharing
- **Desk:** one inbox per role; clearing cases (Klärfälle) and approvals (Freigaben)
  linked to their process; assistants propose, people send
- **Try it:** the [EDIFACT validator](https://hupe1980.github.io/mako/validator/) runs in
  the browser; nothing leaves the tab
"""
imsys = """
**Smart-meter gateway administration under BSI TR-03109-1.**


`gwad` is a gateway administrator (GWA) with a browser desk. It wakes gateways, orders
deliveries, reads their state and logs, raises alarms and flags certificates that expire
within 90 days. It limits a device behind a gateway, through a control box or directly, and
proves from the gateway's log that the device confirmed. It reports the rollout quotas of
§ 45 MsbG. It never sees a reading: the gateway signs and encrypts the values and sends
them to the external market participant. Simulators for meter, gateway and receiving
participant run the whole exchange without hardware.
"""
ems = """
**Energy management behind the meter: homes, buildings, industrial sites.**


`hemsd` manages a home: PV, battery, heat pump, hot water, wallbox. A deterministic guard
holds the §14a and § 9 EEG limits, fuses and device ratings on every control tick; a
quarter-hour planner schedules against prices, forecasts and deadlines. `bemsd` serves
buildings over BACnet, KNX and OCPP and shares a §14a limit among a rented building's heat pump
and tenants' wallboxes; `cemsd` serves industrial sites over OPC UA and OpenADR. Fleet
services add prices, weather, history, an operator desk and a household portal. `emstest`
tests any energy manager against a simulated household and §14a control box.
"""
fms = """
**Flexibility management for distribution grid operators.**


fms estimates low-voltage feeder loading from the CIM grid model, IEC 104 measurements and
registered §14a devices. It asks the flexibility market first (UFTP), computes §14a limits
only when the grid needs them, and sends them to a commissioned metering point operator or
over OpenADR. Every input and decision goes into a hash-chained evidence log; a single record
can be proven to its customer with a signed RFC 9162 proof. It runs in shadow mode: it
computes and records limits but controls nothing.
"""
flexpool = """
**A virtual power plant for aggregators.**


flexpool pools batteries, homes, depots and heat sites and reads SunSpec and IEC 104 devices. It
forecasts prices as quantiles, plans day-ahead and intraday auctions, bids FCR and aFRR
capacity, and turns UFTP requests from grid operators into offers. It bids only what every
member can deliver and checks the TSO's answer to each schedule against the nomination. A person releases every
order, and every order can be recomputed. It runs against a sandbox: market days replay on a
test clock, orders are paper orders, no exchange is connected, devices are only read.
"""
quartier = """
**The service-charge statement of a rented building, each amount derived to its receipt.**


quartier computes the service-charge statement of a rented building: operating costs under the BetrKV, heating and
hot water under the HeizkostenV, the landlord's share of the CO₂ price. Every amount derives to a receipt or a
reading, and the formal requirements are checked before a second person releases the run. It does not
print the statement as a PDF, and has no tenant portal and no tenant power.
"""
gridplan = """
**Until when a street's grid holds, and the cheapest fix that lasts.**


gridplan draws hundreds of possible futures of heat pumps, cars and solar for a street,
calculates each with three-phase, unbalanced power flows on `gridflow`, and counts those in
which a voltage, cable or transformer limit breaks. It names the year, the place and the
hour, and compares fixes by cost and by how long they hold. It reads pandapower and SimBench
exports and states what an import had to assume. It answers a connection request with what
fits and for how many hours a flexible connection would limit it, and offers turning house
connections onto other phases beside the cable. The report recalculates in the browser as a
planner moves a slider; a service shows many streets to a team.
"""
emob = """
**A self-hosted CPO and eMSP platform.**


Stations, reservations and driver cards; published prices; signed meter readings
verified on every receipt; roaming via OCPI and OICP; partner settlement; EN 16931
invoices and SEPA collection. AFIR, the Ladesäulenverordnung, PAngV, Eichrecht, THG
quota and NIS2 are coded as cited rules. `just demo` starts seven services, three
simulated stations and a local roaming peer.
"""
telco = """
**Fibre and telco billing for the Stadtwerk.**


Contracts, tariffs and usage (normalised by `mediation`) become rated charges with a
plain-German explanation each; every closed month goes to `konto`, which issues the invoice
and collects it. Prepaid credit stays in telco. Open-access orders arrive over S/PRI
(`telco-interop`); TM Forum types come from `rutmf`.
"""
esales = """
**Sales for every product line, from the first offer to the partner's payout.**


Postcode and consumption give three tariffs side by side, with the saving against the local
Grundversorgung as the headline. Every offer carries a signed receipt that anyone can
recompute to the cent. The same price reaches an embeddable checkout, field sales, partners,
the telephone and AI agents over MCP. The CRM shows one page per customer with what to sell
next and the channels the law allows. Commission, statements, Gutschrift and SEPA payout run
automatically; signed contracts go to the billing system in use, or to mako.
"""
fieldlink = """
**Contracted field work with an answer for every job.**


A spreadsheet row or an API request becomes a job; frameworks route it to a firm by
postcode, and the firm takes it from a link, without an account. Three questions are
answered with reasons: „Darf er?" (may this firm and this Monteur do it on this day),
„Ist es fertig?" (is the visit's evidence complete) and „Was ist geschuldet?" (what the
week's sealed statement owes). The Monteur works in a phone's browser. Each job ends in a
signed Akte that verifies offline, and every change is a CloudEvent. One service runs meter
exchange, fibre repair, commissioning and site inspection side by side.
"""
konto = """
**One customer account for every sector, and the bill that proves itself.**


Contract account, ledger, payments and payouts, dunning and the bill. The engines (mako for
energy, telco for fibre, emob for charging) keep their contracts, say who the bill goes to and
rate their usage; konto takes the rated charges and their bill sections and issues one bill per
account. Invoices another system issued are collected on the same account. Direct debits and
payouts go to the bank over EBICS, each run once, and statements come back by themselves; each
engine learns per charge what became of its money.
Anyone can recompute a bill: its totals add up line by line, and its digest is published.
Dunning ends in a suspension that a person decides and the engine carries out under its
own law.
"""
nameplate = """
**The installed base, with every Eichfrist and its Herleitung.**


The register of devices, where they are installed and when their legal verification period
ends (MessEG § 37, MessEV § 34 and Anlage 7). Each date names the provision that produces it,
and the independent `metering` crate recomputes it. The ERP's device list comes in through an
import with a preview. From the register follow findings, visit plans under a capacity, and
the lots a sample test could save.
"""
trasse = """
**The network in the ground, and how we know where it is.**


An open GIS for utility networks. It checks the network plan of a funded fibre build-out
against the GIS-Nebenbestimmungen 5.1 and 6.0 (`fibreplan`) and traces every home to the PoP
(`utilnet`): how many homes have a path, and how many of those paths rest on the drawing
alone. Where the plan is unclear, it asks a question with its evidence instead of guessing.
The check runs in the browser without uploading the plan.

`trassed` keeps a network record with two times on every object. Every change is a proposal
that a second person decides. QGIS connects through OGC API – Features, or offline through a
GeoPackage written by `geopkg`.
"""
+++

A **platform** is a reference implementation for one or more market roles: deployable services built from the published crates listed under it. Each runs on its own.

## Run a platform or build your own

Every platform publishes what its services are made of:

- the domain and protocol crates;
- a `-events` crate with its event types and schemas;
- a `-service` crate with the runtime its own services use (configuration, health probes, telemetry).

A team can deploy a platform as it is, replace one of its services with its own, or build a different system on the same crates. The [contracts](@/docs/contracts.md) keep the pieces interchangeable: a system that speaks them can take a platform's place.
