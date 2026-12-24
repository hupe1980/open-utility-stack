+++
title = "Netz, Messwesen und Flexibilität"
description = "Wie deutsche Netze gemessen und gesteuert werden: Smart-Meter-Gateways, § 14a EnWG für Wärmepumpen und Wallboxen, IEC 61850 und 104 und Flexibilitätsmärkte."
weight = 12
updated = 2026-12-24
[extra]
group = "Background"
short = "Netz & Flexibilität"
+++

Deutsche Verteilnetze werden von Smart-Meter-Gateways gemessen und nach § 14a EnWG
gesteuert: Der Netzbetreiber darf Wärmepumpen und Wallboxen begrenzen, wenn ein Kabel an seine
Grenze kommt; Flexibilitätsmärkte vergüten verschobene Last. Die Plattformen **imsys**,
**ems**, **fms** und **flexpool** decken diese Kette ab.

## Warum braucht das Niederspannungsnetz Steuerung?

Wallboxen, Wärmepumpen und PV-Dachanlagen können das Kabel einer Straße über seine Grenze
bringen, und jedes Kabel neu zu verlegen dauert Jahrzehnte. Netzbetreiber **messen** deshalb
das Netz und **reduzieren** flexible Geräte **kurz**, wenn ein Kabel an seine Grenze kommt.
`gridplan` zeigt Straße für Straße, in welchem Jahr eine Grenze reißt und welche Maßnahme hält.

## Wie funktioniert ein Smart-Meter-Gateway (iMSys)?

Das BSI (Bundesamt für Sicherheit in der Informationstechnik) spezifiziert das intelligente
Messsystem:

<figure class="diagram">
<pre>
  ┌───────────────── Haus ─────────────────┐            ┌──────────── draußen ───────────┐
  │                                        │            │                                │
  │  Zähler ──LMN──┐                       │    WAN     │  Gateway administrator (GWA)   │  ← imsys
  │  (DLMS, SML,   │   ┌───────────────┐   │ ═════════► │  external market participants  │
  │   wM-Bus)      └──►│ Smart-Meter-  │   │   TLS,     │  (MSB, NB, LF, ESA)            │
  │                    │ Gateway (SMGW)│   │   BSI PKI  │                                │
  │  CLS devices ─HAN─►│ TR-03109-1    │   │            │  CLS backend (e.g. DSO)        │  ← cls-eedi
  │  (control box,     └───────────────┘   │            │                                │
  │   HEMS, wallbox)                       │            │                                │
  └────────────────────────────────────────┘            └────────────────────────────────┘
</pre>
<figcaption>Das intelligente Messsystem (iMSys): Zähler im LMN, steuerbare Geräte im HAN, das Smart-Meter-Gateway und ein Administrator auf der WAN-Seite.</figcaption>
</figure>

- Das **Smart-Meter-Gateway** (SMGW) sammelt Messdaten im lokalen metrologischen Netz (LMN),
  sendet sie verschlüsselt über das WAN an berechtigte Teilnehmer und stellt einen sicheren
  Kanal zu **steuerbaren lokalen Systemen** (CLS) im Heimnetz (HAN) bereit.
- Der **Gateway-Administrator** (GWA) konfiguriert und überwacht Gateways und beauftragt ihre
  Lieferungen, sieht aber nie einen Messwert. **imsys** setzt die GWA-Seite der BSI
  TR-03109-1 v2.0 um, mit Simulatoren für Zähler, Gateway und Empfänger.
- Zähler sprechen mit dem Gateway **DLMS/COSEM** (IEC 62056, `dlms-cosem-kit`), **SML**
  (`sml-kit`) oder drahtgebundenen und **drahtlosen M-Bus** mit OMS (`mbus-kit`).
- Über den CLS-Kanal erreicht ein Netzbetreiber eine **Steuerbox** oder ein HEMS;
  **CLS.EEDI** (`cls-eedi`) und **EEBUS** (`eebus`) übertragen Leistungsgrenzen und Zustände.

Das Messstellenbetriebsgesetz (MsbG) legt Rollout-Pflichten und Preisobergrenzen fest.

## Was bedeutet § 14a EnWG für Wärmepumpen und Wallboxen?

Nach der BNetzA-Festlegung BK6-22-300 sind seit 1. Januar 2024 neue Wärmepumpen,
nicht öffentliche Ladepunkte (Wallboxen), Klimaanlagen und Batteriespeicher über 4,2 kW
*steuerbare Verbrauchseinrichtungen*. Droht eine Überlastung des Netzes, darf der
Netzbetreiber ihren Netzbezug auf eine garantierte Mindestleistung senken (4,2 kW je Gerät,
skaliert bei mehreren Geräten). Im Gegenzug zahlt der Kunde reduzierte Netzentgelte, und der
Anschluss darf nicht wegen fehlender Netzkapazität abgelehnt werden.

