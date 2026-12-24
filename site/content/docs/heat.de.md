+++
title = "Wärme und Wasser"
description = "Wie Fernwärme und Wasser im Stadtwerk funktionieren: Preisklauseln nach AVBFernwärmeV, FFVAV, Wärmeplanungsgesetz, CO2-Kosten und was der Stack abdeckt."
weight = 15
updated = 2026-12-24
[extra]
group = "Background"
short = "Wärme & Wasser"
+++

**Fernwärme** und **Trinkwasser** sind örtliche Monopole mit eigenem Recht und eigener
Rechnung. Im Stack rechnet `mako` beides in derselben Engine ab wie Strom und Gas, `pipegrid`
berechnet Wärmenetze, und `metering` verteilt Heizkosten im Mietshaus.

## Was unterscheidet Fernwärme von Strom und Gas?

Fernwärme kennt keine Marktkommunikation und keinen Lieferantenwechsel: Der Netzbetreiber
ist meist zugleich der Lieferant, Vertrag, Zähler und Rechnung liegen bei einem Unternehmen.
Geregelt wird sie über die Versorgungsbedingungen
(**AVBFernwärmeV**), die Regeln für Messung und Abrechnung (**FFVAV**) und das
Wärmeplanungsgesetz (**WPG**), nicht über Entflechtung und Festlegungen der BNetzA.

Bis zum **31. Dezember 2026** müssen Wärmezähler fernablesbar sein (§ 3 FFVAV); ab 2027
erhalten Kunden monatlich eine Verbrauchsinformation. Der
[regulatorische Kalender](@/docs/roadmap.de.md) nennt solche Termine.

## Was muss eine Preisänderungsklausel für Fernwärme enthalten?

Nach § 24 Abs. 4 AVBFernwärmeV muss eine Preisänderungsklausel sowohl die **Kosten der
Erzeugung und Bereitstellung der Wärme** (Kostenelement) als auch die **Verhältnisse auf dem
Wärmemarkt** (Marktelement) angemessen berücksichtigen, mit klar und vollständig angegebenen
Faktoren. Eine typische Arbeitspreisklausel hat die Form
`AP = AP0 × (a + b·K/K0 + c·M/M0)`, mit einem Kostenindex K, einem Marktindex M und
Gewichten, die zusammen eins ergeben.

**Im Stack:** `mako` rechnet eine Preisänderungsklausel mit einem oder mehreren gewichteten
Kosten- und Marktindizes, Anpassungsterminen und Indexverzug ab und nennt jeden Schritt mit
seinen Werten in der Rechnungszeile. Eine Klausel ohne Kosten- oder Marktelement wird
abgelehnt; fehlt ein Indexwert, wird die Rechnung abgelehnt, nie ein fester Preis eingesetzt.

## Was steht auf einer Fernwärmerechnung?

Eine Wärmerechnung in `mako` kann einen monatlichen Grundpreis, einen Leistungspreis je kW
(jährlich oder monatlich) und einen Arbeitspreis je kWh enthalten. Neben diesen Preisen
zeigt sie:

- **CO₂-Kosten**, die für die gelieferte Wärme getragen wurden (**CO2KostAufG**); null bei
  einem vollständig erneuerbaren Netz.
- **Erneuerbarer Anteil** der gelieferten Wärme.
- **Umsatzsteuer nach Zeitraum:** 19 %, für Lieferungen vom 1. Oktober 2022 bis 31. März 2024
  7 %; ein Abrechnungszeitraum über den Wechsel wird zur Aufteilung gemeldet.

Jede Rechnung entsteht auch als E-Rechnung nach EN 16931.

## Was verlangt das Wärmeplanungsgesetz von Wärmenetzen?

Das Wärmeplanungsgesetz (WPG) verlangt, dass Wärmenetze **bis 2030 mindestens 30 % ihrer
Wärme aus erneuerbaren Energien oder unvermeidbarer Abwärme** beziehen und **bis 2040 80 %**
(§ 29 WPG). Betreiber bestehender Netze müssen diese Transformation planen (§ 32 WPG),
beginnend mit der Vorlauftemperatur, die jeder Abnehmer noch braucht.

**Im Stack:** `pipegrid` berechnet die Strömung in strahlen- oder maschenförmigen
Fernwärme- und Gasnetzen: Drücke, Massenströme, Temperaturen und Wärmeverluste, für ein Jahr in
Stunden in einem Aufruf, aus Rust oder Python, auf Netzen aus pandapipes. Für jede Stunde
findet es die niedrigste Vorlauftemperatur, die noch jeden Abnehmer versorgt, und den Abnehmer,
der sie bestimmt; für einen gefahrenen Fahrplan nennt es die Stunden und Abnehmer mit den
kleinsten Temperatur- und Druckreserven. Es berechnet auch, wann eine Temperaturänderung bei
jedem Abnehmer ankommt, und kalibriert Rohrrauheit und Wärmeverlust an wenigen Sensoren.

## Wie werden Heizkosten im Mietshaus verteilt?

In einem Gebäude mit Zentralheizung verteilt die Heizkostenverordnung (**HeizkostenV**) die
Kosten für Heizung und Warmwasser auf die Mieter. Zwischen 50 und 70 % richten sich nach dem
gemessenen Verbrauch, der Rest nach Wohnfläche oder umbautem Raum. Mieter mit fernablesbaren
Zählern erhalten monatlich eine Verbrauchsinformation.

**Im Stack:** `metering` berechnet den exakten Anteil jedes Nutzers an einem Kostenblock für
Heizung oder Warmwasser, die monatliche Verbrauchsinformation und ob eine Schätzung zulässig
ist, jeweils mit ihrer Vorschrift.

## Wie wird Trinkwasser abgerechnet?

Die Wasserversorgung folgt eigenen Versorgungsbedingungen (**AVBWasserV**), Trinkwasser trägt
7 % Umsatzsteuer. Abwasser ist oft eine öffentlich-rechtliche Gebühr der Gemeinde, gesplittet
in Schmutzwasser (Frischwasser abzüglich Absetzungen) und Niederschlagswasser (nach
versiegelter Fläche).

**Im Stack:** `mako` rechnet Wasser als eigene Sparte ab: Frischwasser, gemessene Absetzungen
wie ein Gartenwasserzähler und die gesplittete Abwassergebühr. Eine öffentlich-rechtliche
Gebühr bleibt auf der Rechnung von der steuerpflichtigen Lieferung getrennt.

## Wohin gehören Wärmepumpen?

Eine Wärmepumpe wird als Stromkunde abgerechnet und gesteuert: § 14a EnWG erlaubt dem
Netzbetreiber, sie gegen reduzierte Netzentgelte zu begrenzen. Die Steuerkette beschreibt
[§-14a-Steuerung von Wärmepumpen](@/docs/grid-flexibility.de.md).

## Was deckt der Stack nicht ab?

- Den Betrieb eines Wärmenetzes: Einsatzplanung der Erzeuger und Regelung der
  Vorlauftemperatur.
- Die monatliche Verbrauchsinformation für Fernwärmekunden nach FFVAV.
