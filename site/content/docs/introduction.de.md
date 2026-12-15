+++
title = "Einführung in Open Utility Stack"
description = "Open Utility Stack ist Open-Source-Software für Stadtwerke: Plattformen für Energie, Elektromobilität und Telko, gebaut aus eigenständigen Rust-Crates."
weight = 1
updated = 2026-12-15
[extra]
group = "Start"
short = "Einführung"
+++

Open Utility Stack ist Open-Source-Software für den Betrieb eines
Mehrspartenunternehmens: einsatzfähige Plattformen für Energie, Elektromobilität und
Telekommunikation, gebaut aus Rust-Crates für Protokolle und Bibliotheken, die jede für
sich funktionieren.

## Was ist Open Utility Stack? {#was-ist-open-utility-stack}

- **Mehrspartenunternehmen:** ein Unternehmen, meist ein Stadtwerk, das zugleich Strom-
  und Gaslieferant, Verteilnetzbetreiber, Messstellenbetreiber, Ladepunktbetreiber und
  oft Glasfaseranbieter ist.
- **Plattform:** eine auslieferbare Gruppe von Diensten für eine Marktrolle oder eine
  spartenübergreifende Funktion.
- **Crate:** ein auf crates.io veröffentlichtes Rust-Paket. Protokoll-Crates setzen je
  einen Standard um; Bibliotheks-Crates enthalten Fachregeln wie exakte Mengen oder
  Rechnungsarithmetik.

## Welche Plattformen hat der Stack? {#die-vierzehn-plattformen}

| Plattform | Bereich | Leistet |
|---|---|---|
| **mako** | Energie | Marktkommunikation und Abrechnung für Strom und Gas: EDIFACT über AS4, GPKE, WiM, GeLi Gas, MaBiS, Redispatch 2.0, Netz-, EEG- und Lieferantenabrechnung, ein Hauptbuch, ein Kundenportal |
| **imsys** | Energie | Smart-Meter-Gateway-Administration (GWA) nach BSI TR-03109-1 |
| **ems** | Energie | Energiemanagement für Haushalte, Gebäude und Industriestandorte: Steuerung nach § 14a, dynamische Tarife, PV, Batteriespeicher, Wärmepumpe, E-Auto |
| **fms** | Energie | Flexibilitätsmanagement für Verteilnetzbetreiber: Last von Niederspannungsabgängen aus dem Netzmodell, Grenzen nach § 14a, jede Entscheidung als Nachweis |
| **flexpool** | Energie | Virtuelles Kraftwerk: bündelt Standorte für Day-Ahead, Intraday, Regelenergie (aFRR/mFRR) und Redispatch |
| **quartier** | Energie | Das vermietete Gebäude: die Betriebskostenabrechnung bis zum Beleg, ein Mieterportal, PV vom Dach geteilt unter den Mietern (§ 42b, Mieterstrom) |
| **gridplan** | Energie | Niederspannungsnetzplanung: Hunderte möglicher Zukünfte je Straße, jede als unsymmetrische Lastflussrechnung; das Jahr, in dem eine Grenze reißt, und die günstigste dauerhafte Maßnahme |
| **emob** | Elektromobilität | Backoffice für CPO und eMSP: Ladestationen, Ladekarten, Tarife, eichrechtskonforme Abrechnung, Roaming, AFIR |
| **telco** | Telekommunikation | Abrechnung für Glasfaser und Telekommunikation: Verträge, Tarife, Nutzung, versiegelte Rechnungen, Anbieterwechsel |
| **esales** | Spartenübergreifend | Vertrieb für jede Produktlinie: signierte nachrechenbare Angebote, Abschluss, ein CRM für Vertriebler, rechtskonforme Anrufe, Partnerprovision, SEPA-Auszahlung |
| **fieldlink** | Spartenübergreifend | Beauftragte Außendienstarbeit: wer den Auftrag ausführen darf, ob der Einsatz vollständig ist, was geschuldet wird, eine signierte Akte je Auftrag |
| **konto** | Spartenübergreifend | Ein Kundenkonto für alle Sparten: Partner, Vertragskonto, Hauptbuch, Zahlungen, Mahnwesen, eine Rechnung, die sich selbst belegt |
| **nameplate** | Spartenübergreifend | Der installierte Bestand: welches Gerät wo eingebaut ist, seine Eichfrist, Turnuswechsel, Rollout-Wellen; zuerst Zähler |
| **trasse** | Spartenübergreifend | Ein offenes GIS für Versorgungsnetze, zuerst Strom und Glasfaser; prüft den Netzplan eines geförderten Glasfaserausbaus bis zu der Frage, welcher Haushalt den PoP erreicht |