| Modul | Was der Kunde erhält |
|---|---|
| Modul 1 | Eine pauschale Reduzierung der Netzentgelte |
| Modul 2 | Eine prozentuale Reduzierung des Arbeitspreises im Netzentgelt (erfordert einen separaten Zähler) |
| Modul 3 | Zeitvariable Netzentgelte (seit 2025, in Kombination mit Modul 1) |

### Der Steuerungsweg vom Netz zum Gerät

1. **fms** schätzt die Auslastung eines Niederspannungsabgangs aus dem Netzmodell
   (CIM/CGMES über `cim-kit`), IEC-104-Messwerten und bekannten Geräten. Es fragt zuerst den
   Flexibilitätsmarkt (UFTP), legt nur bei Bedarf eine Grenze fest und hält fest, warum.
2. Die Grenze geht an den Messstellenbetreiber, der sie über den CLS-Kanal des Gateways an
   die Steuerbox weitergibt (**cls-eedi**, **eebus**), oder über **OpenADR**.
3. Im Gebäude empfängt **ems** (hemsd/bemsd) die Grenze, zum Beispiel über den
   **EEBUS**-Anwendungsfall *LPC* (Limitation of Power Consumption), und verteilt sie auf
   Wärmepumpe, Wallbox (**OCPP** über `ocpp-kit`) und Batteriespeicher, unter
   Berücksichtigung von Komfort und Tarif des Kunden.
4. Der Zähler zeigt, was tatsächlich geschah, und der Nachweis wird aufbewahrt.

## Welche Protokolle sprechen Umspannwerke und Fernwirktechnik?

| Protokoll | Wo | Mitglied |
|---|---|---|
| **IEC 61850** | Stationsautomatisierung: GOOSE für schnelle Schutzsignale, Sampled Values für digitalisierten Strom und Spannung, MMS für Client/Server-Zugriff, SCL für die Konfiguration | `iec61850-kit` |
| **IEC 60870-5-101/104** | Fernwirken zwischen Leitstellen und Stationen; das vorherrschende SCADA-Protokoll in Europa | `iec60870` |
| **IEC 61968/61970 CIM, CGMES** | Das Netzmodell: Topologie, Betriebsmittel und Parameter, ausgetauscht zwischen Netzbetreibern | `cim-kit` |
| **IEC 62351** | Sicherheit für die Protokolle oben: TLS für IEC 104 (Teil 3), Schutz vor GOOSE-Wiedereinspielung (Teil 6) | `iec60870`, `iec61850-kit` |

## Wo bringt verschobene Last Geld?

| Markt | Was er vergütet |
|---|---|
| **Großhandel** | Day-Ahead- und Intraday-Handel an der Strombörse, in Viertelstundenprodukten |
| **Regelenergie** | Reserven (FCR, aFRR, mFRR), die die ÜNB beschaffen, um 50 Hz zu halten; Anlagen müssen *präqualifiziert* sein |
| **Lokale Flexibilität** | Netzbetreiber kaufen Flexibilität hinter einem Engpass, über UFTP (`uftp`) |
| **Redispatch 2.0** | Netzbetreiber weisen Anlagen an, hoch- oder herunterzufahren, um Engpässe zu entlasten, und entschädigen sie |
| **Dynamische Tarife** | Seit 2025 müssen Lieferanten Tarife anbieten, die dem Börsenpreis folgen, damit Speicher oder Auto laden, wenn Strom günstig ist |

**flexpool** bündelt Batterien, Haushalte und Depots, plant Day-Ahead- und Intraday-Auktionen,
bietet FCR- und aFRR-Leistung an und beantwortet UFTP-Anfragen, gegen eine Markt-Sandbox.
**OpenADR 3** (`openadr`) und **S2** (`s2-kit`, EN 50491-12-2) übertragen Preis- und
Flexibilitätssignale an Geräte.

## Welche Protokolle sprechen Gebäude?

`ems` spricht **KNX** (`knx`) und **BACnet** (`bacnet-kit`) in Gebäuden, **OPC UA**
(`opcua-kit`) an Industriestandorten, **SunSpec** über Modbus (`sunspec-kit`, `modbus-kit`) mit
Wechselrichtern und **Matter** (`matter-kit`) mit Smart-Home-Geräten.
