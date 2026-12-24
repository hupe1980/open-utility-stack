+++
title = "Erste Schritte mit Open Utility Stack"
description = "Einstieg in Open Utility Stack: eine Plattform-Demo starten, eine einzelne Rust-Crate einbinden oder den Umbrella-Workspace für die Versionsmatrix einrichten."
weight = 2
updated = 2026-12-24
[extra]
group = "Start"
short = "Erste Schritte"
+++

Es gibt drei Einstiege: die Demo einer Plattform aus ihrem Repository starten, eine
einzelne Crate in Ihr Projekt aufnehmen oder den Umbrella-Workspace klonen, um am Stack
als Ganzem zu arbeiten.

## Wie starte ich eine Plattform-Demo? {#eine-plattform-demo-starten}

Jede Demo startet aus dem Checkout ihrer Plattform; alle Demodaten sind erfunden. Das
README sagt, was die Demo braucht (Docker, Rust oder beides), und `just doctor` listet
fehlende Werkzeuge.

| Sie arbeiten in … | Plattform | Starten |
|---|---|---|
| Lieferung, Netz- oder Messstellenbetrieb | mako | `just demo`: veröffentlichte Images, mit Daten befüllt, der Desk auf Port 8000; ohne Rust. Oder der [Validator im Browser](https://hupe1980.github.io/mako/validator/) |
| Smart-Meter-Gateway-Administration | imsys | `just demo`: der Desk mit zwei simulierten Gateways und ihren Zählern |
| Energie in Haushalt, Gebäude oder Liegenschaft | ems | `cargo run -p hemsd -- demo` (Haushalt, Port 8080), `-p bemsd` (Gebäude) oder `-p cemsd` (Industrie); oder der [Solarsimulator](https://hupe1980.github.io/ems/solar-charging/) |
| Netzbetrieb (§ 14a) | fms | `just demo`: der Leitstand auf Port 8787; aus den Quellen `cargo run --locked --release -p fmsd -- serve --demo feeder-trends --port 0` |
| Netzplanung | gridplan | `cargo install gridplan --locked`, dann `gridplan demo` |
| Aggregator, virtuelles Kraftwerk | flexpool | `just demo`: ein nachgespielter Markttag, 400 Anlagen in zwei Pools, der Desk auf Port 8380 |
| Elektromobilität | emob | `just demo`: sieben Dienste, drei simulierte OCPP-Ladestationen, eine lokale OCPI-Gegenstelle |
| Glasfaser und Telekommunikation | telco | `just demo`: ein Jahr Rechnungen, der Desk auf Port 9400 |
| Außendienst und Dienstleister | fieldlink | `just demo`: ein Beispiel-Stadtwerk auf http://127.0.0.1:8080/dev |
| Installierte Geräte und Eichfristen | nameplate | `just demo`: nameplate neben fieldlink, der Desk auf Port 8080 |
| Kundenkonten und Rechnungen | konto | `just portal`: Haushalts- und Gemeinschaftsrechnungen im Speicher; oder `just demo` in Docker |

## Wie nutze ich eine einzelne Crate? {#ein-einzelnes-crate-nutzen}

Jede Crate funktioniert ohne Plattform:

```sh
cargo add ocpp-kit   # OCPP 1.6J, 2.0.1 and 2.1
cargo add eebus      # SHIP and SPINE
cargo add edifact    # EDIFACT (ISO 9735)
cargo add metering   # exact German metering quantities
```

Die Feature-Flags stehen in der Dokumentation der jeweiligen Crate. Viele haben einen
`no_std`-Kern mit optionalen Features für `std`, Tokio und TLS.

## Wie richte ich den Umbrella-Workspace ein? {#den-umbrella-workspace-einrichten}

Das Umbrella-Repository enthält das Manifest (`stack.toml`), die Contracts, das Skript,
das die ausgecheckten Mitglieder liest, und diese Website. Klonen Sie die Mitglieder,
die Sie brauchen, daneben, jedes in einen Ordner mit seinem Namen; `just matrix` liest
die vorhandenen.

Voraussetzungen: Python 3.11+, [`just`](https://just.systems),
[`zola`](https://www.getzola.org) und für die Contracts [`uv`](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/hupe1980/open-utility-stack
cd open-utility-stack
just matrix     # read every member, write site/data/matrix.json, print drift
just check      # schreibt nichts; Exit 1 bei Abweichung, Abhängigkeitsverstoß oder Kalenderfehler
just contracts  # check every contract schema, example and refused case
just status     # branch, dirty state and last commit of every member
just serve      # this site on http://127.0.0.1:1111
```

`just matrix` liest die Mitglieder nur: Version, Commits, Rust-Zeilen, Tests und jede
Abhängigkeit von einem anderen Mitglied mit ihrer Versionsanforderung. Die
[Versionsmatrix](@/docs/matrix.de.md) zeigt das Ergebnis.
