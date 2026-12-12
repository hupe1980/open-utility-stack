+++
title = "Netz, Messwesen und Flexibilität"
description = "Wie deutsche Netze gemessen und gesteuert werden: Smart-Meter-Gateways, § 14a EnWG für Wärmepumpen und Wallboxen, IEC 61850 und 104 und Flexibilitätsmärkte."
weight = 12
updated = 2026-12-12
[extra]
group = "Background"
short = "Netz & Flexibilität"
+++

Deutsche Verteilnetze werden von passiven Kabeln zu beobachteten und gesteuerten Netzen.
Smart-Meter-Gateways messen, § 14a EnWG erlaubt Netzbetreibern, flexible Geräte zu begrenzen,
wenn ein Kabel an seine Grenze kommt, und Flexibilitätsmärkte vergüten verschobene Last. Diese
Seite erklärt diesen Hintergrund für die Plattformen **imsys**, **ems**, **fms** und
**flexpool**.

## Warum das Niederspannungsnetz Steuerung braucht

Niederspannungsnetze wurden für planbare Haushaltslast gebaut: Eine Straße mit zwanzig
Häusern erreichte vielleicht 40 kW Spitzenlast. Zehn Wallboxen mit 11 kW und zehn Wärmepumpen
können dasselbe Kabel deutlich über 100 kW bringen, wenn sie gleichzeitig laufen, und
PV-Dachanlagen kehren mittags den Lastfluss um. Jedes Kabel neu zu verlegen dauert
Jahrzehnte. Die schnellere Antwort ist, zu **messen**, was im Netz geschieht, und flexible
Geräte **kurz zu reduzieren**, wenn ein Kabel nahe an seiner Grenze ist.

## Wie ein Smart-Meter-Gateway funktioniert (iMSys)

Das intelligente Messsystem in Deutschland ist vom BSI (Bundesamt für Sicherheit in der
Informationstechnik) spezifiziert:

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
- Der **Gateway-Administrator** (GWA) konfiguriert Gateways, verwaltet Zertifikate und
  Tarifprofile und überwacht den Betrieb. **imsys** setzt die GWA-Seite der BSI
  TR-03109-1 v2.0 um, mit Simulatoren für Gateway und Zähler.
- Zähler sprechen mit dem Gateway **DLMS/COSEM** (IEC 62056, `dlms-cosem-kit`), **SML**
  (`sml-kit`) oder drahtgebundenen und **drahtlosen M-Bus** mit OMS (`mbus-kit`).
- Über den CLS-Kanal erreicht ein Netzbetreiber eine **Steuerbox** oder ein HEMS;
  **CLS.EEDI** (`cls-eedi`) und **EEBUS** (`eebus`) übertragen Leistungsgrenzen und Zustände.

Das Messstellenbetriebsgesetz (MsbG) legt Rollout-Pflichten und Preisobergrenzen für
Messstellenbetreiber fest.

## Was § 14a EnWG für Wärmepumpen und Wallboxen bedeutet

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
   (CIM/CGMES über `cim-kit`), Messwerten und bekannten Geräten, legt eine Grenze fest und
   hält fest, warum.
2. Die Grenze erreicht das Gerät über den CLS-Kanal des Gateways (**imsys**, **cls-eedi**)
   oder über **OpenADR** bzw. **IEC 60870-5-104**, wo der Netzbetreiber diese nutzt.
3. Im Gebäude empfängt **ems** (hemsd/bemsd) die Grenze, zum Beispiel über den
   **EEBUS**-Anwendungsfall *LPC* (Limitation of Power Consumption), und verteilt sie auf
   Wärmepumpe, Wallbox (**OCPP** über `ocpp-kit`) und Batteriespeicher, unter
   Berücksichtigung von Komfort und Tarif des Kunden.
4. Der Zähler zeigt, was tatsächlich geschah, und der Nachweis wird aufbewahrt.

## Protokolle für Umspannwerke und Fernwirktechnik

Oberhalb des Niederspannungsnetzes betreiben Netzbetreiber Umspannwerke und Leitstellen mit
eigenen Protokollen:

| Protokoll | Wo | Mitglied |
|---|---|---|
| **IEC 61850** | Stationsautomatisierung: GOOSE für schnelle Schutzsignale, Sampled Values für digitalisierten Strom und Spannung, MMS für Client/Server-Zugriff, SCL für die Konfiguration | `iec61850-kit` |
| **IEC 60870-5-101/104** | Fernwirken zwischen Leitstellen und Stationen; das vorherrschende SCADA-Protokoll in Europa | `iec60870` |
| **IEC 61968/61970 CIM, CGMES** | Das Netzmodell: Topologie, Betriebsmittel und Parameter, ausgetauscht zwischen Netzbetreibern | `cim-kit` |
| **IEC 62351** | Sicherheit für die Protokolle oben | `utility-pki` (Profile für TLS und Zertifikate) |

## Flexibilitätsmärkte: wo verschobene Last Geld bringt

| Markt | Was er vergütet |
|---|---|
| **Großhandel** | Day-Ahead- und Intraday-Handel an der Strombörse, in Viertelstundenprodukten |
| **Regelenergie** | Sekundär- und Minutenreserve (aFRR, mFRR), die die ÜNB beschaffen, um 50 Hz zu halten; Anlagen müssen *präqualifiziert* sein |
| **Redispatch 2.0** | Netzbetreiber weisen Anlagen an, hoch- oder herunterzufahren, um Engpässe zu entlasten, und entschädigen sie |
| **Dynamische Tarife** | Seit 2025 müssen Lieferanten Tarife anbieten, die dem Börsenpreis folgen, damit Speicher oder Auto laden, wenn Strom günstig ist |

**flexpool** ist ein virtuelles Kraftwerk: Es bündelt von `ems` betriebene Standorte und
größere Anlagen (über IEC 104 und SunSpec/Modbus), prognostiziert Preise und bietet an diesen
Märkten, zuerst in einer Markt-Sandbox nachgespielt. **OpenADR 3** (`openadr`) und **S2**
(`s2-kit`, EN 50491-12-2) sind offene Protokolle, um Preis- und Flexibilitätssignale ohne
Herstellerbindung an Geräte zu senden.

## Protokolle der Gebäudeautomation

Ein Energiemanager für große Gebäude und Industriestandorte muss deren Gebäudeautomation
sprechen. bemsd in `ems` nutzt **KNX** (`knx`), **BACnet** (`bacnet-kit`) und **OPC UA**
(`opcua-kit`), und **Matter** (`matter-kit`) für Smart-Home-Geräte.
