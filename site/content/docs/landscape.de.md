+++
title = "Wo Open Utility Stack sich einordnet"
description = "Wie Open Utility Stack neben den Systemen eines Stadtwerks läuft, wo man beginnt und mit welchen Open-Source-Projekten er testet und arbeitet."
weight = 31
updated = 2026-12-15
[extra]
group = "Direction"
short = "Einordnung"
+++

Open Utility Stack läuft neben den Kernsystemen eines Stadtwerks, statt sie zu ersetzen:
Jede Plattform übernimmt eine Schnittstelle, und einzelne Crates funktionieren ohne jede
Plattform.

## Wo man beginnt

Drei Schnittstellen eignen sich als erster Schritt:

1. **Marktkommunikation vor dem Backoffice.** Validierung, das AS4-Gateway und die
   Fristen-Engine, aktuell gehalten mit jeder Formatumstellung im April und Oktober.
2. **§ 14a durchgängig.** Eine gesetzliche Pflicht für Netzbetreiber, mit einer offenen
   Kette vom Abgang bis zur Wärmepumpe und einem Nachweis bei jedem Schritt.
3. **Laden für ein Stadtwerk.** Ein Lade-Backoffice mit eingebautem Eichrecht und AFIR.

Ohne Plattform kann ein Gerätehersteller `eebus` einbetten und ein Abrechnungsteam
`edifact` oder `metering` nutzen.

## Mit welchen Open-Source-Projekten arbeitet der Stack?

| Projekt | Was es tut | Beziehung |
|---|---|---|
| **Power Grid Model, pandapower** | Lastfluss | `gridflow` liest ihre Eingabedateien und wird gegen sie getestet; `pipegrid` liest pandapipes-Netze. |
| **PowSyBl** | Netzanalyse | Die Ausgabe von `cim-kit` wird damit geprüft. |
| **EVerest, Josev, exificient** | Ladestations-Firmware, ISO-15118-Stacks, EXI-Codec | `iso15118` testet gegen sie, auch gegen die Station von EVerest mit Plug & Charge. |
| **OpenEMS und andere HEMS** | Energiemanagement im Haushalt | `emstest` (aus ems) testet jedes HEMS mit § 14a-Grenzen über EEBUS und SunSpec-Geräten über Modbus. |
| **BO4E** | Offene Geschäftsobjekte für den deutschen Energiemarkt | `rubo4e` wird aus den JSON-Schemas des Projekts erzeugt. |
| **libIEC61850, lib60870, Gurux DLMS, OpenLEADR, chip-tool, rs-matter** | Protokollbibliotheken und Werkzeuge | Referenz-Gegenstellen für Differenz- und Interoperabilitätstests. |
