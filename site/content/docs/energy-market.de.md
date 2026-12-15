+++
title = "Der deutsche Energiemarkt"
description = "So funktioniert die Marktkommunikation Strom und Gas: Marktrollen, MaLo- und MeLo-ID, EDIFACT und PIDs, AS4, GPKE und WiM, Fristen und Formatversionen."
weight = 11
updated = 2026-12-15
[extra]
group = "Background"
short = "Deutscher Energiemarkt"
+++

Die Marktkommunikation (MaKo) im deutschen Strom- und Gasmarkt besteht aus standardisierten
Nachrichten zwischen Marktrollen, jeweils gebunden an einen Geschäftsprozess und eine Frist:
ein Lieferantenwechsel, eine Zählerablesung, eine Netznutzungsrechnung. Die Plattform `mako`
setzt sie um.

## Welche Marktrollen gibt es? {#market-roles}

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

Ein Stadtwerkskonzern hält oft mehrere Rollen. Die Entflechtung verlangt, dass sie dieselben
Marktprozesse nutzen wie fremde Marktpartner.

## Wie werden Lokationen und Marktpartner identifiziert? {#locations-and-identifiers}

| Identifikator | Bedeutung | Beispiel |
|---|---|---|
| **MaLo-ID** (Marktlokation) | Wo Energie geliefert oder eingespeist wird, die kaufmännische Sicht; 11 Stellen mit Prüfziffer | Die Lieferstelle eines Haushalts |
| **MeLo-ID** (Messlokation) | Wo Energie gemessen wird, die physische Sicht; 33 Zeichen | Ein Zähler |
| **NeLo-ID** (Netzlokation) | Die Seite des Netzanschlusses | Netzentgeltabrechnung |
| **TR-ID / SR-ID** | Technische und steuerbare Ressourcen | §-14a-Geräte, Redispatch |
| **Marktpartner-ID** (BDEW-/DVGW-Codenummer) | Ein Marktteilnehmer | Absender und Empfänger einer Nachricht |
| **EIC** | European Energy Identification Code | Bilanzierungsgebiete, ÜNB |
| **OBIS** | Eine Messgröße an einem Zähler | 1-0:1.8.0 = Wirkarbeit Bezug |

`rubo4e` validiert sie als typisierte Werte, einschließlich Prüfziffern.

## Welche Nachrichten werden ausgetauscht? EDIFACT, MIG, AHB und PIDs {#messages-edifact-guides-and-prufidentifikatoren}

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

`edifact` liest und schreibt die Syntax. `edi-energy` liest die BDEW-Leitfäden und validiert
jede Nachricht gegen den MIG und die AHB-Bedingungen ihres PID.

## Wie werden Nachrichten übertragen? {#transport-as2-as4-and-what-comes-next}

- **AS4** (OASIS ebMS 3) ist seit April 2024 Pflicht für Strom und seit April 2025 für Gas;
  das BDEW-**AS4-Profil 1.2** gilt seit dem 1. Oktober 2026. AS4 bringt signierte und
  verschlüsselte Nachrichten, Empfangsbestätigungen und Zertifikate aus der PKI der
  Energiewirtschaft.
- **API-Webdienste** decken neben EDIFACT zwei Anwendungen im Strom ab: die Identifikation
  einer Marktlokation und die Steuerung von Smart-Meter-Geräten. Die Mitteilung Nr. 58 der
  BNetzA belässt UTILTS und die anderen Formate in EDIFACT.

`asx` setzt AS4 mit dem BDEW-Profil um, dazu AS2; makod in `mako` betreibt das Gateway mit
gegenseitigem TLS. `energy-api` setzt die Webdienste um.

## Welche Marktprozesse gibt es? {#processes}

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

## Wie funktionieren Fristen? {#deadlines-fristen}

Die meisten Fristen zählen **Werktage**: Wochenenden und Feiertage zählen nicht, und manche
Feiertage unterscheiden sich je Bundesland. APERAK-Antworten haben kurze Fenster, Anmeldungen
brauchen Vorlauf, und MaBiS läuft in täglichen und monatlichen Takten. `mako-fristen` berechnet
sie aus den Regeln und dem Feiertagskalender.

## Warum hat ein Tag nicht immer 24 Stunden? {#time-the-hardest-easy-problem}

Die deutsche Energiewirtschaft läuft in der Zeitzone **Europe/Berlin**:

- Ein Tag hat im März **23 Stunden** und im Oktober **25 Stunden**; ein Tageslastgang hat
  also 92 oder 100 Viertelstunden, nicht 96.
- Der **Gastag** läuft von 06:00 bis 06:00 Uhr.
- Marktzeitreihen werden in UTC übertragen, aber in lokaler Zeit abgerechnet.

`metering` bildet diese Regeln in seinen Typen ab.

## Was ist eine Formatversion (FV)? {#format-releases}

Formatversionen gelten jeweils ab **1. April und 1. Oktober** und können Segmente, Codes,
Bedingungen und Prozesse ändern. Nicht jeder Termin bringt eine: Zum 1. April 2027 ändert sich
kein EDIFACT-Format (Mitteilung Nr. 58 der BNetzA). Die Termine stehen im
[regulatorischen Kalender](@/docs/roadmap.de.md).
