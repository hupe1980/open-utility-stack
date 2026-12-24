<p align="center">
  <img src="site/static/favicon.svg" alt="" width="72" height="72">
</p>

<h1 align="center">Open Utility Stack</h1>

<p align="center"><b>Open-source platforms and Rust crates for municipal utilities in energy, e-mobility and telco.</b></p>

<p align="center">
  🌐 <a href="https://hupe1980.github.io/open-utility-stack">Website</a> ·
  📚 <a href="https://hupe1980.github.io/open-utility-stack/docs/">Docs</a> ·
  📜 <a href="https://hupe1980.github.io/open-utility-stack/docs/contracts/">Contracts</a> ·
  🗺️ <a href="https://hupe1980.github.io/open-utility-stack/docs/roadmap/">Roadmap</a> ·
  🇩🇪 <a href="https://hupe1980.github.io/open-utility-stack/de/">Deutsch</a> ·
  🤖 <a href="https://hupe1980.github.io/open-utility-stack/llms.txt">llms.txt</a>
</p>

> 🧪 **Experimental.** Every member is pre-1.0 and none runs in production yet. APIs and
> contracts can change. Test with your counterparties before production use.

For German Stadtwerke, their service providers and anyone building utility software.
The platforms are built from standalone Rust protocol and library crates, each useful
without any platform, and meet only through published contracts. Adopt one piece at a
time next to the systems you run.

<a href="https://hupe1980.github.io/open-utility-stack/docs/platforms/"><picture><source media="(prefers-color-scheme: dark)" srcset="site/static/shots/mako-dark.webp"><img src="site/static/shots/mako-light.webp" alt="mako Desk: an approval with its deadline, the assistant's proposed answer code and the button that sends the market message"></picture></a>

<sub>The mako Desk on invented data. More screens are <a href="https://hupe1980.github.io/open-utility-stack/#screens">on the website</a>.</sub>

## 🧩 The platforms

| | Platform | What it runs |
|---|---|---|
| ⚡ | [mako](https://github.com/hupe1980/mako) | Market communication and settlement for electricity and gas |
| ⚡ | [imsys](https://github.com/hupe1980/imsys) | Smart-meter gateway administration (BSI TR-03109) |
| ⚡ | [ems](https://github.com/hupe1980/ems) | Home, building and site energy management (§ 14a, dynamic tariffs) |
| ⚡ | [fms](https://github.com/hupe1980/fms) | DSO flexibility management for the low-voltage grid |
| ⚡ | [flexpool](https://github.com/hupe1980/flexpool) | Virtual power plant for wholesale, balancing and Redispatch |
| ⚡ | quartier | The rented building: the service-charge statement, each amount derived to its receipt · *not released* |
| ⚡ | [gridplan](https://github.com/hupe1980/gridplan) | Low-voltage grid planning: until when a street's grid holds, and the cheapest fix that lasts |
| 🔌 | [emob](https://github.com/hupe1980/emob) | CPO and eMSP back office with Eichrecht and roaming |
| 📡 | [telco](https://github.com/hupe1980/telco) | Fibre and telco rating, explained per line; prepaid credit |
| 🤝 | esales | Sales across energy, telco and mobility · *not released* |
| 🤝 | [fieldlink](https://github.com/hupe1980/fieldlink) | Contracted field work: visits, evidence, acceptance, statements |
| 🤝 | [konto](https://github.com/hupe1980/konto) | One customer account for every sector: ledger, payments, dunning, one bill |
| 🤝 | [nameplate](https://github.com/hupe1980/nameplate) | The installed base: devices, where they are installed, Eichfrist and due dates |
| 🤝 | trasse | GIS for utility networks · *not released* |

⚡ energy · 🔌 e-mobility · 📡 telco · 🤝 cross-domain. Every platform is a reference
implementation: run its services, or build your own on the same published crates
(domain and protocol crates, `<platform>-events`, `<platform>-service`) and contracts.

## 🧱 The crates

The crates sit below the platforms in layers: device and building, grid and field,
charging and roaming, market communication, telecom, quantities, money and ledger,
security, runtime and an experimental lakehouse. The
[crate catalogue](https://hupe1980.github.io/open-utility-stack/docs/catalogue/) lists
each with its version, status and standards.

## 📜 The contracts

Platforms exchange role contracts: JSON Schemas with examples and cases they must
refuse, routed by URN as the CloudEvent's `dataschema`. A vendor system that follows
them takes a platform's place.

```sh
uv run contracts/check.py order@1 your.json
```

## 🗂️ This repository

It holds no product code, only the map:

| Path | What it is |
|---|---|
| [`stack.toml`](stack.toml) | Every member: layer, status, role and standards. Membership is this list |
| [`contracts/`](contracts/) | The role contracts and their checker |
| [`journeys/`](journeys/) | End-to-end journeys as data (roles, steps, deadlines, outcome) and their checker; [musterstadt](https://github.com/hupe1980/musterstadt) checks recorded runs against them |
| [`design/`](design/) | The design every platform's screens share: tokens, CSS, icons and the contrast check |
| [`cla/`](cla/) | The contributor license agreement the platforms use |
| [`calendar.toml`](calendar.toml) | The regulatory dates the roadmap follows |
| [`scripts/matrix.py`](scripts/matrix.py) | Builds the live matrix from the member checkouts: versions, drift, Bronze checks, `llms.txt` |
| [`site/`](site/) | The website and documentation |

## 🚀 Use it

Clone the members you want beside this repository, each in a folder named after it, then:

```sh
just matrix     # rebuild the matrix and print the drift report
just check      # writes nothing; fails on drift, a new sideways dependency or an unmarked past calendar date
just contracts  # check every contract schema, example and refused case
just journeys   # check every journey definition against the contracts
just status     # branch, dirty state and last commit of every member
just serve      # the site on http://127.0.0.1:1111
```

Needs Python ≥ 3.11, [`just`](https://just.systems), [`zola`](https://www.getzola.org)
and, for the contracts, [`uv`](https://docs.astral.sh/uv/).

## ⚖️ License

MIT OR Apache-2.0, like every member. Contributions to this repository are accepted
under the same terms; the platforms take theirs under the [contributor license agreement](cla/CLA.md).