Einzelheiten und Stand je Plattform: [Plattformen](@/docs/platforms.de.md).

## Was decken die Crates ab? {#was-die-crates-abdecken}

| Schicht | Deckt ab |
|---|---|
| Gerät & Gebäude | EEBUS, S2, CLS, DLMS/COSEM, SML, M-Bus, Matter, KNX, BACnet, OPC UA, Modbus, SunSpec |
| Netz & Feld | IEC 61850, IEC 60870-5, OpenADR, CIM/CGMES, UFTP (experimentell); Lastfluss und Zustandsschätzung, Strömung in Wärme- und Gasnetzen, ein Netzmodell für alle Sparten, das Liegenschaftskataster ALKIS, GeoPackage |
| Laden & Roaming | ISO 15118, OCPP, OCPI, OICP, OCMF, DATEX II |
| Marktkommunikation | EDIFACT, AS2/AS4, BO4E, EDI@Energy, DVGW-Gasnachrichten, Redispatch-2.0-XML, BDEW-API-Webdienste, Marktstammdatenregister, ENTSO-E |
| Telekommunikationsschnittstellen | WBCI, S/PRI, TM Forum Open APIs, Mediation, Netzpläne geförderter Glasfaserprojekte |
| Größen | Exakte Messgrößen, Heiß-/Kaltspeicher für Zählerdaten, Flexibilitätsarithmetik, PV- und Windertrag, EEG-Vergütung, Ausfallarbeit im Redispatch, probabilistische Prognosen |
| Geld & Hauptbuch | Rechnungsarithmetik, Energiesteuern und Umlagen, EN 16931, SEPA, EBICS, ein Hauptbuch mit doppelter Buchführung, DATEV |
| Sicherheit | Gemeinsame Profile für TLS und Zertifikate |
| Laufzeit | Die Agenten-Laufzeit agentplane, ein hash-verkettetes Journal entschiedener Fakten, CloudEvents, Kafka, ein Client für eine Schema-Registry, Zeitreihenspeicher, Raw Ethernet |
| Lakehouse & Datenaustausch | Experimentelle Iceberg-Crates (ein Katalog, der Richtlinien durchsetzt, Tabellenwartung, Change Data Capture, eine lesende Abfrageschicht, OpenLineage); das Dataspace Protocol |

Jede Crate ist auf crates.io veröffentlicht und ohne den Rest nützlich: Ein
Gerätehersteller kann `eebus` in eine Wärmepumpe einbauen, ohne `mako` zu betreiben.
Vollständige Liste: der [Katalog](@/docs/catalogue.de.md).

## Wer gehört zum Stack? {#wer-gehort-zum-stack}

Die Mitgliedschaft ist die von Hand gepflegte Liste in `stack.toml` im Dach-Repository.

- Eine Crate gehört dazu, weil sie dem Mehrspartenunternehmen dient, nicht weil eine
  Plattform von ihr abhängt.
- Jede Crate ist ein eigenständiges Produkt.
- Die Plattformen sind Referenzimplementierungen. Sie können ihre Dienste so betreiben,
  eigene Dienste auf denselben Crates bauen (Plattformen veröffentlichen dafür Crates
  `-events` und `-service`) oder eine Plattform durch ein System ersetzen, das dieselben
  [Contracts](@/docs/contracts.de.md) spricht.

## Was ist er nicht? {#was-er-nicht-ist}

- **Kein Monorepo.** Jedes Mitglied hat eigenes Repository, eigene Releases und eigene
  Dokumentation. Das Dach-Repository enthält die Karte, nicht den Code.
- **Nicht fertig.** Jedes Mitglied ist vor 1.0. Die [Roadmap](@/docs/roadmap.de.md) und
  der Abschnitt zum Stand jedes Mitglieds sagen, was erprobt ist.
- **Nicht verbunden** mit einem Normungsgremium, Regulierer oder Hersteller. Standards
  werden aus ihren öffentlichen oder gekauften Spezifikationen umgesetzt.

## Wie es weitergeht

- [Warum Versorger einen neuen Stack brauchen](@/docs/background.de.md)
- [Plattformen](@/docs/platforms.de.md) und der [Katalog](@/docs/catalogue.de.md)
- [Architektur](@/docs/architecture.de.md)
- [Erste Schritte](@/docs/getting-started.de.md)
