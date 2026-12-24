+++
title = "Plattformen"
description = "Die Plattformen von Open Utility Stack: was jede leistet, für welche Marktrolle, und wie man sie direkt einsetzt oder auf denselben Crates selbst baut."
weight = 21
updated = 2026-12-24
[extra]
data = "platforms"
group = "The stack"

[extra.prose]
mako = """
**Marktkommunikation und Abrechnung für den deutschen Strom- und Gasmarkt.**


mako validiert EDIFACT gegen BDEW-Profile, führt jeden Marktprozess von der eingehenden
Nachricht bis zur Antwort unter seinen Fristen und rechnet ab: Netzentgelte und MaBiS
(netzbilanzd), EEG- und KWKG-Einspeisung (einsd), Lieferantenabrechnung (billingd), Prüfung
eingehender Rechnungen (invoicd) sowie das Hauptbuch mit SEPA und Mahnwesen (accountingd).
Verträge, Produkte, Dokumente und ein Kundenportal ergänzen es.

- **Rollen:** Lieferant, Netzbetreiber, Messstellenbetreiber, Energieserviceanbieter,
  Bilanzkreisverantwortlicher, Rollen gegenüber dem Übertragungsnetzbetreiber, Redispatch EIV/BTR
- **Prozesse:** GPKE inkl. 24-Stunden-Lieferantenwechsel, WiM, GeLi Gas, GaBi Gas, MaBiS,
  Redispatch 2.0, § 14a, NZR-EMob, Energy Sharing
- **Arbeitsplatz:** ein Posteingang je Rolle; Klärfälle und Freigaben, verknüpft mit ihrem
  Prozess; Assistenten schlagen vor, Menschen senden
- **Ausprobieren:** Der [EDIFACT-Validator](https://hupe1980.github.io/mako/validator/) läuft
  im Browser; nichts verlässt den Tab
"""
imsys = """
**Smart-Meter-Gateway-Administration nach BSI TR-03109-1.**


`gwad` ist ein Gateway-Administrator (GWA) mit Arbeitsplatz im Browser. Er weckt Gateways,
beauftragt Lieferungen, liest Zustand und Protokolle, alarmiert und markiert Zertifikate, die
binnen 90 Tagen ablaufen. Er begrenzt ein Gerät hinter dem Gateway, über eine Steuerbox oder
direkt, und belegt aus dem Protokoll des Gateways, dass das Gerät die Grenze bestätigt hat. Er
weist die Rollout-Quoten nach § 45 MsbG aus. Einen Messwert sieht er nie: Das Gateway signiert und verschlüsselt
die Werte und sendet sie an den externen Marktteilnehmer. Simulatoren für Zähler, Gateway und
Empfänger spielen den ganzen Austausch ohne Hardware durch.
"""
ems = """
**Energiemanagement hinter dem Zähler: Haushalte, Gebäude, Industriestandorte.**


`hemsd` steuert einen Haushalt: PV, Batterie, Wärmepumpe, Warmwasser, Wallbox. Ein
deterministischer Wächter hält bei jedem Regeltakt die Grenzen nach § 14a und § 9 EEG,
Sicherungen und Gerätenennwerte; ein Viertelstunden-Planer plant gegen Preise, Prognosen und
Fristen. `bemsd` bedient Gebäude über BACnet, KNX und OCPP und teilt eine §-14a-Grenze auf Wärmepumpe
und Wallboxen der Mieter eines Mietshauses auf; `cemsd` bedient Industriestandorte über
OPC UA und OpenADR. Flottendienste ergänzen Preise, Wetter, Verlauf, einen Betreiber-Arbeitsplatz
und ein Haushaltsportal. `emstest` prüft jedes Energiemanagementsystem gegen einen simulierten
Haushalt und eine §-14a-Steuerbox.
"""
fms = """
**Flexibilitätsmanagement für Verteilnetzbetreiber.**


fms schätzt die Auslastung von Niederspannungsabgängen aus dem CIM-Netzmodell, IEC-104-Messwerten
und registrierten §-14a-Geräten. Es fragt zuerst den Flexibilitätsmarkt (UFTP), berechnet
§-14a-Grenzen nur, wenn das Netz sie braucht, und sendet sie an einen beauftragten
Messstellenbetreiber oder über OpenADR. Jede Eingabe und Entscheidung landet in einem
hash-verketteten Nachweisprotokoll; ein einzelner Datensatz lässt sich dem Kunden mit einem
signierten RFC-9162-Beweis belegen. Es läuft im Schattenbetrieb: Es berechnet und protokolliert
Grenzen, steuert aber nichts.
"""
flexpool = """
**Ein virtuelles Kraftwerk für Aggregatoren.**


flexpool bündelt Batterien, Haushalte, Depots und Wärmeerzeuger und liest SunSpec- und IEC-104-Geräte.
Es prognostiziert Preise als Quantile, plant Day-Ahead- und Intraday-Auktionen, bietet
FCR- und aFRR-Leistung an und macht aus UFTP-Anfragen von Netzbetreibern Angebote. Es bietet nur, was jedes Mitglied
liefern kann, und prüft die Antwort des ÜNB auf jeden Fahrplan gegen die Anmeldung. Jede
Order gibt ein Mensch frei, und jede lässt sich nachrechnen. Es läuft gegen eine Sandbox:
Markttage laufen auf einer Testuhr, Orders sind Papierorders, keine Börse ist angebunden,
Geräte werden nur gelesen.
"""
quartier = """
**Die Betriebskostenabrechnung eines Mietshauses, jeder Betrag bis zum Beleg hergeleitet.**


quartier rechnet die Betriebskostenabrechnung eines Mietshauses: Betriebskosten nach BetrKV, Heizung und Warmwasser
nach HeizkostenV, den Vermieteranteil am CO₂-Preis. Jeder Betrag führt zu einem Beleg oder einem Zählerstand, und die
formellen Anforderungen werden geprüft, bevor eine zweite Person den Lauf freigibt. Eine
Abrechnung als PDF, ein Mieterportal und Mieterstrom gibt es darin nicht.
"""
gridplan = """
**Bis wann das Netz einer Straße hält, und die günstigste Maßnahme, die dauerhaft hilft.**


gridplan zieht Hunderte möglicher Zukünfte aus Wärmepumpen, E-Autos und Solar für eine
Straße, rechnet jede mit dreiphasigen, unsymmetrischen Lastflüssen auf `gridflow` und zählt
die, in denen eine Grenze für Spannung, Kabel oder Trafo reißt. Es nennt Jahr, Ort und Uhrzeit
und vergleicht Maßnahmen nach Kosten und danach, wie lange sie halten. Es liest Exporte aus
pandapower und SimBench und sagt, was ein Import annehmen musste. Eine Anschlussanfrage
beantwortet es mit dem, was passt, und den Stunden, die ein flexibler Anschluss begrenzen
würde; neben dem Kabel bietet es an, Hausanschlüsse auf andere Phasen zu drehen. Der Bericht rechnet im
Browser neu, wenn eine Planerin einen Regler verschiebt; ein Dienst zeigt einem Team viele
Straßen.
"""
emob = """
**Eine selbst betriebene Plattform für Ladepunktbetreiber (CPO) und Fahrstromanbieter (eMSP).**


Ladestationen, Reservierungen und Ladekarten; veröffentlichte Preise; signierte Zählerstände,
bei jedem Beleg geprüft; Roaming über OCPI und OICP; Abrechnung mit Partnern; Rechnungen nach
EN 16931 und SEPA-Lastschrift. AFIR, Ladesäulenverordnung, PAngV, Eichrecht, THG-Quote und NIS2
sind als zitierte Regeln codiert. `just demo` startet sieben Dienste, drei simulierte Stationen
und einen lokalen Roaming-Partner.
"""
telco = """
**Glasfaser- und Telekommunikationsabrechnung für das Stadtwerk.**


Verträge, Tarife und Nutzung (aufbereitet von `mediation`) werden zu bewerteten Entgelten mit
einer Erklärung in einfachem Deutsch; jeden abgerechneten Monat übernimmt `konto`, das die
Rechnung stellt und einzieht. Prepaid-Guthaben bleibt in telco. Open-Access-Aufträge kommen über
S/PRI (`telco-interop`); TM-Forum-Typen liefert `rutmf`.
"""
esales = """
**Vertrieb für jede Sparte, vom ersten Angebot bis zur Auszahlung an den Partner.**


Postleitzahl und Verbrauch ergeben drei Tarife nebeneinander, mit der Ersparnis gegenüber der
örtlichen Grundversorgung als Überschrift. Jedes Angebot trägt einen signierten Beleg, den jeder
centgenau nachrechnen kann. Derselbe Preis erreicht einen einbettbaren Checkout, den
Außendienst, Partner, das Telefon und KI-Agenten über MCP. Das CRM zeigt je Kunde eine Seite
mit dem, was als Nächstes zu verkaufen ist, und den Kanälen, die das Gesetz erlaubt. Provision,
Abrechnungen, Gutschrift und SEPA-Auszahlung laufen automatisch; unterschriebene Verträge gehen
an das eingesetzte Abrechnungssystem oder an mako.
"""
fieldlink = """
**Beauftragte Außendienstarbeit mit einer Antwort für jeden Auftrag.**


Eine Tabellenzeile oder eine API-Anfrage wird zum Auftrag; Rahmenverträge leiten ihn nach
Postleitzahl an eine Firma weiter, und die Firma übernimmt ihn über einen Link, ohne Konto. Drei
Fragen werden mit Begründung beantwortet: „Darf er?“ (darf diese Firma und dieser Monteur das an
diesem Tag), „Ist es fertig?“ (ist der Nachweis des Einsatzes vollständig) und „Was ist
geschuldet?“ (was die versiegelte Wochenabrechnung schuldet). Der Monteur arbeitet im Browser
eines Telefons. Jeder Auftrag endet in einer signierten Akte, die sich offline prüfen lässt, und
jede Änderung ist ein CloudEvent. Ein Dienst führt Zählerwechsel, Glasfaserentstörung,
Inbetriebnahme und Begehung nebeneinander.
"""
konto = """
**Ein Kundenkonto für jede Sparte und die Rechnung, die sich selbst belegt.**


Vertragskonto, Hauptbuch, Zahlungen und Auszahlungen, Mahnwesen und die Rechnung. Die Engines
(mako für Energie, telco für Glasfaser, emob für das Laden) behalten ihre Verträge, nennen den
Rechnungsempfänger und bewerten die Nutzung; konto übernimmt die bewerteten Entgelte und ihre
Rechnungsabschnitte und stellt eine Rechnung je Konto. Rechnungen, die ein anderes System
gestellt hat, zieht es über dasselbe Konto ein. Lastschriften und Auszahlungen gehen über EBICS
an die Bank, jeder Lauf genau einmal, und die Kontoauszüge kommen von selbst zurück; jede Engine
erfährt je Entgelt, was aus ihrem Geld wurde. Jeder kann eine Rechnung nachrechnen: Ihre Summen ergeben sich Zeile für
Zeile, und ihr Digest wird veröffentlicht. Das Mahnwesen endet in einer Sperre, über die ein
Mensch entscheidet und die die Engine nach ihrem eigenen Recht ausführt.
"""
nameplate = """
**Der installierte Bestand, mit jeder Eichfrist und ihrer Herleitung.**


Das Register der Geräte, wo sie eingebaut sind und wann ihre Eichfrist endet (MessEG § 37,
MessEV § 34 und Anlage 7). Jedes Datum nennt die Vorschrift, aus der es folgt, und die
unabhängige Crate `metering` rechnet es nach. Die Geräteliste des ERP kommt über einen Import
mit Vorschau herein. Aus dem Register folgen Befunde, Einsatzpläne unter einer
Kapazitätsgrenze und die Lose, die eine Stichprobenprüfung retten könnte.
"""
trasse = """
**Das Netz im Boden, und woher wir wissen, wo es liegt.**


Ein offenes GIS für Versorgungsnetze. Es prüft den Netzplan eines geförderten
Glasfaserausbaus gegen die GIS-Nebenbestimmungen 5.1 und 6.0 (`fibreplan`) und verfolgt jeden
Haushalt bis zum PoP (`utilnet`): wie viele Haushalte einen Weg haben und wie viele dieser Wege
nur auf der Zeichnung beruhen. Wo der Plan unklar ist, stellt es eine Frage mit Beleg, statt zu
raten. Die Prüfung läuft im Browser, ohne den Plan hochzuladen.

`trassed` führt ein Netzregister mit zwei Zeiten an jedem Objekt. Jede Änderung ist ein
Vorschlag, über den ein zweiter Mensch entscheidet. QGIS verbindet sich über OGC API –
Features oder offline über ein GeoPackage, das `geopkg` schreibt.
"""
+++

Eine **Plattform** ist eine Referenzimplementierung für eine oder mehrere Marktrollen: lauffähige Dienste, gebaut aus den veröffentlichten Crates, die unter ihr aufgeführt sind. Jede läuft für sich.

## Plattform einsetzen oder selbst bauen

Jede Plattform veröffentlicht, woraus ihre Dienste bestehen:

- die Domänen- und Protokoll-Crates;
- eine `-events`-Crate mit ihren Ereignistypen und Schemas;
- eine `-service`-Crate mit der Laufzeit, die ihre eigenen Dienste nutzen (Konfiguration, Health-Probes, Telemetrie).

Ein Team kann eine Plattform so einsetzen, wie sie ist, einen ihrer Dienste durch einen eigenen ersetzen oder ein anderes System auf denselben Crates bauen. Austauschbar bleiben die Teile durch die [Contracts](@/docs/contracts.de.md): Ein System, das sie spricht, kann den Platz einer Plattform einnehmen.
