+++
title = "Warum Versorger einen neuen Stack brauchen"
description = "Warum Stadtwerke neue Software brauchen: Liberalisierung, dezentrale Erzeugung und neue Gesetze machen aus der Jahresablesung einen regulierten Echtzeitmarkt."
weight = 10
updated = 2026-12-12
[extra]
group = "Background"
short = "Warum ein neuer Stack"
+++

Versorger-Software wurde dafür gebaut, einmal im Jahr einen Zähler abzulesen und eine
Rechnung zu schicken. Liberalisierung, dezentrale Erzeugung und ein steter Strom neuer
Gesetze haben daraus einen regulierten Echtzeitmarkt mit vielen Rollen gemacht. Diese
Seite erklärt, was sich geändert hat und welche Anforderungen daraus für die Software
folgen.

## Von der Jahresablesung zur Viertelstunde

Den größten Teil des zwanzigsten Jahrhunderts erledigte die IT eines Versorgers drei
Dinge. Sie las einmal im Jahr den Zähler ab, verschickte eine Rechnung und pflegte den
Kundendatensatz. Strom floss in eine Richtung, von großen Kraftwerken über das
Übertragungsnetz zu passiven Verbrauchern. Die Software passte dazu: monolithische
Abrechnungssysteme, Batch-Jobs und Schnittstellen, die einmal gebaut und dann ein
Jahrzehnt lang nicht angefasst wurden.

Drei Veränderungen haben dieses Modell beendet.

**Liberalisierung (in Deutschland ab 1998).** Aus einem Unternehmen wurden mehrere
Rollen. Das EU-Unbundling trennte den Lieferanten, der Energie verkauft, vom
Netzbetreiber, der die Leitungen betreibt, und später vom Messstellenbetreiber. Diese
Rollen können in einem Stadtwerke-Konzern sitzen, müssen aber miteinander sprechen wie
Fremde: über standardisierte Nachrichten, mit regulierten Fristen, ohne bevorzugte
Abkürzungen. In Deutschland wurde daraus die Marktkommunikation. Siehe
[Der deutsche Energiemarkt](@/docs/energy-market.de.md).

**Dezentralisierung.** Millionen PV-Dachanlagen, Batteriespeicher, Wärmepumpen und
Wallboxen haben Verbraucher zu *Prosumern* gemacht. Das Niederspannungsnetz, ausgelegt
für planbare Haushaltslast, sieht jetzt Rückspeisung und Abendspitzen, wenn Autos laden.
Netzbetreiber, die unterhalb des Umspannwerks nie Messtechnik brauchten, müssen jetzt
einzelne Geräte *sehen* und manchmal *steuern*. Siehe
[Netz, Messwesen und Flexibilität](@/docs/grid-flexibility.de.md).

**Digitalisierung per Gesetz.** Der Smart-Meter-Rollout (MsbG), die Steuerung von
Wärmepumpen und Wallboxen nach § 14a EnWG, dynamische Tarife, der 24-Stunden-Lieferantenwechsel,
Energy Sharing und die Pflicht zur E-Rechnung sind keine freiwilligen
Modernisierungsprojekte. Sie sind gesetzliche Pflichten mit Fristen, und jede ändert
Prozesse, Formate und Systeme.

## Das Mehrspartenunternehmen: ein Unternehmen, viele regulierte Geschäfte

In Deutschland gibt es rund 900 Stadtwerke, von einigen tausend bis zu mehr als einer
Million Kunden. Ein typisches mittelgroßes Stadtwerk betreibt unter einem Dach:

| Geschäft | Reguliert durch | Spricht mit |
|---|---|---|
| Strom- und Gasvertrieb | EnWG, StromStG/EnergieStG, BNetzA-Festlegungen | Netzbetreibern, Bilanzkreisverantwortlichen, Kunden |
| Verteilnetz (Strom, Gas, oft Wärme und Wasser) | EnWG, ARegV, § 14a, Redispatch 2.0 | Lieferanten, ÜNB, Messstellenbetreibern, Anschlusskunden |
| Messstellenbetrieb (gMSB) | MsbG, BSI TR-03109 | Gateways, Netzbetreibern, Lieferanten |
| Öffentliches Laden und Depotladen | AFIR, LSV, PAngV, MessEG (Eichrecht) | Fahrern, Fahrstromanbietern (eMSP), Roaming-Hubs, dem nationalen Zugangspunkt |
| Energiedienstleistungen: PV, Wärmepumpen, HEMS, Mieterstrom | EEG, GEG, MsbG | Haushalten, Installateuren, dem Netzbetreiber |
| Glasfaser (FTTH) | TKG | Anderen Carriern (Anbieterwechsel), Open-Access-Partnern, Endkunden |

