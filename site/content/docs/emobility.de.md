+++
title = "E-Mobilität"
description = "So funktioniert öffentliches Laden in Deutschland: ISO 15118, OCPP, Roaming mit OCPI und OICP, CPO und eMSP, Eichrecht mit OCMF, AFIR und Laden im Energiemarkt."
weight = 13
updated = 2026-12-15
[extra]
group = "Background"
short = "E-Mobilität"
+++

Ein öffentlicher Ladevorgang verbindet Fahrzeug, Ladestation, Backend des Betreibers,
Roaming-Partner und die Rechnung des Fahrers, jeweils über ein eigenes Protokoll, unter dem
deutschen Mess- und Eichrecht und EU-Regeln. **emob** betreibt das Backend dieser Kette;
Mitglieds-Crates decken die einzelnen Protokolle ab.

## Welche Protokolle verbinden Fahrzeug, Ladestation und Backend?

<figure class="diagram">
<pre>
  EV ──ISO 15118 / DIN 70121──► Ladesäule ─OCPP─► CSMS (CPO) ──OCPI / OICP──► eMSP ──► Fahrer
   │                              │                    │                                │
   │ Plug &amp; Charge-Zertifikate     │ Messwert, signiert │ CDR, Tarif                     │ Rechnung
   └──────────────────────────────┴──── OCMF ──────────┴──── Eichrecht: prüfbare kWh ───┘
</pre>
<figcaption>Vom Fahrzeug zur Ladestation zum Backend zum Roaming-Partner. Jeder Pfeil ist ein Mitglieds-Crate; emob betreibt das Backend.</figcaption>
</figure>

| Verbindung | Protokoll | Mitglied |
|---|---|---|
| Fahrzeug ↔ Ladestation | **ISO 15118-2 / -20** (einschließlich bidirektionalem Laden und Plug & Charge), DIN SPEC 70121 für ältere DC-Ladestationen | `iso15118` |
| Ladestation ↔ Backend | **OCPP** 1.6J, 2.0.1, 2.1 | `ocpp-kit` |
| Signierte Messwerte | **OCMF** (Open Charge Metering Format) | `ocmf` |
| Backend ↔ Roaming-Partner | **OCPI** 2.1.1–2.3.0 (direkt oder über einen Hub), **OICP** 2.3 (Hubject) | `ocpi-kit`, `oicp-kit` |
| Backend ↔ Öffentlichkeit | **DATEX II** (AFIR-Profil für Ladeinfrastruktur) an den Nationalen Zugangspunkt | `datex2` |
| Backend ↔ Haus und Netz | EEBUS, § 14a | `eebus` |
| Rechnung, Zahlung, Buchhaltung | EN 16931, SEPA, Hauptbuch | `en16931`, `sepa`, `doubleentry` |

## Wer ist CPO, eMSP und Roaming-Hub?

- **CPO** (Ladepunktbetreiber): besitzt und betreibt Ladestationen und legt den Preis an der
  Ladestation fest.
- **eMSP** (Fahrstromanbieter): gibt Ladekarten oder Apps an Fahrer aus und rechnet mit ihnen
  ab, über Roaming auch an Ladestationen anderer Betreiber.
- **Roaming-Hub**: eine Clearingstelle zwischen vielen CPOs und eMSPs (Hubject mit OICP,
  andere mit OCPI).

Viele Stadtwerke sind CPO und eMSP zugleich. **emob** betreibt beide Rollen in einem System:
CSMS, eMSP, Tarif-Engine, Roaming, Abrechnung, einen Arbeitsplatz für Sachbearbeiter
(„Heute“) und ein Fahrerportal.

## Wie macht das Eichrecht Kilowattstunden prüfbar?

Das Mess- und Eichrecht (MessEG/MessEV) verlangt, dass Fahrer die Energie, die sie bezahlen,
selbst prüfen können. Ladestationen signieren ihre Zählerstände, und der Fahrer prüft die
Signatur mit dem öffentlichen Schlüssel, meist in der Transparenzsoftware von S.A.F.E.
**ocmf** liest und prüft diese signierten Datensätze, ohne die signierten Bytes neu zu
serialisieren, für alle sieben Signaturkurven des Formats. emob zeigt den Zählerschlüssel und
die Prüfung auf jedem Beleg.

## Welche Regeln gelten für das Laden? AFIR und deutsches Recht

| Regel | Was sie verlangt | Im Stack |
|---|---|---|
| **AFIR** (EU-Verordnung über den Aufbau der Infrastruktur für alternative Kraftstoffe) | Ad-hoc-Zahlung per Karte an neuen Schnellladestationen, Preistransparenz, statische und dynamische Daten über einen Nationalen Zugangspunkt veröffentlicht | Regeln in `emob`; DATEX-II-Feed über `datex2` |
| **Ladesäulenverordnung (LSV)** | Technische und Zahlungsanforderungen an öffentliche Ladestationen | Regeln in `emob` |
| **PAngV** | Preisangabe: Der kWh-Preis muss vor dem Laden klar sein | Tarife in `emob` |
| **THG-Quote** | Handel mit Treibhausgasminderungsquoten für geladene Energie | THG-Modul in `emob` |
| **NIS2** | Sicherheitspflichten für größere Betreiber | Betrieb in `emob` |
| **§ 14a EnWG** | Private Wallboxen und Wallboxen in Depots als steuerbare Verbrauchseinrichtungen | `ems`, `eebus`, `ocpp-kit` |

## Wie wird Laden im Energiemarkt bilanziert?

Die an einer öffentlichen Ladestation abgegebene Energie muss im Bilanzkreis eines
Lieferanten bilanziert werden, Viertelstunde für Viertelstunde. Die Regeln der BNetzA zu
*NZR-EMob* erlauben es Fahrern, ihren eigenen Lieferanten an eine öffentliche Ladestation
mitzubringen („Modell 2“); die Ladepunkte werden dabei in einem virtuellen
Bilanzierungsgebiet gebündelt. emob teilt jeden Ladevorgang in Viertelstunden-Slots mit ihrer
Messherkunft auf; `mako-emob` übernimmt die Marktnachrichten. Bidirektionales Laden (V2G)
ergänzt dieselbe Kette um Einspeisung.

## Warum exakte Dezimalzahlen für Preise und Energie?

Ladetarife kombinieren Energie, Zeit, Parken und Pauschalen, und Rundungsfehler summieren sich
über Ladevorgänge und Roaming-Partner. `emob` führt Geld und Energie als exakte Dezimalzahlen,
nie als binäre Gleitkommazahlen, und seine Viertelstundenaufteilung erhält die Energie exakt;
`ocpi-kit` bewertet Tarife in exakten Dezimalzahlen.
