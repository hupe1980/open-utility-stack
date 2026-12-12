+++
title = "Einordnung"
description = "Wie Open Utility Stack neben den Systemen eines Stadtwerks läuft, mit welcher Schnittstelle man beginnt und mit welchen Open-Source-Projekten er arbeitet."
weight = 31
updated = 2026-12-12
[extra]
group = "Direction"
short = "Einordnung"
+++

Open Utility Stack ersetzt nicht die Kernsysteme eines Stadtwerks. Jede Plattform läuft
neben den vorhandenen Systemen und übernimmt eine Schnittstelle, und einzelne Crates
lassen sich nutzen, ohne eine Plattform zu betreiben.

## Wo man beginnt

Drei Schnittstellen eignen sich als erster Schritt:

1. **Marktkommunikation vor dem Backoffice.** Validierung, das AS4-Gateway und die
   Fristen-Engine, aktuell gehalten mit jeder Formatumstellung im April und Oktober.
2. **§ 14a durchgängig.** Eine gesetzliche Pflicht für Netzbetreiber, mit einer offenen
   Kette vom Abgang bis zur Wärmepumpe und einem Nachweis bei jedem Schritt.
3. **Laden für ein Stadtwerk.** Ein Lade-Backend mit eingebautem Eichrecht und AFIR.

Einzelne Crates helfen auch ohne Plattform: Ein Gerätehersteller kann `eebus` einbetten,
ein Abrechnungsteam `edifact` oder `metering` nutzen.

## Mit welchen Open-Source-Projekten arbeitet der Stack?

| Projekt | Was es tut | Beziehung |
|---|---|---|
| **LF-Energy**-Projekte wie PowSyBl, Power Grid Model, OpenSTEF, SEAPATH und CoMPAS | Netzanalyse, Lastfluss, Prognose, Virtualisierung von Umspannwerken | **Ergänzung.** Power Grid Model und pandapower dienen als Referenz-Lastflussrechner für die Netz-Crates. |
| **EVerest** | Firmware für Ladestationen (ISO 15118, OCPP auf Stationsseite) | **Ergänzung.** `iso15118` testet dagegen; emob ist ein Backend, mit dem es sprechen kann. |
| **CitrineOS, SteVe** | Open-Source-CSMS | **Dieselbe Rolle** wie das CSMS in emob. |
| **OpenEMS** | Open-Source-Energiemanagement (Java) | **Dieselbe Rolle** wie ems. Das Test-Harness von ems kann es mit § 14a-Grenzen über EEBUS prüfen. |
| **BO4E-Ökosystem** | Offene Geschäftsobjekte für den deutschen Energiemarkt | **Ergänzung.** `rubo4e` implementiert dieselben Schemas in Rust. |
| **libIEC61850, lib60870, Gurux DLMS, open62541, OpenLEADR, Josev, exificient** | Protokollbibliotheken in C, Java und Python | **Referenz-Gegenstellen** für Differenztests. |
