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

Each platform ships its own one-command demo. Start with the one closest to your
role:

| You are … | Start with | Command (in the member checkout) |
|---|---|---|
| Market communication (supplier, DSO, MSB) | mako | `just dev` starts the seeded estate; the [browser validator](https://hupe1980.github.io/mako/validator/) needs no install |
| E-mobility | emob | `just demo`: seven services, three simulated stations, a local OCPI peer |
| Energy services, HEMS, buildings | ems | see the [ems docs](https://hupe1980.github.io/ems) |
| Grid operations (§14a) | fms | see the [fms docs](https://hupe1980.github.io/fms) |
| Fibre and telco | telco | `cargo install telco` for the CLI; see the [telco docs](https://hupe1980.github.io/telco) |
| Sales, partners, call centre | esales | `just demo`, then sign in as **Innendienst** |
| Field work and contractors | fieldlink | `cargo install fieldlink` for the CLI; the [repository](https://github.com/hupe1980/fieldlink) has the demo |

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
