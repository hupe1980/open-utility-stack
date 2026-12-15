+++
title = "Plattformen"
description = "Die Plattformen von Open Utility Stack: was jede leistet, für welche Marktrolle, und wie man sie direkt einsetzt oder auf denselben Crates selbst baut."
weight = 21
updated = 2026-12-15
[extra]
data = "platforms"
group = "The stack"

[extra.prose]
mako = """
**Marktkommunikation und Abrechnung für den deutschen Strom- und Gasmarkt.**


mako ist die größte Plattform und das Rückgrat der Energiedomäne. Sie validiert
EDIFACT gegen importierte BDEW-Profile, verfolgt jeden Prozess von der eingehenden Nachricht
bis zur Antwort unter seinen Fristen und rechnet ab: Netzentgelte und MaBiS-Bilanzierung
(netzbilanzd), EEG-Zahlungen (einsd), Lieferantenabrechnung (billingd), Rechnungen und
Zahlungsavis (invoicd) sowie das Hauptbuch (accountingd). Verträge, Produkte, Dokumente und ein
Kundenportal runden das Ganze ab.

- **Rollen:** Lieferant, Netzbetreiber, Messstellenbetreiber, Energieserviceanbieter,
  Bilanzkreisverantwortlicher, Rollen gegenüber dem Übertragungsnetzbetreiber, Redispatch EIV/BTR
- **Prozesse:** GPKE inkl. 24-Stunden-Lieferantenwechsel, WiM, GeLi Gas, GaBi Gas, MaBiS,
  Redispatch 2.0, § 14a, NZR-EMob, Energy Sharing
- **Arbeitsplatz:** ein Posteingang je Rolle, Klärfälle und Freigaben,
  verknüpft mit genau dem Prozess, zu dem sie gehören; Assistenten schlagen vor, Menschen senden
- **Ausprobieren:** Der [Browser-Validator](https://hupe1980.github.io/mako/validator/)
  prüft eine EDIFACT-Nachricht lokal, und nichts verlässt den Tab
"""
imsys = """
**Smart-Meter-Gateway-Administration nach BSI TR-03109-1.**


`gwad` ist ein Gateway-Administrator (GWA) mit Arbeitsplatz im Browser. Er weckt Gateways,
beauftragt Lieferungen, liest Zustand und Protokolle, alarmiert bei falscher Uhr oder einem
beobachteten Ereignis und markiert Zertifikate, die binnen 90 Tagen ablaufen. Der Administrator
sieht nie einen Messwert: Das Gateway signiert und verschlüsselt die Werte und sendet sie an den
externen Marktteilnehmer. Simulatoren für Zähler, Gateway und Empfänger spielen den ganzen
Austausch ohne Hardware durch.
"""
ems = """
**Energiemanagement hinter dem Zähler: Haushalte, Gebäude, Industriestandorte.**


`hemsd` steuert einen Haushalt: PV, Batterie, Wärmepumpe, Warmwasser, Wallbox. Ein
deterministischer Wächter hält bei jedem Regeltakt die Grenzen nach § 14a und § 9 EEG,
Sicherungen und Gerätenennwerte; ein Viertelstunden-Planer plant gegen Preise, Prognosen und
Fristen. `bemsd` bedient Gebäude über BACnet, KNX und OCPP, `cemsd` Industriestandorte über
OPC UA und OpenADR. Flottendienste ergänzen Preise, Wetter, Verlauf, einen Betreiber-Arbeitsplatz
und ein Haushaltsportal. `emstest` stellt einen simulierten Haushalt und eine §-14a-Steuerbox
für jedes Energiemanagementsystem bereit.
"""
fms = """
**Flexibilitätsmanagement für Verteilnetzbetreiber.**


fms schätzt die Auslastung von Niederspannungsabgängen aus dem CIM-Netzmodell, IEC-104-Messwerten
und registrierten §-14a-Geräten. Es fragt zuerst den Flexibilitätsmarkt (UFTP) und berechnet
§-14a-Grenzen nur, wenn das Netz sie braucht; dann sendet es sie an einen beauftragten
Messstellenbetreiber oder über OpenADR. Jede Eingabe und Entscheidung landet in einem
hash-verketteten Nachweisprotokoll; ein einzelner Datensatz lässt sich dem Kunden mit einem
signierten RFC-9162-Beweis belegen. Es läuft zuerst im Schattenbetrieb: Es liest und schlägt vor,
steuert aber nicht.
"""
flexpool = """
**Ein virtuelles Kraftwerk für Aggregatoren.**


flexpool bündelt Batterien, Haushalte und Depots und liest SunSpec- und IEC-104-Geräte.
Es prognostiziert Preise als Quantile, plant Day-Ahead- und Intraday-Auktionen, bietet
FCR- und aFRR-Leistung an und macht aus UFTP-Anfragen von Netzbetreibern Angebote. Jede
Order gibt ein Mensch frei, und jede lässt sich nachrechnen. Es läuft gegen eine Sandbox:
Markttage werden auf einer Testuhr nachgespielt, Orders sind Papierorders, keine Börse ist
angebunden, und Geräte werden nur gelesen.
"""
quartier = """
**Das vermietete Gebäude und das Quartier: die Betriebskostenabrechnung, das Mieterportal und der eigene Strom und die eigene Wärme des Gebäudes.**


Das Repository enthält den Workspace und seine CI; Code gibt es noch nicht. Die
Heizkostenanteile nach HeizkostenV berechnet heute die Crate `metering`.
"""
gridplan = """
**Bis wann das Netz einer Straße hält, und die günstigste Maßnahme, die dauerhaft hilft.**


Welcher Haushalt wann eine Wärmepumpe, ein E-Auto oder eine Solaranlage bekommt, ist
ungewiss. gridplan zieht Hunderte möglicher Zukünfte einer Straße, rechnet jede mit
dreiphasigen, unsymmetrischen Lastflüssen auf `gridflow` und zählt die, in denen eine
Grenze reißt: zu niedrige Spannung, ein überlastetes Kabel oder ein überlasteter Trafo. Es
nennt Jahr, Ort und Uhrzeit und vergleicht Maßnahmen nach Kosten und danach, wie lange sie
halten. Exporte aus pandapower und SimBench liest es, wie sie sind, und sagt, was ein Import
annehmen musste. Der Bericht rechnet im Browser neu, wenn eine Planerin einen Regler
verschiebt; ein Dienst zeigt einem Team viele Straßen.
"""
emob = """
**Eine selbst betriebene Plattform für Ladepunktbetreiber (CPO) und Fahrstromanbieter (eMSP).**


Ladestationen, Reservierungen und Ladekarten; veröffentlichte Preise; signierte Zählerstände,
bei jedem Beleg geprüft; Roaming über OCPI und OICP; Abrechnung mit Partnern; Rechnungen nach EN 16931
und SEPA-Lastschrift. AFIR, Ladesäulenverordnung, PAngV, Eichrecht, THG-Quote
und NIS2 sind als ausführbare Regeln codiert. `just demo` startet sieben Dienste, drei
simulierte Stationen und einen lokalen Roaming-Partner.
"""
telco = """
**Glasfaser- und Telekommunikationsabrechnung für das Stadtwerk.**


Verträge, Tarife und Nutzung (aufbereitet von `mediation`) werden zu versiegelten Rechnungen
mit einer Erklärung in einfachem Deutsch je Position, als PDF, XRechnung und ZUGFeRD.
Open-Access-Aufträge kommen über S/PRI (`telco-interop`); TM-Forum-Typen liefert `rutmf`. Ein
Buchhaltungsdienst ordnet Überweisungen den Rechnungen zu. telco teilt die Geldschicht mit
mako und emob.
"""
esales = """
**Vertrieb für jede Sparte, vom ersten Angebot bis zur Auszahlung an den Partner.**


Postleitzahl und Verbrauch ergeben drei Tarife nebeneinander, mit der Ersparnis gegenüber der
örtlichen Grundversorgung als Überschrift. Jedes Angebot trägt einen signierten Beleg, den jeder
centgenau nachrechnen kann. Derselbe Preis erreicht jeden Kanal: einen einbettbaren
Checkout, den Außendienst, Partner, das Telefon und KI-Agenten über MCP. Ein CRM, gebaut für
den Verkäufer, zeigt je Kunde eine Seite mit dem, was als Nächstes zu verkaufen ist, und den Kanälen, die das Gesetz
offenlässt. Provision, Abrechnungen, Gutschrift und SEPA-Auszahlung laufen von selbst.
Unterschriebene Verträge gehen an das eingesetzte Abrechnungssystem oder an mako.
"""
fieldlink = """
**Beauftragte Außendienstarbeit mit einer Antwort für jeden Auftrag.**


Eine Tabellenzeile oder eine API-Anfrage wird zum Auftrag; Rahmenverträge leiten ihn nach Postleitzahl
an eine Firma weiter, und die Firma übernimmt ihn über einen Link, ohne Konto. Drei Fragen werden
mit Begründung beantwortet: „Darf er?“ (darf diese Firma und dieser Monteur das an diesem Tag),
„Ist es fertig?“ (ist der Nachweis des Einsatzes vollständig) und „Was ist geschuldet?“ (was die
versiegelte Wochenabrechnung schuldet). Der Monteur arbeitet im Browser eines Telefons. Jeder Auftrag endet in
einer signierten Akte, die sich offline prüfen lässt, und jede Änderung ist ein CloudEvent. Ein Dienst führt
Zählerwechsel, Glasfaserentstörung, Inbetriebnahme und Begehung nebeneinander.
"""
konto = """
**Ein Kundenkonto für jede Sparte und die Rechnung, die sich selbst belegt.**


Geschäftspartner, Vertragskonto, Hauptbuch, Zahlungen, Mahnwesen und die Rechnung. Die Engines (mako für
Energie, telco für Glasfaser, emob für das Laden) behalten ihre Verträge und bewerten ihre Nutzung;
konto übernimmt die bewerteten Entgelte und ihre Rechnungsabschnitte und stellt eine Rechnung je Konto.
Jede Rechnung kann jeder nachrechnen: Ihre Summen ergeben sich Zeile für Zeile, und ihr Digest
wird veröffentlicht, sodass ein Kunde, ein Prüfer oder eine Prüfsonde sie kontrollieren kann. Das Mahnwesen endet in einer
vorgeschlagenen Sperre, die die Engine nach ihrem eigenen Recht ausführt; konto entscheidet
sie nie.
"""
nameplate = """
**Der installierte Bestand, mit jeder Eichfrist und ihrer Herleitung.**


Das Register der Geräte, wo sie eingebaut sind und wann ihre Eichfrist
endet (MessEG § 37, MessEV § 34 und Anlage 7). Jedes Datum nennt die Vorschrift, aus der
es folgt, und die unabhängige Crate `metering` rechnet es nach. Die Geräteliste des ERP
kommt über einen Import mit Vorschau herein; Befunde, Einsatzpläne unter einer Kapazitätsgrenze und
die Lose, die eine Stichprobenprüfung retten könnte, folgen aus dem Register.
"""
trasse = """
**Das Netz im Boden, und woher wir wissen, wo es liegt.**


Ein offenes GIS für Versorgungsnetze, zuerst Strom und Glasfaser. Als Erstes prüft es den
Netzplan eines geförderten Glasfaserausbaus gegen die GIS-Nebenbestimmungen 5.1 und 6.0
(`fibreplan`) und verfolgt jeden Haushalt bis zum PoP (`utilnet`): wie viele Haushalte einen
Weg haben und wie viele dieser Wege nur auf der Zeichnung beruhen. Wo der Plan unklar ist,
stellt es eine Frage mit Beleg, statt zu raten. Die Prüfung läuft im Browser, ohne den Plan
hochzuladen.

`trassed` führt ein Netzregister mit zwei Zeiten an jedem Objekt. Jede Änderung ist ein
Vorschlag, über den ein zweiter Mensch entscheidet. QGIS verbindet sich über OGC API –
Features oder offline über ein GeoPackage, das `geopkg` schreibt.
"""
+++

Eine **Plattform** ist eine Referenzimplementierung für eine oder mehrere Marktrollen: eine Gruppe lauffähiger Dienste, gebaut aus den veröffentlichten Crates, die unter ihr aufgeführt sind. Jede läuft für sich.

## Plattform einsetzen oder selbst bauen

Jede Plattform veröffentlicht, woraus ihre Dienste bestehen:

- die Domänen- und Protokoll-Crates;
- eine `-events`-Crate mit ihren Ereignistypen und Schemas;
- eine `-service`-Crate mit der Laufzeit, die ihre eigenen Dienste nutzen (Konfiguration, Health-Probes, Telemetrie).

Ein Team kann eine Plattform so einsetzen, wie sie ist, einen ihrer Dienste durch einen eigenen ersetzen oder ein anderes System auf denselben Crates bauen. Austauschbar bleiben die Teile durch die [Contracts](@/docs/contracts.de.md): Ein System, das sie spricht, kann den Platz einer Plattform einnehmen. Das Zusammenspiel der Plattformen ist Thema der [Roadmap](@/docs/roadmap.de.md).
