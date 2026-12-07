+++
title = "Platforms"
description = "The eleven deployable platforms: what each runs, for whom, and which crates it is built from."
weight = 21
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
smgw = """
**Smart-meter gateway administration under BSI TR-03109-1.**


The gateway administrator (GWA) side of the intelligent metering system: gateway
inventory and configuration, certificates, tariff and communication profiles, and the
CLS channel to control boxes and energy managers. It ships with simulators for the
gateway and meters so the whole chain can run without hardware. imsys is what makes the
§14a control path and meter data delivery work for a metering point operator.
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
intraday, balancing (aFRR/mFRR) and Redispatch. Today it runs against a market replay
sandbox. Connecting to real markets is a later horizon.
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
Signed contracts go to the billing system: SAP IS-U, Schleupen, powercloud or mako.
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
+++

Each platform is a deployable estate for one or more market roles. Each is built from the protocol and library crates listed under it, and each runs on its own. The cross-platform journeys are described on the [roadmap](@/docs/roadmap.md).
