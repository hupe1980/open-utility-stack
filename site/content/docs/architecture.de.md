+++
title = "Architektur von Open Utility Stack"
description = "Wie Open Utility Stack aufgebaut ist: Plattformen über Protokoll- und Bibliotheks-Crates, Sans-I/O-Kerne, Kopplung über Versionen und CloudEvents."
weight = 20
updated = 2026-12-15
[extra]
group = "The stack"
short = "Architektur"
+++

Open Utility Stack ist geschichtet: oben die Plattformen, darunter Protokoll-Crates nach
Domäne, zuunterst gemeinsame Schichten für Mengen, Geld und Sicherheit. Mitglieder hängen
nur über veröffentlichte Versionen und dokumentierte Events voneinander ab.

## Wie ist der Stack aufgebaut?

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
 │ edifact asx  │ │ Gebäude      │ │ iec61850     │ │ Roaming      │ │ telco-interop│
 │ rubo4e …     │ │ eebus s2 …   │ │ gridflow …   │ │ iso15118 …   │ │ rutmf …      │
 └───────┬──────┘ └───────┬──────┘ └───────┬──────┘ └───────┬──────┘ └───────┬──────┘
         └────────────────┴────────────────┼────────────────┴────────────────┘
                    ┌──────────────────────▼──────────────────────┐
                    │ Mengen: metering · meterstore               │
                    │ Geld & Buchung: billing · en16931 · sepa    │
                    │                 · doubleentry · datev       │
                    │ Sicherheit: utility-pki                     │
                    └─────────────────────────────────────────────┘
</pre>
<figcaption>Plattformen setzen sich aus Protokoll-Crates zusammen. Mengen, Geld und Sicherheit teilen sich alle Domänen. esales, fieldlink, konto, nameplate und trasse dienen allen drei Domänen.</figcaption>
</figure>

## Was sind die Bausteine? {#bausteine-protokoll-crates-fachbibliotheken-plattformen}

| Baustein | Was er ist |
|---|---|
| **Protokoll-Crate** | Ein Standard: ein Leitungsformat, eine Zustandsmaschine, eine Konformitätssuite |
| **Fachbibliothek** | Regeln, die kein Leitungsformat sind, als reine Funktionen über exakten Typen: Mengen (`metering`), Rechnungsarithmetik (`billing`), die E-Rechnung (`en16931`), Zahlungsdateien (`sepa`), das Hauptbuch (`doubleentry`) |
| **Plattform** | Einsatzfähige Dienste (Daemons) für eine Marktrolle, mit Datenbank, Arbeitsplatz für Sachbearbeiter, Kundenportal, Nachweiskette und meist einer MCP-Schnittstelle für kontrollierte Assistenten |

Protokoll-Crates haben **Sans-I/O-Kerne**: Die Logik nimmt Bytes und Ereignisse entgegen
und erzeugt Bytes und Ereignisse, ohne Sockets, Threads oder Uhren im Inneren. Derselbe
Kern läuft:

- auf einem Mikrocontroller (`no_std`, oft ohne Allokator: `matter-kit`,
  `dlms-cosem-kit`, `sml-kit`);
- in einem Tokio-Dienst mit rustls (`ocpp-kit`, `eebus`, `openadr`);
- im Browser über WebAssembly (der Validator von `mako`, die Prüfung von `ocmf`);
- unter einem Fuzzer oder in einem Differenztest gegen eine andere Implementierung.

## Wie hängen die Teile voneinander ab?

1. **Nur über veröffentlichte Versionen.** Mitglieder hängen von Versionen auf crates.io
   ab, nie von Git- oder Pfadabhängigkeiten. Ein Mitglied lässt sich aktualisieren, ohne
   den Rest neu zu bauen.
2. **Zur Laufzeit nur über dokumentierte Schnittstellen.** Plattformen sprechen über
   dokumentierte APIs und Events und teilen sich nie eine Datenbank.
