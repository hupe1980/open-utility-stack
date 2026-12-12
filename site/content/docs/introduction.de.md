+++
title = "Einführung"
description = "Was Open Utility Stack ist: Open-Source-Software für Stadtwerke, aus vierzehn Plattformen und eigenständigen Rust-Crates, und wer zum Stack gehört."
weight = 1
updated = 2026-12-12
[extra]
group = "Start"
+++

## Was ist Open Utility Stack?

Open Utility Stack ist Open-Source-Software für den Betrieb eines
**Mehrspartenunternehmens**. Er besteht aus **vierzehn Plattformen**, gebaut aus
**offenen Rust-Crates für Protokolle und Bibliotheken**, und jede Crate ist für sich
allein nutzbar.

- **Mehrspartenunternehmen:** ein Unternehmen, meist ein Stadtwerk, das zugleich Strom-
  und Gaslieferant, Verteilnetzbetreiber, Messstellenbetreiber, Ladepunktbetreiber und
  oft auch Glasfaseranbieter ist.
- **Plattform:** eine auslieferbare Gruppe von Diensten für eine Marktrolle oder eine
  spartenübergreifende Funktion.
- **Crate:** ein auf crates.io veröffentlichtes Rust-Paket. Protokoll-Crates setzen je
  einen Standard um; Bibliotheks-Crates enthalten Fachregeln wie exakte Mengen oder
  Rechnungsarithmetik.

## Die vierzehn Plattformen

| Plattform | Bereich | Leistet | Ersetzt |
|---|---|---|---|
| **mako** | Energie | Marktkommunikation und Abrechnung für Strom und Gas: EDIFACT über AS4, GPKE, WiM, GeLi Gas, MaBiS, Redispatch 2.0, Netz-, EEG- und Lieferantenabrechnung, ein Hauptbuch und ein Kundenportal | Die Marktkommunikationsmodule eines Backoffice oder das ganze Backoffice |
| **imsys** | Energie | Smart-Meter-Gateway-Administration (GWA) nach BSI TR-03109-1 | Ein lizenziertes GWA-System |
| **ems** | Energie | Energiemanagement für Haushalte (hemsd), Gebäude (bemsd) und Industriestandorte, mit Steuerung nach § 14a, dynamischen Tarifen, PV, Batteriespeicher, Wärmepumpe und E-Auto | Geschlossene HEMS-Boxen und Insellösungen der Gebäudeleittechnik |
| **fms** | Energie | Flexibilitätsmanagement für Verteilnetzbetreiber: Last von Niederspannungsabgängen schätzen, Grenzen nach § 14a berechnen und jede Entscheidung als Nachweis festhalten | Tabellenkalkulationen und herstellerspezifische Steuerbox-Portale |
| **flexpool** | Energie | Virtuelles Kraftwerk: Standorte bündeln für Day-Ahead, Intraday, Regelenergie (aFRR/mFRR) und Redispatch | Geschlossene Aggregator-Plattformen |
| **quartier** | Energie | Das vermietete Gebäude: die Betriebskostenabrechnung bis zum Beleg hergeleitet, ein Mieterportal, PV vom Dach geteilt unter den Mietern (§ 42b, Mieterstrom) | Tabellenkalkulationen, Abrechnungsmodule von Hausverwaltungssoftware, separate Mieter-Apps |
| **gridplan** | Energie | Niederspannungsnetzplanung: bis zu welchem Jahr das Netz einer Straße hält, wenn Wärmepumpen, E-Autos und Solaranlagen kommen, was zuerst reißt und welche Maßnahme am günstigsten dauerhaft hilft; Hunderte möglicher Zukünfte, jede als unsymmetrische Lastflussrechnung | Planungsstudien in Tabellen und einmalige Lastannahmen |
| **emob** | Elektromobilität | Backoffice für Ladepunktbetreiber (CPO) und Fahrstromanbieter (eMSP): Ladestationen, Ladekarten, Tarife, eichrechtskonforme Abrechnung, Roaming, AFIR-Konformität | Ein pro Ladepunkt lizenziertes CSMS |
| **telco** | Telekommunikation | Abrechnung für Glasfaser und Telekommunikation: Verträge, Tarife, Nutzung, versiegelte Rechnungen, Anbieterwechsel | Reine Telko-Abrechnungssysteme |
| **esales** | Spartenübergreifend | Vertrieb für jede Produktlinie: Tarifvergleich gegen die Grundversorgung, signierte nachrechenbare Angebote, Abschluss, ein CRM für Vertriebler, rechtskonforme Anrufe, Partnerprovision und SEPA-Auszahlung | Vertriebs- und Provisionswerkzeuge, die an das Abrechnungssystem angeflanscht sind |
| **fieldlink** | Spartenübergreifend | Beauftragte Außendienstarbeit (Zählerwechsel, Glasfaserreparatur, Inbetriebnahme, Prüfung): wer den Auftrag ausführen darf, ob der Einsatz vollständig ist, was geschuldet wird, und eine signierte Akte je Auftrag | E-Mail, Tabellenkalkulationen und das eigene Portal des Dienstleisters |
| **konto** | Spartenübergreifend | Ein Kundenkonto für alle Sparten: Partner, Vertragskonto, Hauptbuch, Zahlungen, Mahnwesen und eine Rechnung, die sich selbst belegt; es rechnet die bewerteten Entgelte der Engines ab und schlägt eine Sperre vor, entscheidet sie aber nie | Ein eigenes Abrechnungs- und Mahnsystem je Sparte |
| **nameplate** | Spartenübergreifend | Der installierte Bestand: welches Gerät wo eingebaut ist, seine Eichfrist und Fälligkeiten, Turnuswechsel und Rollout-Wellen und die Arbeitsaufträge, die sie umsetzen; zuerst Zähler | Geräteverwaltung im ERP, Tabellen mit Zählerlosen |
| **trasse** | Spartenübergreifend | Das Netz im Boden, zuerst Strom und Glasfaser: wo es liegt, womit es verbunden ist und woher man das weiß; als Erstes prüft es den Netzplan eines geförderten Glasfaserausbaus, bis zu der Frage, welcher Haushalt einen Weg zum PoP hat | Netzdokumentations-GIS und Planprüfung von Hand |

