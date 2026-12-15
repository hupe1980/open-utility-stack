+++
title = "Warum Versorger einen neuen Software-Stack brauchen"
description = "Warum Stadtwerke neue Software brauchen: Liberalisierung, dezentrale Erzeugung und neue Gesetze machen aus der Jahresablesung einen regulierten Echtzeitmarkt."
weight = 10
updated = 2026-12-15
[extra]
group = "Background"
short = "Warum ein neuer Stack"
+++

Versorger-Software wurde gebaut, um einmal im Jahr einen Zähler abzulesen und eine
Rechnung zu schicken. Liberalisierung, dezentrale Erzeugung und ein steter Strom neuer
Gesetze haben daraus einen regulierten Echtzeitmarkt mit vielen Rollen gemacht. Diese
Seite nennt, was sich geändert hat und was die Software deshalb leisten muss.

## Was hat sich geändert? {#von-der-jahresablesung-zur-viertelstunde}

Den größten Teil des zwanzigsten Jahrhunderts las die IT eines Versorgers einmal im Jahr
den Zähler ab, verschickte eine Rechnung und pflegte den Kundendatensatz. Strom floss in
eine Richtung. Die Software passte dazu: monolithische Abrechnung, Batch-Jobs,
Schnittstellen, die ein Jahrzehnt unangetastet blieben. Drei Veränderungen haben das
beendet.

**Liberalisierung (in Deutschland ab 1998).** Das EU-Unbundling teilte ein Unternehmen in
Rollen: den Lieferanten, den Netzbetreiber und später den Messstellenbetreiber. Sie
können in einem Stadtwerke-Konzern sitzen, müssen aber wie Fremde miteinander sprechen:
standardisierte Nachrichten, regulierte Fristen, keine Abkürzungen. In Deutschland ist
das die Marktkommunikation. Siehe [Der deutsche Energiemarkt](@/docs/energy-market.de.md).

**Dezentralisierung.** Millionen PV-Dachanlagen, Batteriespeicher, Wärmepumpen und
Wallboxen haben Verbraucher zu *Prosumern* gemacht. Das Niederspannungsnetz sieht
Rückspeisung und Abendspitzen, wenn Autos laden. Netzbetreiber müssen einzelne Geräte
unterhalb des Umspannwerks jetzt *sehen* und manchmal *steuern*. Siehe
[Netz, Messwesen und Flexibilität](@/docs/grid-flexibility.de.md).

**Digitalisierung per Gesetz.** Smart-Meter-Rollout (MsbG), Steuerung nach § 14a EnWG,
dynamische Tarife, der 24-Stunden-Lieferantenwechsel, Energy Sharing und die E-Rechnung
sind gesetzliche Pflichten mit Fristen. Jede ändert Prozesse, Formate und Systeme.

## Was betreibt ein Mehrspartenunternehmen? {#das-mehrspartenunternehmen-ein-unternehmen-viele-regulierte-geschafte}

In Deutschland gibt es rund 900 Stadtwerke, von einigen tausend bis zu mehr als einer
Million Kunden. Ein mittelgroßes betreibt unter einem Dach:

| Geschäft | Reguliert durch | Spricht mit |
|---|---|---|
| Strom- und Gasvertrieb | EnWG, StromStG/EnergieStG, BNetzA-Festlegungen | Netzbetreibern, Bilanzkreisverantwortlichen, Kunden |
| Verteilnetz (Strom und Gas) | EnWG, ARegV, § 14a, Redispatch 2.0 | Lieferanten, ÜNB, Messstellenbetreibern, Anschlusskunden |
| Fernwärme und Wasser ([mehr](@/docs/heat.de.md)) | AVBFernwärmeV, FFVAV, WPG, CO2KostAufG, AVBWasserV | Kunden, Vermietern, der kommunalen Wärmeplanung |
| Messstellenbetrieb (gMSB) | MsbG, BSI TR-03109 | Gateways, Netzbetreibern, Lieferanten |
| Öffentliches Laden und Depotladen | AFIR, LSV, PAngV, MessEG (Eichrecht) | Fahrern, Fahrstromanbietern (eMSP), Roaming-Hubs, dem nationalen Zugangspunkt |
| Energiedienstleistungen: PV, Wärmepumpen, HEMS, Mieterstrom | EEG, GEG, MsbG | Haushalten, Installateuren, dem Netzbetreiber |
| Glasfaser (FTTH) | TKG | Anderen Carriern (Anbieterwechsel), Open-Access-Partnern, Endkunden |

