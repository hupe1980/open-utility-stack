+++
title = "Architektur"
description = "Wie Open Utility Stack aufgebaut ist: Plattformen über Protokoll- und Bibliotheks-Crates, Sans-I/O-Kerne, Kopplung über veröffentlichte Versionen und CloudEvents."
weight = 20
updated = 2026-12-12
[extra]
group = "The stack"
+++

## Wie ist der Stack aufgebaut?

Oben stehen die Plattformen; sie setzen sich aus Protokoll-Crates zusammen, gruppiert
nach Domäne. Darunter liegen gemeinsame Schichten für Mengen, Geld und Sicherheit, die
allen Domänen dienen. Mitglieder hängen nur über veröffentlichte Versionen und
dokumentierte Events voneinander ab.

<figure class="diagram">
<pre>
 ┌─────────────────────────────────── PLATTFORMEN ─────────────────────────────────────┐
 │ mako  imsys  ems  fms           │              │             │ esales     fieldlink │
 │ flexpool  quartier  gridplan    │     emob     │    telco    │ konto      nameplate │
 │                                 │              │             │ trasse               │
 │ ──────── Energie ───────        │  E-Mobilität │    Telko    │ ── übergreifend ──   │
 └───────┬────────────────┬────────┴───────┬──────┴─────────┬───┴────────────┬─────────┘
         │                │                │                │                │
 ┌───────▼──────┐ ┌───────▼──────┐ ┌───────▼──────┐ ┌───────▼──────┐ ┌───────▼──────┐
 │ Marktkomm.   │ │ Geräte &     │ │ Netz & Feld  │ │ Laden &      │ │ Telekom      │
 │ edifact asx  │ │ Gebäude      │ │ iec61850     │ │ Roaming      │ │ wbci spri    │
 │ rubo4e       │ │ eebus s2 …   │ │ gridflow …   │ │ iso15118 …   │ │ tmf mediation│
 └───────┬──────┘ └───────┬──────┘ └───────┬──────┘ └───────┬──────┘ └───────┬──────┘
         └────────────────┴────────────────┼────────────────┴────────────────┘
                    ┌──────────────────────▼──────────────────────┐
                    │ Mengen: metering · meterstore               │
                    │ Geld & Buchung: billing · en16931 · sepa    │
                    │                 · doubleentry · datev       │
                    │ Sicherheit: utility-pki                     │
                    └─────────────────────────────────────────────┘
</pre>
<figcaption>Plattformen setzen sich aus Protokoll-Crates zusammen. Die Schichten für Mengen, Geld und Sicherheit teilen sich alle Domänen. esales, fieldlink, konto, nameplate und trasse dienen allen drei.</figcaption>
</figure>

## Bausteine: Protokoll-Crates, Fachbibliotheken, Plattformen

**Protokoll-Crates** implementieren je einen Standard: ein Leitungsformat, eine
Zustandsmaschine, eine Konformitätssuite. Sie haben **Sans-I/O-Kerne**: Die
Protokolllogik nimmt Bytes und Ereignisse entgegen und erzeugt Bytes und Ereignisse,
ohne Sockets, Threads oder Uhren im Inneren. Derselbe Kern läuft:

- auf einem Mikrocontroller (`no_std`, oft ohne Allokator: `matter-kit`,
  `dlms-cosem-kit`, `iso15118`);
- in einem Tokio-Dienst mit rustls (`ocpp-kit`, `eebus`, `openadr`);
- im Browser über WebAssembly (der Validator von `mako`, die Prüfung von `ocmf`);
- unter einem Fuzzer oder in einem Differenztest gegen eine andere Implementierung.

**Fachbibliotheken** enthalten die Regeln, die kein Leitungsformat sind: exakte Mengen
(`metering`), Rechnungsarithmetik (`billing`), das E-Rechnungsmodell (`en16931`),
Zahlungsdateien (`sepa`), das Hauptbuch (`doubleentry`). Sie sind reine Funktionen über
exakten Typen.

**Plattformen** sind einsatzfähige Systeme für eine Marktrolle: eine Reihe von Diensten
(Daemons) mit einer Datenbank, einem Arbeitsplatz für Sachbearbeiter, einem
Kundenportal, einer Nachweiskette und in den meisten Fällen einer MCP-Schnittstelle für
kontrollierte Assistenten.

## Wie hängen die Teile voneinander ab?

1. **Nur über veröffentlichte Versionen.** Mitglieder hängen über Versionen auf
   crates.io voneinander ab, nie über Git- oder Pfadabhängigkeiten auf main. Ein
   Versorger kann ein Mitglied aktualisieren, ohne den Rest neu zu bauen.
