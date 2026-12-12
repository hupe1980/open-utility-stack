+++
title = "Der deutsche Energiemarkt"
description = "So funktioniert die Marktkommunikation Strom und Gas: Marktrollen, MaLo- und MeLo-ID, EDIFACT und PIDs, AS4, GPKE und WiM, Fristen und Formatversionen."
weight = 11
updated = 2026-12-12
[extra]
group = "Background"
short = "Deutscher Energiemarkt"
+++

Die Marktkommunikation (MaKo) im deutschen Strom- und Gasmarkt besteht aus standardisierten
Nachrichten zwischen Marktrollen, jeweils gebunden an einen Geschäftsprozess und eine Frist.
Ein Lieferantenwechsel, eine Zählerablesung oder eine Netznutzungsrechnung ist ein solcher
Austausch. Diese Seite erklärt Rollen, Identifikatoren, Nachrichten, Transport, Prozesse und
Zeitregeln, die die Plattform `mako` umsetzt.

## Marktrollen {#market-roles}

| Rolle | Abkürzung | Aufgabe |
|---|---|---|
| Lieferant | LF | Verkauft dem Kunden Energie; hält den Liefervertrag |
| Netzbetreiber (Verteilnetzbetreiber) | NB / VNB | Betreibt das Verteilnetz; verantwortet den Netzanschluss und die Marktlokation |
| Übertragungsnetzbetreiber | ÜNB | Betreibt das Übertragungsnetz und eine Regelzone: 50Hertz, Amprion, TenneT und TransnetBW |
| Messstellenbetreiber | MSB | Baut Zähler und Gateways ein, betreibt sie und liefert Messwerte. Standardmäßig zuständig ist der grundzuständige MSB (gMSB) |
| Bilanzkreisverantwortlicher | BKV | Verantwortet einen Bilanzkreis: Einspeisung und Entnahme müssen sich in jeder Viertelstunde ausgleichen |
| Bilanzkoordinator | BIKO | Rolle des ÜNB, die die Bilanzkreise abrechnet |
| Energieserviceanbieter | ESA | Dritter, der mit Zustimmung des Kunden Messwerte erhält |
| Einsatzverantwortlicher / Betreiber der technischen Ressource | EIV / BTR | Rollen im Redispatch 2.0 für steuerbare Anlagen |

Ein Stadtwerkskonzern hält oft mehrere Rollen (Lieferant, Netzbetreiber und gMSB). Die
Entflechtungsregeln verlangen, dass diese Rollen dieselben Marktprozesse nutzen wie fremde
Marktpartner.

## Marktlokation, Messlokation und weitere Identifikatoren {#locations-and-identifiers}

| Identifikator | Bedeutung | Beispiel |
|---|---|---|
| **MaLo-ID** (Marktlokation) | Wo Energie geliefert oder eingespeist wird, die kaufmännische Sicht; 11 Stellen mit Prüfziffer | Die Lieferstelle eines Haushalts |
| **MeLo-ID** (Messlokation) | Wo Energie gemessen wird, die physische Sicht; 33 Zeichen | Ein Zähler |
| **NeLo-ID** (Netzlokation) | Die Seite des Netzanschlusses | Netzentgeltabrechnung |
| **TR-ID / SR-ID** | Technische und steuerbare Ressourcen | §-14a-Geräte, Redispatch |
| **Marktpartner-ID** (BDEW-/DVGW-Codenummer) | Ein Marktteilnehmer | Absender und Empfänger einer Nachricht |
| **EIC** | European Energy Identification Code | Bilanzierungsgebiete, ÜNB |
| **OBIS** | Eine Messgröße an einem Zähler | 1-0:1.8.0 = Wirkarbeit Bezug |

`rubo4e` validiert all diese Identifikatoren als typisierte Werte, einschließlich Prüfziffern.

## Nachrichten: EDIFACT, MIG, AHB und Prüfidentifikatoren {#messages-edifact-guides-and-prufidentifikatoren}

Der Markt nutzt **UN/EDIFACT** (ISO 9735). Für jeden Nachrichtentyp veröffentlicht der BDEW
unter *EDI@Energy*:

- einen **MIG** (Message Implementation Guide): welche Segmente, in welcher Reihenfolge, mit
  welchen Codes;
- ein **AHB** (Anwendungshandbuch): für jeden Anwendungsfall, identifiziert durch einen
  **Prüfidentifikator** (PID), welche Felder Pflicht, bedingt oder unzulässig sind, mit den
  Bedingungen als logischen Ausdrücken.

| Nachricht | Verwendung |
|---|---|
| **UTILMD** | Stammdaten: Anmeldungen, Wechsel, Abmeldungen, Stammdatenänderungen |
| **MSCONS** | Zählerstände und Lastgänge |
| **APERAK** | Anwendungsfehler- und Bestätigungsmeldung |
| **CONTRL** | Syntaxbestätigung |
| **INVOIC / REMADV** | Rechnungen (Netzentgelte, Messstellenbetrieb) und Zahlungsavis |
| **ORDERS / ORDRSP / ORDCHG** | Bestellungen, z. B. von Messwerten oder Geräteänderungen |
| **IFTSTA** | Statusinformationen |
| **PRICAT** | Preisblätter |
| **UTILTS** | Zeitreihen und Berechnungsformeln |
| **REQOTE / QUOTES** | Angebotsanfragen und Angebote |

