+++
title = "The German energy market"
description = "How German energy market communication works: market roles, MaLo and MeLo IDs, EDIFACT and PIDs, AS4, GPKE and WiM, deadlines and format versions."
weight = 11
updated = 2026-12-15
[extra]
group = "Background"
short = "German energy market"
+++

German electricity and gas market communication (*Marktkommunikation*, MaKo) is a set of
standardised messages between market roles, each tied to a business process and a deadline:
a supplier switch, a meter reading, a grid-charge invoice. The `mako` platform implements it.

## Which market roles are there?

| Role (German) | Abbreviation | What it does |
|---|---|---|
| Lieferant | LF | Sells energy to the customer; holds the supply contract |
| Netzbetreiber (Verteilnetzbetreiber) | NB / VNB | Runs the distribution grid; owns the grid connection and the market location |
| Übertragungsnetzbetreiber | ÜNB | Runs the transmission grid and a control area: 50Hertz, Amprion, TenneT and TransnetBW |
| Messstellenbetreiber | MSB | Installs and operates meters and gateways and delivers meter data. The *grundzuständige* MSB (gMSB) is responsible by default |
| Bilanzkreisverantwortlicher | BKV | Responsible for a balancing group: feed-in must equal offtake in every quarter hour |
| Bilanzkoordinator | BIKO | The TSO role that settles balancing groups |
| Energieserviceanbieter | ESA | A third party that receives meter data with the customer's consent |
| Einsatzverantwortlicher / Betreiber der technischen Ressource | EIV / BTR | Redispatch 2.0 roles for controllable plants |

A Stadtwerk group often holds several roles. Unbundling requires them to use the same
market processes as unrelated partners.

## How are locations and market partners identified? {#locations-and-identifiers}

| Identifier | Means | Example |
|---|---|---|
| **MaLo-ID** (Marktlokation) | Where energy is supplied or fed in, the commercial view; 11 digits with check digit | A household's supply point |
| **MeLo-ID** (Messlokation) | Where energy is measured, the physical view; 33 characters | A meter |
| **NeLo-ID** (Netzlokation) | The grid connection side | Grid-charge billing |
| **TR-ID / SR-ID** | Technical and controllable resources | §14a devices, Redispatch |
| **Marktpartner-ID** (BDEW/DVGW code) | A market participant | Sender and recipient of a message |
| **EIC** | European energy identification code | Balancing areas, TSOs |
| **OBIS** | A measured quantity on a meter | 1-0:1.8.0 = active energy import |

`rubo4e` validates these as typed values, check digits included.

## Which messages are exchanged? EDIFACT, MIG, AHB and PIDs {#messages-edifact-guides-and-prufidentifikatoren}

The market uses **UN/EDIFACT** (ISO 9735). For each message type the BDEW publishes, under
*EDI@Energy*:

- a **MIG** (Message Implementation Guide): which segments, in which order, with which codes;
- an **AHB** (Anwendungshandbuch): for each business use case, identified by a
  **Prüfidentifikator** (PID), which fields are mandatory, conditional or forbidden, with the
  conditions written as logical expressions.

| Message | Used for |
|---|---|
| **UTILMD** | Master data: registrations, switches, deregistrations, master data changes |
| **MSCONS** | Meter readings and load profiles |
| **APERAK** | Application error and acknowledgement |
| **CONTRL** | Syntax acknowledgement |
| **INVOIC / REMADV** | Invoices (grid charges, metering) and payment advice |
| **ORDERS / ORDRSP / ORDCHG** | Orders, e.g. for meter data or device changes |
| **IFTSTA** | Status information |
| **PRICAT** | Price catalogues |
| **UTILTS** | Time series and calculation formulas |
| **REQOTE / QUOTES** | Requests for quotation and quotes |

`edifact` parses and writes the syntax. `edi-energy` reads the BDEW guides and validates each
message against the MIG and the AHB conditions of its PID.

## How are messages transported? {#transport-as2-as4-and-what-comes-next}

- **AS4** (OASIS ebMS 3) is mandatory for electricity since April 2024 and for gas since
  April 2025; the BDEW **AS4-Profil 1.2** applies since 1 October 2026. It gives signed and
  encrypted messages, receipts and certificates from the energy sector's PKI.
- **API web services** cover two electricity uses beside EDIFACT: identifying a market
  location and controlling smart-meter devices. BNetzA notice no. 58 keeps UTILTS and the
  other formats in EDIFACT.

`asx` implements AS4 with the BDEW profile, and AS2; `mako`'s makod runs the gateway with
mutual TLS. `energy-api` implements the web services.

## Which market processes are there? {#processes}

| Process set | Scope |
|---|---|
| **GPKE** | Electricity customer processes: supplier switch, move-in and move-out, end of supply, master data changes, billing data |
| **LFW24** | The 24-hour supplier switch, in force since June 2025: a switch completes within one working day |
| **WiM** | Metering processes: MSB changes, device changes, meter data |
| **GeLi Gas** | Gas customer processes, the gas counterpart of GPKE |
| **GaBi Gas / KoV** | Gas balancing and the cooperation agreement between gas grid operators |
| **MaBiS** | Electricity balancing settlement: aggregated time series to balancing groups and the TSO, which decide who pays for which quarter hour |
| **Redispatch 2.0** | Planned and controlled adjustment of plants ≥ 100 kW (and controllable ones) to relieve grid congestion, with compensation |
| **§14a processes** | Registration and control of controllable consumers; reduced grid charges (modules 1–3) |
| **NZR-EMob** | Grid use for public charging, incl. "Modell 2", where charging points are balanced in a virtual balancing area |
| **Energy sharing (§42c EnWG)** | Sharing generation among participants through the public grid |

## How do deadlines (Fristen) work?

Most deadlines count **working days** (*Werktage*): weekends and public holidays don't count,
and some holidays differ by federal state. APERAK replies have short windows, registrations
need lead time (*Vorlauf*), and MaBiS runs on daily and monthly cycles. `mako-fristen` computes
them from the rules and the holiday calendar.

## Why is a day not always 24 hours? {#time-the-hardest-easy-problem}

German energy runs on **Europe/Berlin** time:

- A day has **23 hours** in March and **25 hours** in October, so a daily load profile has 92
  or 100 quarter hours, not 96.
- The **gas day** runs from 06:00 to 06:00.
- Market time series travel in UTC but are settled in local time.

`metering` builds these rules into its types.

## What is a format version (FV)? {#format-releases}

Format versions take effect on **1 April and 1 October** and can change segments, codes,
conditions and processes. Not every date brings one: on 1 April 2027 no EDIFACT format changes
(BNetzA notice no. 58). The dates are in the [regulatory calendar](@/docs/roadmap.md).
