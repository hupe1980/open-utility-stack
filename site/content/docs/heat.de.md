+++
title = "Wärme und Wasser"
description = "Wie Fernwärme und Wasser im Stadtwerk funktionieren: Preisklauseln nach AVBFernwärmeV, FFVAV, Wärmeplanungsgesetz, CO2-Kosten und was der Stack abdeckt."
weight = 15
updated = 2026-12-15
[extra]
group = "Background"
short = "Wärme & Wasser"
+++

Viele Stadtwerke liefern neben Strom und Gas auch **Fernwärme** und **Trinkwasser**. Beides
sind örtliche Monopole mit eigenem Recht und eigener Rechnung. Im Stack rechnet `mako` Wärme
und Wasser in derselben Engine ab wie Strom und Gas, `pipegrid` berechnet Wärmenetze, und
`metering` liefert die Größen für die Heizkostenverteilung im Mietshaus.

## Was unterscheidet Fernwärme von Strom und Gas?

Fernwärme kennt keine Marktkommunikation und keinen Lieferantenwechsel. Der Netzbetreiber
ist meist zugleich der Lieferant, Vertrag, Zähler und Rechnung liegen also bei einem
Unternehmen. Geregelt wird sie vor allem über die Versorgungsbedingungen
(**AVBFernwärmeV**), die Regeln für Messung und Abrechnung (**FFVAV**) und das
Wärmeplanungsgesetz (**WPG**), nicht über Entflechtung und Festlegungen der BNetzA.

Bis zum **31. Dezember 2026** müssen Wärmezähler fernablesbar sein (§ 3 FFVAV); ab 2027
erhalten Kunden monatlich eine Verbrauchsinformation. Der
[regulatorische Kalender](@/docs/roadmap.de.md) nennt solche Termine mit den betroffenen
Mitgliedern.

## Was muss eine Preisänderungsklausel für Fernwärme enthalten?

Nach § 24 Abs. 4 AVBFernwärmeV muss eine Preisänderungsklausel sowohl die **Kosten der
Erzeugung und Bereitstellung der Wärme** (Kostenelement) als auch die **Verhältnisse auf dem
Wärmemarkt** (Marktelement) angemessen berücksichtigen. Der Versorger muss die maßgeblichen
Faktoren klar und vollständig angeben. Eine typische Arbeitspreisklausel hat die Form
`AP = AP0 × (a + b·K/K0 + c·M/M0)`, mit einem Kostenindex K, einem Marktindex M und
Gewichten, die zusammen eins ergeben.

**Im Stack:** `mako` rechnet einen Wärme-Arbeitspreis ab, der an einen Index gebunden ist.
Die Rechnungszeile nennt die Formel mit ihren Werten. Fehlt der Indexwert, wird das gemeldet
und nie stillschweigend durch einen festen Preis ersetzt. Klauseln mit mehreren gewichteten
Indizes wie in der Form oben sind nicht abgebildet.

## Was steht auf einer Fernwärmerechnung?

Eine Wärmerechnung in `mako` kann einen monatlichen Grundpreis, einen Leistungspreis je kW
(jährlich oder monatlich) und einen Arbeitspreis je kWh enthalten. Neben diesen Preisen
zeigt sie:

- **CO₂-Kosten.** Nach dem Kohlendioxidkostenaufteilungsgesetz (**CO2KostAufG**) gibt der
  Wärmelieferant die CO₂-Kosten an, die er für die gelieferte Wärme getragen hat. Ein
  vollständig erneuerbares Netz gibt null an.
- **Erneuerbarer Anteil.** Die Rechnung nennt den Anteil erneuerbarer Energien an der
  gelieferten Wärme.
- **Umsatzsteuer nach Zeitraum.** Fernwärme trägt 19 % Umsatzsteuer. Der befristete Satz von
  7 % (1. Oktober 2022 bis 31. März 2024) gilt nach Lieferzeitraum, und ein
  Abrechnungszeitraum über einen Satzwechsel wird zur Aufteilung gemeldet.

