+++
title = "Erste Schritte mit Open Utility Stack"
description = "Eine Plattform-Demo starten, ein einzelnes Crate einbinden oder den Umbrella-Workspace einrichten, um die Versionsmatrix zu bauen und die Contracts zu prüfen."
weight = 2
updated = 2026-12-15
[extra]
group = "Start"
short = "Erste Schritte"
+++

Es gibt drei Einstiege: die Demo einer Plattform aus ihrem Repository starten, ein
einzelnes Crate in Ihr Projekt aufnehmen oder den Umbrella-Workspace klonen, um am Stack
als Ganzem zu arbeiten.

## Wie starte ich eine Plattform-Demo? {#eine-plattform-demo-starten}

Jede Demo startet aus dem Checkout ihrer Plattform. Alle Demodaten sind erfunden. Das
README sagt, was die Demo braucht (Docker, Rust oder beides); `just doctor` listet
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
| Vertrieb, Partner, Callcenter | esales | `just demo`, dann als **Innendienst** auf Port 9090 anmelden (noch nicht veröffentlicht) |
| Außendienst und Dienstleister | fieldlink | `just demo`: ein Beispiel-Stadtwerk auf http://127.0.0.1:8080/dev |
| Installierte Geräte und Eichfristen | nameplate | `just demo`: nameplate neben fieldlink, der Desk auf Port 8080 |
| Kundenkonten und Rechnungen | konto | `just portal`: Haushalts- und Gemeinschaftsrechnungen im Speicher; oder `just demo` in Docker |
| Netzpläne, GIS | trasse | `cargo install --locked --git https://github.com/hupe1980/trasse trasse`, dann `trasse demo --open` |

## Wie nutze ich ein einzelnes Crate? {#ein-einzelnes-crate-nutzen}

Jedes Crate funktioniert ohne Plattform:

```sh
cargo add ocpp-kit   # OCPP 1.6J, 2.0.1 and 2.1
cargo add eebus      # SHIP and SPINE
cargo add edifact    # EDIFACT (ISO 9735)
cargo add metering   # exact German metering quantities
```

Die Feature-Flags stehen in der Dokumentation des jeweiligen Crates. Viele haben einen
`no_std`-Kern mit optionalen Features für `std`, Tokio und TLS.

## Wie richte ich den Umbrella-Workspace ein? {#den-umbrella-workspace-einrichten}

Das Umbrella-Repository enthält das Manifest (`stack.toml`), die Contracts, das Skript,
das die ausgecheckten Mitglieder liest, und diese Website. Klonen Sie jedes Mitglied,
das Sie brauchen, daneben in einen Ordner mit seinem Namen; `just matrix` liest die
vorhandenen.

Voraussetzungen: Python 3.11+, [`just`](https://just.systems),
[`zola`](https://www.getzola.org) und für die Contracts [`uv`](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/hupe1980/open-utility-stack
cd open-utility-stack
just matrix     # read every member, write site/data/matrix.json, print drift
just check      # the same, exit 1 on drift, a dependency violation or a calendar error
just contracts  # check every contract schema, example and refused case
just status     # branch, dirty state and last commit of every member
just serve      # this site on http://127.0.0.1:1111
```

`just matrix` liest die Mitglieder nur: Version, Commits, Rust-Zeilen, Tests und jede
Abhängigkeit von einem anderen Mitglied mit ihrer Versionsanforderung. Die
[Versionsmatrix](@/docs/matrix.de.md) zeigt das Ergebnis.
