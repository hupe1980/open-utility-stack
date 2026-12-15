+++
title = "Technische Prinzipien und Qualitätsstufen"
description = "Die sechs technischen Prinzipien von Open Utility Stack und die Stufen Bronze, Silber und Gold, die zeigen, wie weit jedes Mitglied erprobt ist."
weight = 24
updated = 2026-12-15
[extra]
group = "The stack"
data = "quality"
short = "Prinzipien & Qualität"
+++

Jedes Mitglied von Open Utility Stack folgt sechs technischen Prinzipien, und drei
Qualitätsstufen, Bronze, Silber und Gold, sagen, wie weit ein Mitglied erprobt ist. Die
Tabelle am Ende zeigt, wo jedes Mitglied steht.

## Welche technischen Prinzipien gelten? {#technische-prinzipien}

### Exakt von Grund auf
Energie und Geld sind nie Gleitkommawerte. Mengen sind exakte Dezimalzahlen oder ganze
Zahlen in der kleinsten Einheit; Rechnungen, die überlaufen können, werden geprüft.
Kalendertypen wissen, dass ein deutscher Tag 23, 24 oder 25 Stunden hat und der Gastag
um 06:00 Uhr beginnt. Die Stufe Silber verlangt eine CI-Prüfung, die fehlschlägt, sobald
ein Gleitkommatyp auftaucht.

### Sans-I/O-Kerne
Ein Protokoll ist ein Zustandsautomat, kein Socket. Kerne nehmen Bytes und Ereignisse
entgegen und geben Bytes und Ereignisse aus. Das macht sie portabel (Mikrocontroller,
Server, Browser), deterministisch und vollständig testbar.

### Regulierung, mit Quelle
Eine Regel aus einer Vorschrift nennt ihre Quelle: die Festlegung, die Klausel, die
AHB-Tabelle, die PDF-Seite. Wo Lizenzen es erlauben, werden die Zitate gegen die
Quelldokumente geprüft, sodass Prüfer, Auditoren oder Regulierer den Code mit dem Gesetz
abgleichen können.

### Nachweis statt Behauptung
Jedes Mitglied sagt, was nachgewiesen ist und was nicht. Nachweis heißt:
Konformitätstests, Interoperabilitätserklärungen (PICS), Differenztests gegen unabhängige
Implementierungen (etwa EVerest, Josev, exificient, Gurux, chip-tool, rs-matter,
libIEC61850, lib60870, pandapower), Fuzzing, Mutationstests und echte Gegenstellen. „Vor
1.0“ und „nicht gegen eine Gegenstelle getestet“ bleiben auf der Seite, bis ein Artefakt
sie widerlegt.

### Nachvollziehbare Spuren
Betriebsabläufe hinterlassen Nachweise, die ein Dritter prüfen kann: signierte Messwerte,
signierte Ereignisjournale mit externen Zeugen, ein Hauptbuch auf einem Merkle-Log nach
RFC 6962, ein Entscheidungsprotokoll je Steuerhandlung.

### Menschen entscheiden
Assistenten laufen auf einer kontrollierten Laufzeit mit Richtlinien, dauerhaften
Journalen und Wiederholbarkeit. Sie bereiten vor, prüfen und schlagen vor; eine Person
mit der passenden Rolle entscheidet. Ein Assistent handelt allein nur bis zu der Stufe,
die eine Operation erklärt, und einen Geschäftsschritt nur innerhalb eines Rahmens, den
eine Person freigegeben hat ([Konventionen](@/docs/conventions.de.md#autonomy-levels),
AUT-1 bis AUT-6). Jede maßgebliche Berechnung wird neu gerechnet, bevor sie wirksam wird.

## Was bedeuten Bronze, Silber und Gold? {#qualitatsstufen-bronze-silber-gold}

Jedes Kriterium lässt sich am Repository eines Mitglieds prüfen. `just matrix` bewertet
Bronze für jedes Mitglied; die Tabelle unten zeigt das Ergebnis.

| Stufe | Bedeutung | Kriterien |
|---|---|---|
| **Bronze** | Verlässlich als Abhängigkeit | `forbid(unsafe_code)` in Bibliotheks-Crates oder begrenztes `unsafe`, jeder Block begründet · `cargo deny` eingerichtet · MSRV angegeben · MIT OR Apache-2.0 · CHANGELOG · Sicherheitskontakt oder Bedrohungsmodell · keine Versionsabweichung innerhalb des Stacks · eine Dokumentationsseite mit Abschnitt zum Stand |
| **Silber** | Durch mehr als sich selbst belegt | Fuzzing jedes Decoders für nicht vertrauenswürdige Eingaben · Prüfung auf exakte Arithmetik · Konformitätstests oder PICS · Differenztests gegen eine unabhängige Implementierung · SBOM (CycloneDX ≥ 1.6 oder SPDX ≥ 3.0.1, wie BSI TR-03183-2 es verlangt) und Herkunftsnachweis zu jedem Release · Klauselzitate für regulatorische Regeln |
| **Gold** | In der Praxis bewährt | Von einer Gegenstelle unterzeichneter Interop-Bericht · veröffentlichter Mutations-Score · Produktiveinsatz durch eine andere Organisation · 1.0 mit Stabilitätszusage · zwei oder mehr Maintainer |

## Wie ist ein Mitglieds-Repository aufgebaut? {#aufbau-der-repositorys}

Die Mitglieds-Repositories teilen einen Aufbau. Die Regeln zwischen Plattformen stehen
unter [Konventionen](@/docs/conventions.de.md).

| Pfad | Enthält |
|---|---|
| `README.md` | Was es ist, wie man es ausprobiert, Stand |
| `site/` | Zola-Dokumentation unter `hupe1980.github.io/<repo>` |
| `CHANGELOG.md`, `SECURITY.md`, `THREAT_MODEL.md` | Releases, Meldewege, Bedrohungen |
| `justfile` | Jede Routineaufgabe als ein Befehl |
| `fuzz/`, `conformance/`, `benches/` | Nachweise, wo das Mitglied sie hat |
