+++
title = "Erste Schritte"
description = "So klonen Sie den Workspace von Open Utility Stack, erzeugen die Versionsmatrix, prüfen die Contracts und starten eine Plattform-Demo oder ein einzelnes Crate."
weight = 2
updated = 2026-12-12
[extra]
group = "Start"
short = "Erste Schritte"
+++

Um Open Utility Stack auszuprobieren, starten Sie die Demo einer Plattform aus deren
eigenem Repository oder fügen Ihrem Projekt ein einzelnes Crate hinzu. Wenn Sie am Stack als
Ganzem arbeiten, klonen Sie den Umbrella-Workspace und daneben die Mitglieder, die Sie brauchen.

## Den Umbrella-Workspace einrichten

Das Umbrella-Repository enthält das Manifest (`stack.toml`), die Contracts, ein Skript,
das die ausgecheckten Mitglieder liest, und diese Website. Klonen Sie jedes Mitglied,
das Sie brauchen, daneben in einen Ordner mit seinem Namen. `just matrix` liest die
Mitglieder, die vorhanden sind.

Sie brauchen Python 3.11 oder neuer, [`just`](https://just.systems),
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

`just matrix` liest die Mitglieds-Repositories nur: Version, Zahl der Commits,
Rust-Zeilen, Zahl der Tests und jede Abhängigkeit von einem anderen Mitglied mit ihrer
Versionsanforderung. Die [Versionsmatrix](@/docs/matrix.de.md) zeigt das Ergebnis.

## Eine Plattform-Demo starten

Jede Plattform startet ihre Demo aus ihrem eigenen Checkout. Beginnen Sie mit der, die
Ihrer Rolle am nächsten ist.

| Sie arbeiten in … | Plattform | Starten |
|---|---|---|
| Lieferung, Netz- oder Messstellenbetrieb | mako | `just demo`: die veröffentlichten Images, mit Daten befüllt, der Desk auf Port 8000; ohne Rust. Ohne Installation: der [Validator im Browser](https://hupe1980.github.io/mako/validator/) |
| Smart-Meter-Gateway-Administration | imsys | `just demo`: der befüllte Desk mit zwei simulierten Gateways und ihren Zählern |
| Energie in Haushalt, Gebäude oder Liegenschaft | ems | `cargo run -p hemsd -- demo` (Haushalt, Port 8080), `cargo run -p bemsd -- demo` (Gebäude) oder `cargo run -p cemsd -- demo` (Industrie); oder der [Solarsimulator](https://hupe1980.github.io/ems/solar-charging/) im Browser |
| Netzbetrieb (§ 14a) | fms | `just demo`: der Leitstand auf einem nachgespielten Abgang, Port 8787; aus den Quellen: `cargo run --locked --release -p fmsd -- serve --demo feeder-trends --port 0` |
| Netzplanung | gridplan | `cargo install gridplan --locked`, dann `gridplan demo` |
| Aggregator, virtuelles Kraftwerk | flexpool | `just demo`: ein nachgespielter Markttag mit 400 Anlagen in zwei Pools, der Desk auf Port 8380 |
| Elektromobilität | emob | `just demo`: sieben Dienste, drei simulierte OCPP-Ladestationen und eine lokale OCPI-Gegenstelle |
| Glasfaser und Telekommunikation | telco | `just demo`: ein Jahr Rechnungen durchgespielt, der Desk auf Port 9400 |
| Vertrieb, Partner, Callcenter | esales | `just demo`, dann als **Innendienst** auf Port 9090 anmelden (noch nicht veröffentlicht) |
| Außendienst und Dienstleister | fieldlink | `just demo`: ein Beispiel-Stadtwerk auf http://127.0.0.1:8080/dev |
| Installierte Geräte und Eichfristen | nameplate | `just demo`: nameplate neben fieldlink, der Desk auf Port 8080 |
| Kundenkonten und Rechnungen | konto | `just portal`: Haushalts- und Gemeinschaftsrechnungen im Speicher; oder `just demo` in Docker |

Das README jedes Repositorys sagt, was seine Demo braucht (Docker, Rust oder beides);
die meisten haben `just doctor`, das fehlende Werkzeuge auflistet. Alle Demodaten sind
erfunden.

## Ein einzelnes Crate nutzen

Jedes Protokoll-Crate funktioniert für sich, ohne eine Plattform:

```sh
cargo add ocpp-kit   # OCPP 1.6J, 2.0.1 and 2.1
cargo add eebus      # SHIP and SPINE
cargo add edifact    # EDIFACT (ISO 9735)
cargo add metering   # exact German metering quantities
```

Die Feature-Flags stehen in der Dokumentation des jeweiligen Crates. Viele haben einen
`no_std`-Kern mit optionalen Features für `std`, Tokio und TLS.