2. **Zur Laufzeit nur über dokumentierte Schnittstellen.** Plattformen sprechen über
   dokumentierte APIs und Events miteinander. Sie teilen sich nie eine Datenbank.
3. **CloudEvents zwischen Plattformen.** Plattformen senden CloudEvents mit
   veröffentlichten JSON-Schemas; die [Versionsmatrix](@/docs/matrix.de.md) zeigt,
   welche. Die Regeln, denen jede Schnittstelle folgt (Zuständigkeit für Contracts, das
   CloudEvents-Profil, die Client-Referenz und Idempotenz, Autonomiestufen), stehen unter
   [Konventionen](@/docs/conventions.de.md). Die Rollenverträge (Aufträge,
   Produktlebenszyklus, bewertete Entgelte, Rechnungen, Termine, Löschung, der
   Flexibilitätsmarkt) liegen als Daten im Katalog `contracts/` des Dachprojekts. Jede
   Plattform baut ihre Umschläge in ihren eigenen Diensten; keine veröffentlichte Crate
   kennt den Stack.
4. **Abweichungen sind sichtbar.** `just check` listet jedes Mitglied auf, das von einer
   älteren Minor-Version eines anderen Mitglieds abhängt. Siehe die
   [Versionsmatrix](@/docs/matrix.de.md).

## Wie die Architektur die Anforderungen erfüllt

| Anforderung ([Hintergrund](@/docs/background.de.md)) | Antwort der Architektur |
|---|---|
| Zusammensetzbar, nicht monolithisch | Plattformen und Crates werden unabhängig veröffentlicht; Schnittstellen sind Protokolle und Events |
| Regulierung als getesteter Code | Regulatorische Regeln liegen in Fachbibliotheken mit Fundstellen; Formatprofile sind importierte Daten, kein handgeschriebener Code |
| Exakt durch Konstruktion | Dezimal- und Ganzzahltypen für Energie und Geld; Kalendertypen für Europe/Berlin; CI-Prüfungen gegen Gleitkommazahlen |
| Vom Gerät bis zum Hauptbuch | Ein Stack reicht vom Geräteprotokoll bis zur doppelten Buchung, sodass der Nachweis dem Wert folgen kann |
| Nachweise überall | Signierte Journale, OCMF-Belege, Hauptbuch als Merkle-Log, Entscheidungsprotokolle für jede Steuerhandlung |
| Offen und überprüfbar | Alles unter MIT OR Apache-2.0, Konformitätssuiten öffentlich, unbewiesene Punkte gekennzeichnet |

## Wie KI-Assistenten kontrolliert werden

Mehrere Plattformen stellen ihre Operationen als **MCP-Tools** (Model Context Protocol)
bereit; mako allein hat mehr als 200 in 11 Diensten. Assistenten nutzen sie auf einer
dauerhaften, wiederabspielbaren, richtliniengesteuerten Agenten-Laufzeit, in der das
Journal der maßgebliche Plan ist. Jede Operation erklärt ihre **Autonomiestufe**, und
die Laufzeit setzt sie durch. Die meisten Tools lesen, prüfen und
*schlagen vor*, zum Beispiel eine Antwort auf eine abgelehnte Nachricht oder eine
Korrektur zu einem Klärfall, und eine Person mit der passenden Rolle *entscheidet*. Ein
Assistent handelt allein nur bis zu der Stufe, die eine Operation erklärt, einen
fachlichen Schritt nur innerhalb eines Rahmens, den eine Person freigegeben hat
([Konventionen](@/docs/conventions.de.md), AUT-1 bis AUT-6). Jeder Schritt ist
wiederabspielbar.

## Sicherheitsmodell

- `#![forbid(unsafe_code)]` in Bibliotheks-Crates; wo eines `unsafe` braucht, ist es
  standardmäßig verboten und nur an eng begrenzten Stellen mit schriftlicher Begründung
  erlaubt. Abhängigkeiten werden mit `cargo deny` geprüft.
- Decoder für nicht vertrauenswürdige Eingaben werden gefuzzt und gegen feindliche
  Eingaben begrenzt.
- TLS standardmäßig über rustls; branchenspezifische PKI, wo vorgeschrieben (BDEW-AS4-
  Zertifikate, BSI TR-03109 Brainpool, Plug & Charge).
- Bedrohungsmodelle je Mitglied (`THREAT_MODEL.md`); SBOMs je Release in CycloneDX ≥ 1.6
  oder SPDX ≥ 3.0.1 (BSI TR-03183-2).