`edifact` liest und schreibt die Syntax. Die Crate `edi-energy` in `mako` importiert die
BDEW-Profile und validiert jede Nachricht gegen den MIG und die AHB-Bedingungen ihres PID.
mako deckt 83 Workflows über 499 PIDs ab.

## Transport: AS4, AS2 und API-Webdienste {#transport-as2-as4-and-what-comes-next}

- **AS4** (OASIS ebMS 3) ist seit April 2024 Pflicht für die Marktkommunikation Strom; das
  BDEW-**AS4-Profil 1.2** ist seit dem 1. Oktober 2026 verbindlich. AS4 bringt signierte und
  verschlüsselte Nachrichten, Empfangsbestätigungen und Zertifikate aus der PKI der
  Energiewirtschaft.
- **AS2** oder E-Mail mit S/MIME nutzen noch Gas und einige ältere Prozesse.
- **API-Webdienste** decken neben EDIFACT zwei Anwendungen im Strom ab: die Identifikation
  einer Marktlokation und die Steuerung von Smart-Meter-Geräten. Die Mitteilung Nr. 58 der
  BNetzA belässt UTILTS und die anderen Formate in EDIFACT.

`asx` setzt AS2 und AS4 mit dem BDEW-Profil um; makod in `mako` betreibt das Gateway mit
gegenseitigem TLS.

## Marktprozesse: GPKE, WiM, MaBiS und weitere {#processes}

| Prozessfamilie | Umfang |
|---|---|
| **GPKE** | Kundenprozesse Strom: Lieferantenwechsel, Ein- und Auszug, Lieferende, Stammdatenänderungen, Abrechnungsdaten |
| **LFW24** | Der 24-Stunden-Lieferantenwechsel, seit Juni 2025 in Kraft: Ein Wechsel ist innerhalb eines Werktags abgeschlossen |
| **WiM** | Messwesen: MSB-Wechsel, Gerätewechsel, Messwerte |
| **GeLi Gas** | Kundenprozesse Gas, das Gegenstück zur GPKE |
| **GaBi Gas / KoV** | Bilanzierung Gas und die Kooperationsvereinbarung der Gasnetzbetreiber |
| **MaBiS** | Bilanzkreisabrechnung Strom: aggregierte Zeitreihen an Bilanzkreise und ÜNB, die festlegen, wer für welche Viertelstunde zahlt |
| **Redispatch 2.0** | Geplante und gesteuerte Anpassung von Anlagen ≥ 100 kW (und steuerbaren Anlagen) zur Behebung von Netzengpässen, mit Ausgleich |
| **§-14a-Prozesse** | Anmeldung und Steuerung steuerbarer Verbrauchseinrichtungen; reduzierte Netzentgelte (Module 1–3) |
| **NZR-EMob** | Netznutzung für öffentliches Laden, inkl. „Modell 2“, bei dem Ladepunkte in einem virtuellen Bilanzierungsgebiet bilanziert werden |
| **Energy Sharing (§ 42c EnWG)** | Gemeinsame Nutzung von Erzeugung unter Teilnehmern über das öffentliche Netz |

## Fristen {#deadlines-fristen}

Die meisten Prozesse haben Fristen in **Werktagen**: Wochenenden und Feiertage zählen nicht,
und manche Feiertage unterscheiden sich je Bundesland. APERAK-Antworten haben kurze Fenster,
Anmeldungen brauchen Vorlauf, und MaBiS läuft in täglichen und monatlichen Takten. Eine
versäumte Frist hat wirtschaftliche Folgen. `mako-fristen` berechnet all das aus den Regeln
und dem Feiertagskalender.

## Zeitzone, Sommerzeit und Gastag {#time-the-hardest-easy-problem}

Die deutsche Energiewirtschaft läuft in der Zeitzone **Europe/Berlin**:

- Ein Tag hat im März **23 Stunden** und im Oktober **25 Stunden**; ein Tageslastgang hat
  also 92 oder 100 Viertelstunden, nicht 96.
- Der **Gastag** läuft von 06:00 bis 06:00 Uhr.
- Marktzeitreihen werden in UTC übertragen, aber in lokaler Zeit abgerechnet.

`metering` bildet diese Regeln in seinen Typen ab; kein Tag wird als 24 Stunden lang
angenommen.

## Formatversionen (FV) {#format-releases}

Der BDEW veröffentlicht jeweils im **April und Oktober** neue Formatversionen (FV2026-10,
FV2027-04, …). Eine Formatversion kann Segmente, Codes, Bedingungen und Prozesse ändern. Der
Stack folgt jeder Formatversion mit einem Release etwa vier Wochen später; siehe die
[Roadmap](@/docs/roadmap.de.md).
