+++
title = "Getting started"
description = "How to clone the Open Utility Stack workspace, generate the version matrix, check the contracts and run a platform demo or add a single crate."
weight = 2
updated = 2026-12-12
[extra]
group = "Start"
short = "Getting started"
+++

To try Open Utility Stack, run one platform's demo from its own repository, or add a
single crate to your project. To work on the stack as a whole, clone the umbrella
workspace and the members you need beside it.

## Set up the umbrella workspace

The umbrella repository holds the manifest (`stack.toml`), the contracts, a script
that reads the member checkouts, and this site. Clone each member you want next to it,
in a folder named after the member. `just matrix` reads whichever members are there.

You need Python 3.11 or later, [`just`](https://just.systems),
[`zola`](https://www.getzola.org) and, for the contracts, [`uv`](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/hupe1980/open-utility-stack
cd open-utility-stack
just matrix     # read every member, write site/data/matrix.json, print drift
just check      # the same, exit 1 on drift, a dependency violation or a calendar error
just contracts  # check every contract schema, example and refused case
just status     # branch, dirty state and last commit of every member
just serve      # this site on http://127.0.0.1:1111
```

`just matrix` only reads the member repositories: version, commit count, Rust lines,
test count and every dependency on another member with its version requirement. The
[version matrix](@/docs/matrix.md) shows the result.

## Run a platform demo

Each platform's demo runs from its own checkout. Start with the one closest to your role.

| You work in … | Platform | Run |
|---|---|---|
| Supply, grid or metering point operation | mako | `just demo`: the released images, seeded, the Desk on port 8000; no Rust needed. Without installing: the [browser validator](https://hupe1980.github.io/mako/validator/) |
| Smart-meter gateway administration | imsys | `just demo`: the seeded desk with two simulated gateways and their meters |
| Home, building or site energy | ems | `cargo run -p hemsd -- demo` (household, port 8080), `cargo run -p bemsd -- demo` (building) or `cargo run -p cemsd -- demo` (industrial); or the [solar simulator](https://hupe1980.github.io/ems/solar-charging/) in the browser |
| Grid operation (§ 14a) | fms | `just demo`: the operator desk on a replayed feeder, port 8787; from source: `cargo run --locked --release -p fmsd -- serve --demo feeder-trends --port 0` |
| Grid planning | gridplan | `cargo install gridplan --locked`, then `gridplan demo` |
| Aggregator, virtual power plant | flexpool | `just demo`: a replayed market day with 400 assets in two pools, the desk on port 8380 |
| E-mobility | emob | `just demo`: seven services, three simulated OCPP stations and a local OCPI peer |
| Fibre and telco | telco | `just demo`: a year of bills played, the Desk on port 9400 |
| Sales, partners, call centre | esales | `just demo`, then sign in as **Innendienst** on port 9090 (not released yet) |
| Field work and contractors | fieldlink | `just demo`: a sample Stadtwerk on http://127.0.0.1:8080/dev |
| Installed devices and Eichfristen | nameplate | `just demo`: nameplate beside fieldlink, desk on port 8080 |
| Customer accounts and bills | konto | `just portal`: household and community bills in memory; or `just demo` in Docker |

Each repository's README says what its demo needs (Docker, Rust or both); most have
`just doctor` to list missing tools. All demo data is invented.

## Use a single crate

Every protocol crate works on its own, without any platform:

```sh
cargo add ocpp-kit   # OCPP 1.6J, 2.0.1 and 2.1
cargo add eebus      # SHIP and SPINE
cargo add edifact    # EDIFACT (ISO 9735)
cargo add metering   # exact German metering quantities
```

Feature flags are in each crate's documentation. Many have a `no_std` core with opt-in
`std`, Tokio and TLS features.
