+++
title = "Getting started"
description = "Check out the umbrella workspace, build the stack matrix, and run a platform's demo."
weight = 2
[extra]
group = "Start"
short = "Getting started"
+++

## The umbrella workspace

The umbrella repository holds the manifest (`stack.toml`), the contracts, a script
that reads the member checkouts, and this site. Clone the members you
want beside it, each in a folder named after it; `just matrix` reads whichever are
there.

You need Python 3.11 or later, [`just`](https://just.systems),
[`zola`](https://www.getzola.org) and, for the contracts, [`uv`](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/hupe1980/open-utility-stack
cd open-utility-stack
just matrix     # read every member, write site/data/matrix.json, print drift
just check      # the same, exit 1 on drift or a passed calendar date
just contracts  # check every contract schema, example and refused case
just status     # branch, dirty state and last commit of every member
just serve      # this site on http://127.0.0.1:1111
```

`just matrix` only reads the member repositories: their version, commit count,
Rust line and test counts, and every dependency on another member, including the
version requirement. The [version matrix](@/docs/matrix.md) page renders the result.

## Try a platform

Each platform has its own demo, run from its checkout. Start with the one closest to
your role:

| You are … | Platform | Try it |
|---|---|---|
| Supplier, grid operator or metering point operator | mako | `just demo`: the released images, seeded, behind the Desk. No install: the [browser validator](https://hupe1980.github.io/mako/validator/) |
| Smart-meter gateway administrator | imsys | `just demo` reads a simulated 1250 W measurement through the authenticated gateway |
| Home, building or site energy | ems | `cargo run -p hemsd -- demo` (household), `bemsd` (building) or `cemsd` (industrial); or the [solar simulator](https://hupe1980.github.io/ems/solar-charging/) in the browser |
| Grid operations (§ 14a) | fms | `cargo run -p fmsd -- serve --demo feeder-trends` opens the operator desk on a synthetic feeder |
| Aggregator, virtual power plant | flexpool | `docker compose up -d --wait`: a replayed market day with 400 assets, the desk on port 8080 |
| E-mobility | emob | `just demo`: seven services, three simulated stations and a local OCPI peer |
| Fibre and telco | telco | `just demo`: a year of bills played, the Desk on port 9400 |
| Sales, partners, call centre | esales | `just demo`, then sign in as **Innendienst** on port 9090 |
| Field work and contractors | fieldlink | `just dev`: a Stadtwerk on a simulated clock |
| Customer accounts and bills | konto | `just portal`: two household bills behind a passkey sign-in |

Each repository's README says what the demo needs (Docker, Rust or both).

## Use a single crate

Every protocol crate works on its own, for example:

```sh
cargo add ocpp-kit   # OCPP 1.6J / 2.0.1 / 2.1
cargo add eebus      # SHIP + SPINE
cargo add edifact    # ISO 9735
cargo add metering   # exact German metering quantities
```

Check the crate's own documentation for feature flags. Most have a `no_std` core
and opt-in `std`, `tokio` and TLS features.
