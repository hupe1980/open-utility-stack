+++
title = "E-mobility"
description = "How public EV charging works in Germany: ISO 15118, OCPP, OCPI and OICP roaming, CPO and eMSP, Eichrecht with OCMF, AFIR and balancing in the energy market."
weight = 13
updated = 2026-12-15
[extra]
group = "Background"
short = "E-mobility"
+++

A public charging session links the car, the charger, the operator's backend, a roaming
partner and the driver's invoice, each over its own protocol, under German measurement law
and EU rules. **emob** runs the backend of that chain; member crates cover each protocol.

## Which protocols link car, charger and backend?

<figure class="diagram">
<pre>
  EV ──ISO 15118 / DIN 70121──► charger ──OCPP──► CSMS (CPO) ──OCPI / OICP──► eMSP ──► driver
   │                              │                    │                                │
   │ Plug &amp; Charge certificates    │ signed meter value │ CDR, tariff                    │ invoice
   └──────────────────────────────┴──── OCMF ──────────┴──── Eichrecht: verifiable kWh ─┘
</pre>
<figcaption>Car to charger to backend to roaming partner. Every arrow is a member crate; emob runs the backend.</figcaption>
</figure>

| Link | Protocol | Member |
|---|---|---|
| Car ↔ charger | **ISO 15118-2 / -20** (incl. bidirectional charging, Plug & Charge), DIN SPEC 70121 for older DC chargers | `iso15118` |
| Charger ↔ backend | **OCPP** 1.6J, 2.0.1, 2.1 | `ocpp-kit` |
| Signed meter values | **OCMF** (Open Charge Metering Format) | `ocmf` |
| Backend ↔ roaming partners | **OCPI** 2.1.1–2.3.0 (peer-to-peer or hub), **OICP** 2.3 (Hubject) | `ocpi-kit`, `oicp-kit` |
| Backend ↔ the public | **DATEX II** (AFIR recharging profile) to the national access point | `datex2` |
| Backend ↔ home and grid | EEBUS, §14a | `eebus` |
| Invoice, payment, books | EN 16931, SEPA, ledger | `en16931`, `sepa`, `doubleentry` |

## Who is CPO, eMSP and roaming hub?

- **CPO** (charge point operator): owns and runs chargers and sets the price at the charger.
- **eMSP** (e-mobility service provider): issues charging cards or apps to drivers and bills
  them, including at other operators' chargers through roaming.
- **Roaming hub**: a clearing house between many CPOs and eMSPs (Hubject with OICP, others
  with OCPI).

Many Stadtwerke are both CPO and eMSP. **emob** runs both roles in one system: CSMS, eMSP,
tariff engine, roaming, billing, an operator desk ("Heute") and a driver portal.

## How does Eichrecht make kilowatt-hours verifiable?

German measurement law (MessEG/MessEV) requires that the driver can verify the energy they
pay for. Chargers sign their meter readings, and the driver checks the signature with the
public key, typically in the S.A.F.E. transparency software. **ocmf** parses and verifies
these signed records without re-serialising the signed bytes, for all seven signature curves
of the format. emob shows the meter key and the verification on every receipt.

## Which charging rules apply? AFIR and German law

| Rule | What it requires | In the stack |
|---|---|---|
| **AFIR** (EU Alternative Fuels Infrastructure Regulation) | Ad-hoc card payment at new fast chargers, price transparency, static and dynamic data published through a national access point | `emob` rules; DATEX II feed via `datex2` |
| **Ladesäulenverordnung (LSV)** | Technical and payment requirements for public chargers | `emob` rules |
| **PAngV** | Price display: the kWh price must be clear before charging | `emob` tariffs |
| **THG-Quote** | Greenhouse-gas quota trading for charged energy | `emob` THG module |
| **NIS2** | Security duties for larger operators | `emob` operations |
| **§14a EnWG** | Private and depot wallboxes as controllable devices | `ems`, `eebus`, `ocpp-kit` |

## How is charging balanced in the energy market?

Energy delivered at a public charger must be balanced in a supplier's balancing group,
quarter hour by quarter hour. BNetzA's *NZR-EMob* rules let a driver bring their own supplier
to a public charger ("Modell 2"), with charging points aggregated in a virtual balancing area.
emob splits each session into quarter-hour slots with their measurement provenance;
`mako-emob` handles the market messages. Bidirectional charging (V2G) adds feed-in to the
same chain.

## Why exact decimals for prices and energy?

Charging tariffs combine energy, time, parking and flat fees, and rounding errors add up across
sessions and roaming partners. `emob` keeps money and energy as exact decimals, never binary
floats, and its quarter-hour split conserves energy exactly; `ocpi-kit` rates tariffs in exact
decimals.
