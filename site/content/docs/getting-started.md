+++
title = "Getting started with Open Utility Stack"
description = "Run a platform demo, add a single crate, or set up the umbrella workspace to build the version matrix and check the contracts."
weight = 2
updated = 2026-12-15
[extra]
group = "Start"
short = "Getting started"
+++

There are three ways in: run one platform's demo from its repository, add a single
crate to your project, or clone the umbrella workspace to work on the stack as a whole.

## How do I run a platform demo? {#run-a-platform-demo}

Run each demo from the platform's own checkout. All demo data is invented. Each README
says what the demo needs (Docker, Rust or both); `just doctor` lists missing tools.

| You work in … | Platform | Run |
|---|---|---|
| Supply, grid or metering point operation | mako | `just demo`: released images, seeded, the Desk on port 8000; no Rust needed. Or the [browser validator](https://hupe1980.github.io/mako/validator/) |
| Smart-meter gateway administration | imsys | `just demo`: the desk with two simulated gateways and their meters |
| Home, building or site energy | ems | `cargo run -p hemsd -- demo` (household, port 8080), `-p bemsd` (building) or `-p cemsd` (industrial); or the [solar simulator](https://hupe1980.github.io/ems/solar-charging/) |
| Grid operation (§ 14a) | fms | `just demo`: the operator desk on port 8787; from source `cargo run --locked --release -p fmsd -- serve --demo feeder-trends --port 0` |
| Grid planning | gridplan | `cargo install gridplan --locked`, then `gridplan demo` |
| Aggregator, virtual power plant | flexpool | `just demo`: a replayed market day, 400 assets in two pools, the desk on port 8380 |
| E-mobility | emob | `just demo`: seven services, three simulated OCPP stations, a local OCPI peer |
| Fibre and telco | telco | `just demo`: a year of bills, the Desk on port 9400 |
| Sales, partners, call centre | esales | `just demo`, then sign in as **Innendienst** on port 9090 (not released yet) |
| Field work and contractors | fieldlink | `just demo`: a sample Stadtwerk on http://127.0.0.1:8080/dev |
| Installed devices and Eichfristen | nameplate | `just demo`: nameplate beside fieldlink, the desk on port 8080 |
| Customer accounts and bills | konto | `just portal`: household and community bills in memory; or `just demo` in Docker |
| Network plans, GIS | trasse | `cargo install --locked --git https://github.com/hupe1980/trasse trasse`, then `trasse demo --open` |

## How do I use a single crate? {#use-a-single-crate}

Every crate works without any platform:

```sh
cargo add ocpp-kit   # OCPP 1.6J, 2.0.1 and 2.1
cargo add eebus      # SHIP and SPINE
cargo add edifact    # EDIFACT (ISO 9735)
cargo add metering   # exact German metering quantities
```

Feature flags are in each crate's documentation. Many have a `no_std` core with opt-in
`std`, Tokio and TLS features.

## How do I set up the umbrella workspace? {#set-up-the-umbrella-workspace}

The umbrella repository holds the manifest (`stack.toml`), the contracts, the script
that reads member checkouts, and this site. Clone each member you need beside it, in a
folder named after the member; `just matrix` reads whichever are present.

Requirements: Python 3.11+, [`just`](https://just.systems),
[`zola`](https://www.getzola.org), and [`uv`](https://docs.astral.sh/uv/) for the
contracts.

```sh
git clone https://github.com/hupe1980/open-utility-stack
cd open-utility-stack
just matrix     # read every member, write site/data/matrix.json, print drift
just check      # the same, exit 1 on drift, a dependency violation or a calendar error
just contracts  # check every contract schema, example and refused case
just status     # branch, dirty state and last commit of every member
just serve      # this site on http://127.0.0.1:1111
```

`just matrix` only reads the members: version, commits, Rust lines, tests, and every
dependency on another member with its version requirement. The
[version matrix](@/docs/matrix.md) shows the result.