Einzelheiten je Plattform stehen unter [Plattformen](@/docs/platforms.de.md).

## Was die Crates abdecken

Die Plattformen sind aus Crates gebaut, gruppiert in Schichten:

| Schicht | Beispiele |
|---|---|
| Gerät & Gebäude | EEBUS, S2, Matter, KNX, BACnet, OPC UA, Modbus, SunSpec, DLMS/COSEM, SML, M-Bus, CLS |
| Netz & Feld | IEC 61850, IEC 60870-5, OpenADR, CIM/CGMES, Lastfluss; UFTP (experimentell) |
| Laden & Roaming | ISO 15118, OCPP, OCPI, OICP, OCMF, DATEX II |
| Marktkommunikation | EDIFACT, AS2/AS4, BO4E |
| Telekommunikationsschnittstellen | WBCI, S/PRI, TM Forum, Mediation |
| Größen | Messgrößen, Heiß-/Kaltspeicher für Zählerdaten, Flexibilitätsarithmetik |
| Geld & Hauptbuch | Rechnungsarithmetik, EN 16931, SEPA, ein Hauptbuch mit doppelter Buchführung |
| Sicherheit | Gemeinsame Profile für TLS und Zertifikate |
| Laufzeit | Die Agenten-Laufzeitumgebung agentplane, ein hash-verkettetes Journal mit Failover, Kafka, ein Client für eine Schema-Registry, Zeitreihenspeicher, Raw Ethernet |
| Lakehouse (experimentell) | Ein Iceberg-Katalog, der Zeilen- und Spaltenrichtlinien durchsetzt, Tabellenwartung, Change Data Capture, eine lesende Abfrageschnittstelle mit Metriken und Prüfung von Datenverträgen, OpenLineage |

Jede Crate ist auf crates.io veröffentlicht, auf einer eigenen Website dokumentiert und
ohne den Rest nützlich: Ein Gerätehersteller kann `eebus` in eine Wärmepumpe einbauen,
ohne `mako` zu betreiben. Die vollständige Liste steht im [Katalog](@/docs/catalogue.de.md).

## Wer gehört zum Stack?

Der Stack ist die von Hand gepflegte Liste in der Datei `stack.toml` des
Dach-Repositorys: die vierzehn Plattformen und die Protokoll-, Bibliotheks- und
Laufzeit-Crates.

- Eine Crate gehört dazu, weil sie dem Mehrspartenunternehmen dient, nicht weil eine
  Plattform von ihr abhängt. Manche Crates haben noch keine Plattform als Nutzer.
- Jede Crate ist ein eigenständiges Produkt, nützlich ohne jede Plattform.
- Die Plattformen sind Referenzimplementierungen. Sie können ihre Dienste so betreiben,
  wie sie sind, eigene Dienste auf denselben Crates bauen (jede Plattform veröffentlicht
  dafür ihre Crates `-events` und `-service`) oder eine Plattform durch ein beliebiges
  System ersetzen, das dieselben [Contracts](@/docs/contracts.de.md) spricht.

## Was er nicht ist

- **Kein Monorepo.** Jedes Mitglied hat sein eigenes Repository, seinen eigenen
  Release-Takt und seine eigene Dokumentation. Das Dach-Repository enthält die Karte,
  nicht den Code.
- **Kein fertiges Produkt.** Jedes Mitglied ist vor 1.0. Die [Roadmap](@/docs/roadmap.de.md)
  sagt, was erprobt ist und was nicht, und die Website jedes Mitglieds hat einen
  Abschnitt zum Stand.
- **Nicht verbunden** mit einem Normungsgremium, Regulierer oder Hersteller. Standards
  werden aus ihren öffentlichen oder gekauften Spezifikationen umgesetzt.

## Wie es weitergeht

- [Warum Versorger einen neuen Stack brauchen](@/docs/background.de.md): der Hintergrund.
- [Plattformen](@/docs/platforms.de.md) und der vollständige [Katalog](@/docs/catalogue.de.md).
- [Architektur](@/docs/architecture.de.md): wie die Teile zusammenhängen.
- [Erste Schritte](@/docs/getting-started.de.md): den Workspace einrichten.
