+++
title = "Telekommunikation und Glasfaser"
description = "Wie deutsche Glasfaseranbieter arbeiten: NetCo und ServiceCo, Bestellung über S/PRI, Anbieterwechsel per WBCI nach § 59 TKG, Mediation, TM-Forum-APIs, Rechnung."
weight = 14
updated = 2026-12-24
[extra]
group = "Background"
short = "Telko & Glasfaser"
+++

Ein Stadtwerk, das **Glasfasernetze bis in die Wohnung** (FTTH) baut, wird zum
Telekommunikationsanbieter nach dem Telekommunikationsgesetz (TKG), mit eigenen Schnittstellen
zu anderen Carriern wie S/PRI und WBCI und eigener Abrechnung. Die Plattform `telco` bewertet
Glasfaser und Telefonie und erklärt jedes Entgelt; `konto` stellt die Rechnung und bringt die
Entgelte von `telco`, `mako` und `emob` auf eine Rechnung je Kunde.

## Was sind NetCo, ServiceCo und Open Access?

Glasfasernetze sind oft in Rollen aufgeteilt:

- **NetCo**: besitzt und betreibt das passive und aktive Netz.
- **ServiceCo**: verkauft Internet, Telefon und TV an Endkunden.
- **Open Access**: andere Anbieter mieten Zugang zu den Leitungen der NetCo und versorgen
  ihre eigenen Kunden.

Bestellt und bereitgestellt wird ein solcher Zugang über **S/PRI** (Supplier/Partner
Interfaces), spezifiziert vom Arbeitskreis AK S&P der Branche und umgesetzt in `telco-interop`.

## Wie funktioniert der Anbieterwechsel nach § 59 TKG (WBCI)?

Kunden dürfen den Telekommunikationsanbieter wechseln, ohne länger als einen Werktag ohne
Dienst zu sein, und ihre Rufnummer behalten (§ 59 TKG). Alter und neuer Anbieter stimmen den
Wechsel über **WBCI** (Wechselprozess bei Carrier-Interconnection) ab, einen standardisierten
Nachrichtenaustausch mit Fristen. `telco-interop` implementiert WBCI und S/PRI als
Sans-I/O-Crates.

## Was macht Mediation mit Nutzungsdaten?

**Mediation** macht aus rohen Nutzungsdaten (Verbindungsdatensätze, Datensitzungen,
Roaming-Datensätze nach GSMA TAP) abrechenbare Nutzung: dedupliziert, korreliert, validiert
und abgeglichen, sodass die Summen aufgehen. Die Crate `mediation` setzt sie um; `telco` nutzt
sie für Datensätze aus Festnetz-Vermittlungsstellen.

## Was sind die TM Forum Open APIs?

Das TM Forum standardisiert die Geschäfts-APIs der Branche, etwa Produktkatalog,
Produktbestellung, Kundenrechnung und Nutzung. `rutmf` liefert Rust-Typen und Clients, v5
zuerst; `telco` nutzt sie für Rechnungen und Nutzung.

## Was muss eine Telekommunikationsrechnung zeigen?

Das TKG legt fest, was eine Rechnung enthalten muss (§ 62 TKG), und gibt Kunden Anspruch auf
einen Einzelverbindungsnachweis (§ 65 TKG). `telco` macht aus Vertrag, Tarif und Nutzung
bewertete Entgelte mit einer Erklärung in einfachem Deutsch und übergibt jeden abgerechneten
Monat an `konto`, das die Rechnung stellt (PDF, XRechnung, ZUGFeRD) und einzieht. Prepaid-Guthaben
bleibt in `telco`.
