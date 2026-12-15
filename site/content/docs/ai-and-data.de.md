+++
title = "KI und Daten"
description = "Wie Open Utility Stack KI und Daten nutzt: Modelle schlagen vor, Regeln prüfen, Menschen entscheiden; Modelle gemessen; Prognosen bewertet; ein Lakehouse."
weight = 28
updated = 2026-12-15
[extra]
group = "The stack"
short = "KI & Daten"
+++

Der Stack setzt KI dort ein, wo sie liest, was Regeln nicht lesen (eine Frage in eigenen Worten,
einen unbekannten Export, das Foto eines Typenschilds), und hält jede Rechnung, jede Grenze und
jede Frist in deterministischem Code. Es gelten vier Regeln:

1. **Was abgerechnet und entschieden wird, rechnet Code nach Regel.** Preise, Mengen, Grenzen,
   Rechnungen und Fristen kommen aus Code, der seine Vorschrift zitiert. Ein Modell darf sie
   vorschlagen oder erklären; bevor etwas wirkt, rechnet der Kern nach
   ([Konventionen](@/docs/conventions.de.md#autonomy-levels), AUT-5).
2. **Ein Modell schlägt vor, Regeln prüfen, ein Mensch entscheidet.** Jeder Vorschlag kommt in
   fester Form und durchläuft dieselben Prüfungen wie jede andere Eingabe.
3. **Ein Modell wird gemessen, bevor es eingesetzt wird,** an veröffentlichten Testsätzen mit
   Schwellen, und die Ergebnisse werden veröffentlicht, Fehlschläge eingeschlossen.
4. **Ihre Daten bleiben, wo Sie sie haben.** Ein Modell kann im eigenen Rechenzentrum laufen;
   ohne Modell fehlen nur die Vorschläge.

## Wo läuft KI heute?

| Wo | Was die KI tut | Was sie ehrlich hält |
|---|---|---|
| **nameplate**, das Zählerregister | Macht aus einer Frage eine Abfrage, aus einem unbekannten ERP-Export ein Importprofil, aus einer Bauart eine Zeile der Eichtabelle, aus einem Foto die Felder eines Typenschilds | Abfrageparser, vollständiger Import und die Regeln des Registers prüfen jeden Vorschlag; geschrieben wird erst, wenn ein Mensch annimmt |
| **telco**, Glasfaserabrechnung | Erklärt, warum eine Rechnungszeile kostet, was sie kostet, und entwirft eine Antwort an den Kunden | Regeln rechnen die Zeile nach und zitieren Tarifregel, Vertragsdatum oder Nutzung hinter jeder Aussage; ein Entwurf mit einer Zahl, die die Erklärung nicht trägt, wird zurückgehalten |
| **Jede Plattform mit MCP-Tools** | Assistenten lesen, prüfen und schlagen vor, über die eigenen Operationen der Plattform | Jede Operation erklärt ihre Autonomiestufe; die Laufzeit setzt sie durch, und das Modell sieht kein Tool über seiner Stufe |
| **agentplane**, die Agentenlaufzeit | Führt Agenten dauerhaft und wiederholbar aus | Ein hashverkettetes Journal ist der maßgebliche Plan; ein Policy-Gate entscheidet jeden Aufruf |

## Wie werden Modelle gemessen?

**nameplate** bewertet jedes Modell an vier veröffentlichten Testsätzen: 200 Fragen,
500 Zählerbauarten, 5 ERP-Exportdialekte und 300 gerenderte Typenschilder, mit Schwellen von 90
bis 99 %. Am 15. Dezember 2026 bestanden zwei lokal betriebene offene Modelle keinen davon; das
bessere erreichte 36 %, 55 %, 0 % und 59 %. Die Funktionen bleiben hinter den Regeln, und jedes
Ergebnis ist veröffentlicht, Fehlschläge eingeschlossen
([nameplate: KI-Vorschläge](https://hupe1980.github.io/nameplate/docs/ai/)).

**fms** vergleicht seine Day-Ahead-Prognose für Abgänge mit Chronos-2 und den Baselines von
`probcast` auf den FeederBW-Daten, mit gepaarten 95-%-Intervallen. Auf zehn zurückgehaltenen
Abgängen mit demselben Wetter liegt es beim Weighted Interval Score gleichauf mit Chronos-2 und
an der Tagesspitze vorn.

Das Muster für jede KI-Funktion: zuerst eine Regelversion, ein Modell nur dort, wo es auf
denselben Tests besser abschneidet.

## Welche Bausteine arbeiten mit Netzdaten?

| Baustein | Was er mit Daten tut |
|---|---|
| `gridflow` | Lastfluss für Verteilnetze, vierleitig und unsymmetrisch, und **Zustandsschätzung**: gewichtete kleinste Quadrate aus Smart-Meter- und Abgangsmessungen, mit Erkennung fehlerhafter Messwerte |
| `gridplan` | Zieht Hunderte möglicher Zukünfte aus Wärmepumpen, Autos und Solar je Straße und zeigt, welche Straßen in welchem Jahr halten |
| `probcast` | **Probabilistische Prognosen und wie man sie bewertet:** Quantile, konforme Kalibrierung, echte Bewertungsregeln (Pinball-Loss, WIS), Abdeckung der Intervalle, Spitzenalarme, gepaarte Vergleiche, Baselines |
| `pipegrid` | Findet Stunde für Stunde über ein Jahr die niedrigste Vorlauftemperatur, bei der ein Wärmenetz noch jeden Abnehmer versorgt, und welcher Abnehmer sie bestimmt |
| `utilnet` | Ein Netzmodell, in dem jede Verbindung sagt, **woher sie bekannt ist**: erfasst oder mit Beleg geschlossen; Wege, Ringe und die Kunden, die ein Schnitt trifft |
| `geopkg` | GeoPackage in reinem Rust: liest, ändert, erzeugt und prüft die Dateien und schreibt die Änderungssätze, mit denen QGIS und geodiff abgleichen; geprüft gegen SQLite, GDAL und geodiff |

## Was gehört zur Datenplattform?

Mess- und Marktdaten gehören dem Versorger. Die Datenbausteine halten sie abfragbar und
kontrolliert, auf Infrastruktur, die der Versorger selbst betreibt:

| Baustein | Rolle |
|---|---|
| `meterstore` | Messzeitreihen: aktuelle Werte in PostgreSQL, abgerechnete Historie in Apache Iceberg, eine SQL-Abfrage über beide |
| `chronix` | Eine eingebettete Zeitreihendatenbank mit eingebauter Analyse |
| `rustcdc` (experimentell) | Change Data Capture aus PostgreSQL, MySQL, SQL Server und weiteren hinter einer Schnittstelle |
| `krafka`, `schemreg` | Client für Apache Kafka und für Schema-Registries, für Ereignisströme |
| `rustberg` (experimentell) | Ein Iceberg-Katalog, der Zeilen- und Spaltenbeschränkungen mit Cedar-Policy bei jeder Anfrage durchsetzt |
| `berglens` (experimentell) | Lesender, kontrollierter SQL-Zugriff auf Iceberg, mit Kennzahlen und Qualitätsprüfungen nach Datenvertrag |
| `rustlineage` (experimentell) | OpenLineage für Rust: woher jede Tabelle stammt |
| `dataspace` | Das Eclipse Dataspace Protocol, um Daten unter Vertrag zu teilen |
| `factlog` | Ein signiertes, hashverkettetes Journal entschiedener Fakten; ein einzelner Datensatz lässt sich mit einem RFC-9162-Beweis gegen einen signierten Checkpoint belegen |

## Wo laufen Modelle?

Das Modell ist Konfiguration, keine Abhängigkeit. nameplate nimmt einen gehosteten Anbieter oder
ein Modell im eigenen Rechenzentrum (Ollama, vLLM), adressiert per URL; agentplane verbindet sich
ebenso mit einem lokalen Modell. Ereignisse mit personenbezogenen Daten sagen das in jedem
Umschlag (`dataclassification`, `dataregulation`; [Konventionen](@/docs/conventions.de.md)),
damit eine Pipeline sie von einem Modell fernhalten kann.