3. **CloudEvents zwischen Plattformen.** Events tragen veröffentlichte JSON-Schemas. Die
   Regeln jeder Schnittstelle (Zuständigkeit für Contracts, das CloudEvents-Profil,
   Idempotenz, Autonomiestufen) stehen unter [Konventionen](@/docs/conventions.de.md).
   Die Rollenverträge (Aufträge, Produktlebenszyklus, bewertete Entgelte, Rechnungen,
   Termine, Löschung, der Flexibilitätsmarkt) liegen als Daten im Contract-Katalog des
   Dach-Repositorys; siehe [Contracts](@/docs/contracts.de.md). Jede Plattform baut ihre
   Event-Umschläge in ihren eigenen Diensten.
4. **Abweichungen sind sichtbar.** `just check` listet jedes Mitglied, das von einer
   älteren Version eines anderen Mitglieds abhängt; siehe die
   [Versionsmatrix](@/docs/matrix.de.md).

## Wie erfüllt die Architektur die Anforderungen? {#wie-die-architektur-die-anforderungen-erfullt}

| Anforderung ([Hintergrund](@/docs/background.de.md)) | Antwort |
|---|---|
| Zusammensetzbar statt monolithisch | Plattformen und Crates erscheinen unabhängig; Schnittstellen sind Protokolle und Events |
| Regulierung als getesteter Code | Regeln liegen in Fachbibliotheken mit Fundstellen; Formatprofile sind importierte Daten, kein handgeschriebener Code |
| Exakt durch Konstruktion | Dezimal- und Ganzzahltypen für Energie und Geld; Kalendertypen für Europe/Berlin; CI-Prüfungen gegen Gleitkommazahlen |
| Vom Gerät bis zum Hauptbuch | Ein Stack vom Geräteprotokoll bis zur doppelten Buchung, sodass der Nachweis dem Wert folgt |
| Nachweise überall | Signierte Journale, OCMF-Belege, ein Hauptbuch als Merkle-Log, ein Entscheidungsprotokoll je Steuerhandlung |
| Offen und überprüfbar | MIT OR Apache-2.0, Konformitätssuiten öffentlich, unbewiesene Punkte gekennzeichnet |

## Wie werden KI-Assistenten kontrolliert? {#wie-ki-assistenten-kontrolliert-werden}

Mehrere Plattformen stellen ihre Operationen als **MCP-Tools** (Model Context Protocol)
bereit. Assistenten rufen sie auf agentplane auf, einer dauerhaften, nachspielbaren,
richtliniengesteuerten Laufzeit, deren Journal der maßgebliche Plan ist. Jede Operation
erklärt ihre **Autonomiestufe**, und die Laufzeit setzt sie durch. Die meisten Tools
lesen, prüfen und *schlagen vor* (eine Antwort auf eine abgelehnte Nachricht, eine
Korrektur zu einem Klärfall); eine Person mit der passenden Rolle *entscheidet*. Ein
Assistent handelt allein nur bis zur erklärten Stufe und einen fachlichen Schritt nur
innerhalb eines Rahmens, den eine Person freigegeben hat
([Konventionen](@/docs/conventions.de.md#autonomy-levels), AUT-1 bis AUT-6). Jeder
Schritt ist nachspielbar.

## Wie sieht das Sicherheitsmodell aus? {#sicherheitsmodell}

Die Sicherheitsregeln sind Teil der Qualitätsstufen unter
[Prinzipien](@/docs/principles.de.md), deren Tabelle das Bronze-Ergebnis jedes Mitglieds
zeigt.

- **Bronze:** kein `unsafe` in Bibliotheks-Crates (`forbid(unsafe_code)`, oder begrenzt
  und begründet, wo nötig); Abhängigkeiten mit `cargo deny` geprüft; ein
  Sicherheitskontakt oder Bedrohungsmodell.
- **Silber:** jeder Decoder für nicht vertrauenswürdige Eingaben gefuzzt; eine SBOM je
  Release in CycloneDX ≥ 1.6 oder SPDX ≥ 3.0.1 (BSI TR-03183-2), mit Herkunftsnachweis.
- TLS in den meisten Mitgliedern über rustls; branchenspezifische PKI, wo vorgeschrieben
  (BDEW-AS4-Zertifikate, BSI TR-03109 Brainpool, Plug & Charge).
