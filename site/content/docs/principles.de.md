+++
title = "Prinzipien & Qualitätsstufen"
description = "Die sechs technischen Prinzipien, denen jedes Mitglied von Open Utility Stack folgt, und die Stufen Bronze, Silber und Gold, die zeigen, wie weit es erprobt ist."
weight = 24
updated = 2026-12-12
[extra]
group = "The stack"
data = "quality"
short = "Prinzipien & Qualität"
+++

Jedes Mitglied des Stacks folgt sechs technischen Prinzipien. Drei Qualitätsstufen,
Bronze, Silber und Gold, sagen, wie weit ein Mitglied erprobt ist; die Tabelle am Ende
dieser Seite zeigt, wo jedes Mitglied steht.

## Technische Prinzipien

### Exakt von Grund auf
Energie und Geld sind nie Gleitkommawerte. Mengen sind exakte Dezimalzahlen oder
ganze Zahlen in der kleinsten Einheit; Rechnungen, die überlaufen können, werden geprüft.
Kalendertypen wissen, dass ein deutscher Tag 23, 24 oder 25 Stunden haben kann und dass
der Gastag um 06:00 Uhr beginnt. Mitglieder, die mit Geld oder Energie umgehen, haben eine
CI-Prüfung, die fehlschlägt, sobald ein Gleitkommatyp auftaucht.

### Sans-I/O-Kerne
Ein Protokoll ist ein Zustandsautomat, kein Socket. Kerne nehmen Bytes und Ereignisse
entgegen und geben Bytes und Ereignisse aus. Das macht sie portabel (Mikrocontroller,
Server, Browser), deterministisch und vollständig testbar.

### Regulierung, mit Quelle
Eine Regel, die aus einer Vorschrift stammt, nennt ihre Quelle: die Festlegung, die
Klausel, die AHB-Tabelle, die PDF-Seite. Wo die Lizenzen es erlauben, werden die Zitate
gegen die Quelldokumente geprüft. So können Prüfer, Auditoren oder die Regulierungsbehörde
den Code mit dem Gesetz abgleichen.

### Nachweis statt Behauptung
Jedes Mitglied sagt offen, was nachgewiesen ist und was nicht. Nachweis heißt:
Konformitätstests, Interoperabilitätserklärungen (PICS), Differenztests gegen unabhängige
Implementierungen (EVerest, Josev, exificient, OpenSSL, Gurux, chip-tool, rs-matter …),
Fuzzing und Mutationstests sowie echte Gegenstellen. „Vor 1.0“ und „nicht gegen eine
Gegenstelle getestet“ bleiben auf der Seite, bis ein Artefakt sie widerlegt.

### Nachvollziehbare Spuren
Betriebsabläufe hinterlassen Nachweise, die ein Dritter prüfen kann: signierte Messwerte,
signierte Ereignisjournale mit externen Zeugen, ein Hauptbuch auf einem Merkle-Log nach
RFC 6962 und ein Entscheidungsprotokoll für jede Steuerhandlung.

### Menschen entscheiden
Assistenten laufen auf einer kontrollierten Laufzeitumgebung mit Richtlinien, dauerhaften
Journalen und Wiederholbarkeit. Sie bereiten vor, prüfen und schlagen vor; eine Person mit
der passenden Rolle entscheidet. Ein Assistent handelt nur bis zu der Stufe allein, die
ein Vorgang festlegt, und ein Geschäftsschritt nur innerhalb eines Rahmens, den eine Person
freigegeben hat ([Konventionen](@/docs/conventions.de.md), AUT-1 bis AUT-6). Jede maßgebliche Berechnung wird neu gerechnet, bevor
sie wirksam wird.

## Qualitätsstufen: Bronze, Silber, Gold

Jedes Kriterium lässt sich am Repository eines Mitglieds prüfen. `just check` bewertet die
Stufe Bronze für jedes Mitglied; die Tabelle am Ende dieser Seite zeigt das Ergebnis.

| Stufe | Bedeutung | Kriterien |
|---|---|---|
| **Bronze** | Verlässlich als Abhängigkeit | `forbid(unsafe_code)` oder wenige begrenzte `unsafe`-Blöcke, jeder mit Begründung · `cargo deny` grün · MSRV angegeben · MIT OR Apache-2.0 · CHANGELOG mit semver · Bedrohungsmodell und Sicherheitskontakt · keine Versionsabweichung innerhalb des Stacks · Dokumentation mit ehrlichem Status |
| **Silber** | Durch mehr als sich selbst belegt | Fuzzing jedes Decoders für nicht vertrauenswürdige Eingaben · Prüfung auf exakte Arithmetik · Konformitätstests oder PICS · Differenztests gegen eine unabhängige Implementierung · SBOM (CycloneDX ≥ 1.6 oder SPDX ≥ 3.0.1, wie BSI TR-03183-2 es verlangt) und Herkunftsnachweis zu jedem Release · Klauselzitate für regulatorische Regeln |
| **Gold** | In der Praxis bewährt | Von einer Gegenstelle unterzeichneter Interop-Bericht · veröffentlichter Mutations-Score · Produktiveinsatz durch eine andere Organisation · 1.0 mit Stabilitätszusage · zwei oder mehr Maintainer |

## Aufbau der Repositorys

Jedes Mitglieds-Repository hat denselben Aufbau, sodass der Wechsel zwischen ihnen
leichtfällt. Die Regeln zwischen den Plattformen stehen unter
[Konventionen](@/docs/conventions.de.md).

| Pfad | Enthält |
|---|---|
| `README.md` | Was es ist, wie man es ausprobiert, Status |
| `site/` | Zola-Dokumentation unter `hupe1980.github.io/<repo>` |
| `CHANGELOG.md`, `THREAT_MODEL.md`, `SECURITY.md` | Releases, Bedrohungen, Meldewege |
| `justfile`, `xtask/` | Jede Routineaufgabe als ein Befehl |
| `fuzz/`, `conformance/`, `benches/` | Nachweise |