Jedes Geschäft läuft meist auf dem System eines anderen Herstellers, verbunden durch
Dateiübertragungen und Handarbeit. Derselbe Kunde steht in vier Datenbanken; derselbe
Zählerstand wird dreimal plausibilisiert; jeder Hersteller implementiert dieselbe
Rechnungsarithmetik neu.

## Welche Kräfte wirken zugleich? {#vier-krafte-zur-selben-zeit}

### 1 · Regulierung alle sechs Monate

Der BDEW veröffentlicht jeden April und Oktober neue Formatversionen: einen abgestimmten
Satz aus EDIFACT-Nachrichtenbeschreibungen, Anwendungshandbüchern und Codelisten. Dazu
kommen BNetzA-Festlegungen zu Prozessen, Bilanzierung (MaBiS), Redispatch,
Elektromobilität und Energy Sharing; AS4 als Transportweg (BDEW-AS4-Profil 1.2); und
API-Webdienste neben EDIFACT, während bestehende Anwendungsfälle in EDIFACT bleiben
(BNetzA-Mitteilung Nr. 58). Jede Version ist ein Projekt für jeden Marktteilnehmer.

### 2 · Flexibilität wird zum Geschäft

Seit 2024 erlaubt § 14a EnWG Netzbetreibern, Wärmepumpen, Wallboxen und Batteriespeicher
gegen reduzierte Netzentgelte zu begrenzen. Lieferanten müssen dynamische Tarife
anbieten. Energy Sharing nach § 42c EnWG lässt Nachbarn Erzeugung über das öffentliche
Netz teilen. Der Wert liegt darin, Geräte hinter dem Zähler mit Netz und Markt
abzustimmen, die heute in getrennten Systemen leben.

### 3 · Software muss Rechenschaft ablegen

Der EU Cyber Resilience Act verpflichtet Hersteller, ausgenutzte Schwachstellen ab
September 2026 zu melden; seine vollen Pflichten gelten ab Dezember 2027. NIS2 und die
deutschen KRITIS-Regeln weiten Sicherheitspflichten auf den Energiesektor aus. Das
Eichrecht (MessEG/MessEV) lässt Fahrende jede bezahlte Kilowattstunde prüfen. Die GoBD
verlangen unveränderbare Bücher. Die B2B-E-Rechnung wird zwischen 2025 und 2028 Pflicht.
Alle fragen: *Können Sie es nachweisen?*

### 4 · KI im Betrieb, mit einem Menschen in der Verantwortung

Versorger arbeiten große Ausnahme-Warteschlangen ab: abgelehnte Nachrichten (APERAK),
Klärfälle, unplausible Messwerte, strittige Rechnungen. Sprachmodelle bereiten solche
Fälle gut vor, aber Regulierer und Prüfer akzeptieren „das Modell hat entschieden“
nicht. Das tragfähige Muster: Ein Assistent *schlägt* in einer kontrollierten,
nachspielbaren Laufzeitumgebung *vor*; ein Mensch *entscheidet*.

## Was muss Versorger-Software leisten? {#was-versorger-software-leisten-muss}

Daraus folgen sechs Anforderungen, auf denen der Stack aufbaut:

1. **Zusammensetzbar statt monolithisch.** Einen Teil übernehmen, etwa die
   Marktkommunikation, die Steuerung nach § 14a oder das Lade-Backoffice, neben dem
   bestehenden Kernsystem.
2. **Regulierung als getesteter Code.** Regeln, Fristen und Formate einmal umgesetzt, mit
   Quelle belegt, gegen Konformitätstests geprüft, im Takt des Regulierers
   veröffentlicht.
3. **Exakt durch Konstruktion.** Energie und Geld nie als Gleitkommazahlen. Zeit in
   Europe/Berlin, einschließlich Tagen mit 23 und 25 Stunden.
4. **Vom Gerät bis zum Hauptbuch.** Ein Stack spricht mit der Wärmepumpe, dem
   Umspannwerk, dem Marktpartner und der Bank, damit zwischen Systemen kein Nachweis
   verloren geht.
5. **Nachweise überall.** Signierte Messwerte, signierte Journale, ein
   manipulationssicheres Hauptbuch, ein Nachweispaket je Steuerhandlung.
6. **Offen und überprüfbar.** Ein Regulierer, ein Prüfer oder ein Stadtrat kann den Code
   lesen; jeder kann die Konformitätstests ausführen.

[Architektur](@/docs/architecture.de.md) zeigt, wie der Stack jede davon erfüllt.