Jede Rechnung entsteht auch als E-Rechnung nach EN 16931.

## Was verlangt das Wärmeplanungsgesetz von Wärmenetzen?

Das Wärmeplanungsgesetz (WPG) verlangt, dass Wärmenetze **bis 2030 mindestens 30 % ihrer
Wärme aus erneuerbaren Energien oder unvermeidbarer Abwärme** beziehen und **bis 2040 80 %**
(§ 29 WPG). Für bestehende Netze müssen Betreiber außerdem einen Plan für diese
Transformation aufstellen (§ 32 WPG). Die Planung beginnt beim Netz selbst: welche
Vorlauftemperatur jeder Abnehmer noch braucht und wo Druck und Temperatur nicht reichen.

**Im Stack:** `pipegrid` berechnet die stationäre Strömung in Fernwärme- und Gasnetzen,
strahlen- oder maschenförmig: Drücke, Massenströme, Temperaturen und Wärmeverluste. Es
rechnet ein Jahr in Stunden in einem Aufruf, liest Netze aus pandapipes und läuft aus Rust
und Python. Für jede Stunde findet es die niedrigste Vorlauftemperatur, bei der jeder Abnehmer
noch versorgt ist, und den Abnehmer, der sie bestimmt; für einen gefahrenen Fahrplan nennt es
die Stunden und Abnehmer mit den kleinsten Temperatur- und Druckreserven.

## Wie werden Heizkosten im Mietshaus verteilt?

In einem Gebäude mit Zentralheizung verteilt die Heizkostenverordnung (**HeizkostenV**) die
Kosten für Heizung und Warmwasser auf die Mieter. Zwischen 50 und 70 % richten sich nach dem
gemessenen Verbrauch, der Rest nach Wohnfläche oder umbautem Raum. Mieter mit fernablesbaren
Zählern erhalten monatlich eine Verbrauchsinformation.

**Im Stack:** `metering` berechnet den exakten Anteil jedes Nutzers an einem Kostenblock für
Heizung oder Warmwasser, die Wärme für zentrales Warmwasser, die monatliche
Verbrauchsinformation und ob eine Schätzung zulässig ist. Jede Funktion nennt ihre Vorschrift.

## Wie wird Trinkwasser abgerechnet?

Die Wasserversorgung folgt eigenen Versorgungsbedingungen (**AVBWasserV**). Trinkwasser trägt
den ermäßigten Umsatzsteuersatz von 7 %. Abwasser ist oft eine öffentlich-rechtliche Gebühr
der Gemeinde, gesplittet in eine Gebühr für Schmutzwasser (Frischwasser abzüglich Absetzungen)
und eine für Niederschlagswasser (nach versiegelter Fläche).

**Im Stack:** `mako` rechnet Wasser als eigene Sparte ab: Frischwasser, gemessene Absetzungen
wie ein Gartenwasserzähler und die gesplittete Abwassergebühr. Eine öffentlich-rechtliche
Gebühr bleibt auf der Rechnung von der steuerpflichtigen Lieferung getrennt.

## Wohin gehören Wärmepumpen?

Eine Wärmepumpe wird als Stromkunde abgerechnet und gesteuert: § 14a EnWG erlaubt dem
Netzbetreiber, sie gegen reduzierte Netzentgelte zu begrenzen. Die Steuerkette beschreibt
[Netz, Messwesen und Flexibilität](@/docs/grid-flexibility.de.md), den Haushalt dahinter `ems`.

## Was deckt der Stack nicht ab?

- Den Betrieb eines Wärmenetzes: Einsatzplanung der Erzeuger und Regelung der
  Vorlauftemperatur.
- Preisänderungsklauseln mit mehreren gewichteten Indizes.
- Die monatliche Verbrauchsinformation für Fernwärmekunden nach FFVAV aus den Zählerdaten des
  Versorgers.
