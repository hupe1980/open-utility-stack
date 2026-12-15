+++
title = "Telekommunikation und Glasfaser"
description = "Wie deutsche Glasfaseranbieter arbeiten: NetCo und ServiceCo, Bestellung über S/PRI, Anbieterwechsel per WBCI nach § 59 TKG, Mediation, TM-Forum-APIs, Rechnung."
weight = 14
updated = 2026-12-15
[extra]
group = "Background"
short = "Telko & Glasfaser"
+++

Ein Stadtwerk, das **Glasfasernetze bis in die Wohnung** (FTTH) baut, wird zum
Telekommunikationsanbieter nach dem Telekommunikationsgesetz (TKG), mit eigenen Schnittstellen
zu anderen Carriern und eigener Abrechnung. Die Plattform `telco` rechnet mit den
Geld-Crates des Stacks ab (`billing`, `en16931`, `sepa`, `doubleentry`), wie `mako`; `konto` kann
die bewerteten Entgelte aller drei auf eine Rechnung je Kunde bringen.

## Was sind NetCo, ServiceCo und Open Access?

Glasfasernetze sind oft in Rollen aufgeteilt:

- **NetCo**: besitzt und betreibt das passive und aktive Netz.
- **ServiceCo**: verkauft Internet, Telefon und TV an Endkunden.
- **Open Access**: andere Anbieter mieten Zugang zu den Leitungen der NetCo und versorgen
  ihre eigenen Kunden.

Die deutschen Branchenschnittstellen für Bestellung und Bereitstellung eines solchen Zugangs
sind **S/PRI** (Supplier/Partner Interfaces), spezifiziert vom Arbeitskreis AK S&P der
Branche. `telco-interop` implementiert sie.

## Wie funktioniert der Anbieterwechsel nach § 59 TKG (WBCI)?

Kunden in Deutschland dürfen den Telekommunikationsanbieter wechseln, ohne länger als einen
Werktag ohne Dienst zu sein, und ihre Rufnummer behalten (§ 59 TKG). Die Carrier stimmen den
Wechsel über **WBCI** (Wechselprozess bei Carrier-Interconnection) ab, einen standardisierten
Nachrichtenaustausch zwischen altem und neuem Anbieter mit Fristen, ähnlich dem
Lieferantenwechsel in der Energie. `telco-interop` implementiert WBCI als Sans-I/O-Crates.

## Was macht Mediation mit Nutzungsdaten?

Netze erzeugen rohe Nutzungsdaten: Verbindungsdatensätze (CDRs), Datensitzungen und
Roaming-Datensätze (GSMA TAP). Vor der Abrechnung müssen sie dedupliziert, korreliert,
validiert und abgeglichen werden, sodass die Summen aufgehen. Das ist **Mediation**, umgesetzt
im Zero-I/O-Crate `mediation` (3GPP TS 32.298, GSMA TAP).

## Was sind die TM Forum Open APIs?

Das TM Forum standardisiert die Geschäfts-APIs der Branche: Produktkatalog,
Produktbestellung, Kundenrechnung, Nutzung und viele mehr. `rutmf` liefert Rust-Typen und
Clients, v5 zuerst, sodass `telco` sich an OSS/BSS-Systeme anbinden kann, die diese APIs
sprechen.

## Was muss eine Telekommunikationsrechnung zeigen?

Das TKG legt fest, was eine Rechnung enthalten muss (§ 62 TKG), und gibt Kunden Anspruch auf
einen Einzelverbindungsnachweis (§ 65 TKG). `telco` macht aus Vertrag, Tarif und Nutzung eine
versiegelte Rechnung mit einer Erklärung in einfachem Deutsch zu jeder Position, stellt sie,
wo vorgeschrieben, als E-Rechnung nach EN 16931 aus, zieht per SEPA ein und bucht sie in ein
manipulationssicheres Hauptbuch.