Jedes Geschäft läuft meist auf einem anderen System eines anderen Herstellers,
verbunden durch Dateiübertragungen und Handarbeit. Derselbe Kunde steht in vier
Datenbanken. Derselbe Zählerstand wird dreimal plausibilisiert. Dieselbe
Rechnungsarithmetik implementiert jeder Hersteller neu.

## Vier Kräfte zur selben Zeit

### 1 · Regulierung alle sechs Monate

Der BDEW veröffentlicht jeden April und Oktober neue Formatversionen für die
Marktkommunikation. Eine Formatversion ist ein abgestimmter Satz aus
EDIFACT-Nachrichtenbeschreibungen, Anwendungshandbüchern und Codelisten. Dazu kommen
Festlegungen der BNetzA zu Prozessen, Bilanzierung (MaBiS), Redispatch, Elektromobilität
und Energy Sharing; AS4 als Transportweg (BDEW-Profil 1.2, verbindlich seit
1. Oktober 2026); und API-Webdienste neben EDIFACT, allein für die Identifikation von
Marktlokationen und die Gerätesteuerung (Mitteilung Nr. 58). Jede Version ist ein
Projekt für jeden Marktteilnehmer, und jeder Hersteller setzt dieselben Tabellen
unabhängig voneinander um.

### 2 · Flexibilität wird zum Geschäft

Seit 2024 erlaubt § 14a EnWG Netzbetreibern, die Leistung von Wärmepumpen, Wallboxen und
Batteriespeichern gegen reduzierte Netzentgelte zu begrenzen. Lieferanten müssen
dynamische Tarife anbieten. Energy Sharing nach § 42c EnWG lässt Nachbarn Erzeugung über
das öffentliche Netz teilen. Bidirektionales Laden kommt. Der Wert all dessen entsteht,
wenn Geräte hinter dem Zähler mit Netz und Markt abgestimmt werden, und diese leben heute
in drei getrennten Systemwelten.

### 3 · Software muss Rechenschaft ablegen

Der EU Cyber Resilience Act verpflichtet Hersteller, Schwachstellen zu behandeln und
ausgenutzte seit September 2026 zu melden; seine vollen Pflichten gelten ab Dezember 2027. NIS2 und
die deutschen KRITIS-Regeln weiten Sicherheitspflichten auf den ganzen Energiesektor aus.
Das Eichrecht (MessEG/MessEV) verlangt, dass Fahrende jede bezahlte Kilowattstunde
prüfen können. Die GoBD verlangen unveränderbare Bücher. Die B2B-E-Rechnung wird zwischen
2025 und 2028 Pflicht. Alle stellen dieselbe Frage: *Können Sie es nachweisen?*

### 4 · KI im Betrieb, mit einem Menschen in der Verantwortung

Versorger arbeiten große Ausnahme-Warteschlangen ab: abgelehnte Nachrichten (APERAK),
Klärfälle, unplausible Messwerte, strittige Rechnungen. Sprachmodelle können diese Fälle
gut vorbereiten. Regulierer und Prüfer werden „das Modell hat entschieden“ nicht
akzeptieren. Das tragfähige Muster ist ein Assistent, der in einer kontrollierten,
nachspielbaren Laufzeitumgebung *vorschlägt*, und ein Mensch, der *entscheidet*.

## Was Versorger-Software leisten muss

Aus diesen Kräften folgen die sechs Anforderungen, auf denen der Stack aufbaut:

1. **Zusammensetzbar statt monolithisch.** Ein Versorger muss einen Teil übernehmen
   können, etwa die Marktkommunikation, die Steuerung nach § 14a oder das Lade-Backoffice,
   neben seinem bestehenden Kernsystem.
2. **Regulierung als getesteter Code.** Marktregeln, Fristen und Formate einmal
   umgesetzt, mit Quelle belegt, gegen Konformitätstests geprüft und im selben Takt wie
   der Regulierer veröffentlicht.
3. **Exakt durch Konstruktion.** Energie und Geld nie als Gleitkommazahlen. Zeit immer in
   Europe/Berlin, einschließlich Tagen mit 23 und 25 Stunden.
4. **Vom Gerät bis zum Hauptbuch.** Derselbe Stack spricht mit der Wärmepumpe, dem
   Umspannwerk, dem Marktpartner und der Bank, damit zwischen Systemen kein Nachweis
   verloren geht.
5. **Nachweise überall.** Signierte Messwerte, signierte Journale, ein manipulationssicheres
   Hauptbuch und ein Nachweispaket für jede Steuerhandlung.
6. **Offen und überprüfbar.** Ein Regulierer, ein Prüfer oder ein Stadtrat kann den Code
   lesen, und jeder kann die Konformitätstests ausführen.

Die Seite [Architektur](@/docs/architecture.de.md) zeigt, wie der Stack jede dieser
Anforderungen erfüllt.
