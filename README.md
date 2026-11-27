# Open Utility Stack ⚡

**The open, verifiable operating system for the multi-utility.**

Open Utility Stack is the umbrella over **nine platforms** that run a European
multi-utility across **energy, e-mobility and telco**, and the **37 protocol, library and
runtime crates** they are built from:

| Platform | Domain | What it runs |
|---|---|---|
| [mako](https://github.com/hupe1980/mako) | Energy | Market communication and settlement for electricity and gas |
| [imsys](https://github.com/hupe1980/imsys) | Energy | Smart-meter gateway administration (BSI TR-03109) |
| [ems](https://github.com/hupe1980/ems) | Energy | Home, building and site energy management (§14a, dynamic tariffs) |
| [fms](https://github.com/hupe1980/fms) | Energy | DSO flexibility management for the low-voltage grid |
| [flexpool](https://github.com/hupe1980/flexpool) | Energy | Virtual power plant for wholesale, balancing and Redispatch |
| [emob](https://github.com/hupe1980/emob) | E-mobility | CPO and eMSP back office with Eichrecht and roaming |
| [telco](https://github.com/hupe1980/telco) | Telco | Fibre and telco billing |
| [esales](https://github.com/hupe1980/esales) | Cross-domain | Sales, CRM, checkout and partner commission for every product line |
| [fieldlink](https://github.com/hupe1980/fieldlink) | Cross-domain | Contracted field work: eligibility, visit evidence, acceptance, weekly statements |

Membership is the list in [`stack.toml`](stack.toml), maintained by hand.

This repository holds no product code. It holds the **map**:

| Path | What it is |
|---|---|
| [`stack.toml`](stack.toml) | The canonical manifest: every member, its layer, status, role and the standards it implements |
| [`scripts/matrix.py`](scripts/matrix.py) | Reads the sibling checkouts and builds the live matrix: versions, commits, tests, dependency edges, **version drift** |
| [`site/`](site/) | The landing page and documentation — [hupe1980.github.io/open-utility-stack](https://hupe1980.github.io/open-utility-stack) |
| `concepts/` | Strategy and roadmap. Local only, gitignored, like in every member repository |

## Use it

The workspace expects the members to be checked out next to it
(`../mako`, `../emob`, …). `cim-kit` lives one level up.

```sh
just matrix   # rebuild site/data/matrix.json and print the drift report
just check    # same, exit 1 if any member depends on an outdated version of another
just status   # branch, dirty state and last commit for every member
just serve    # the site on http://127.0.0.1:1111
```

Python ≥ 3.11 (standard library only), [`just`](https://just.systems) and
[`zola`](https://www.getzola.org) are all it needs.

## The layers

| Layer | Members |
|---|---|
| Platforms | mako, imsys, ems, fms, flexpool, emob, telco, esales, fieldlink |
| Device & building | eebus, s2-kit, cls-eedi, dlms-cosem-kit, sml-kit, mbus-kit, matter-kit, knx, bacnet-kit, opcua-kit |
| Grid & field | iec61850-kit, iec60870, openadr, cim-kit |
| Charging & roaming | iso15118, ocpp-kit, ocpi-kit, oicp-kit, ocmf, datex2 |
| Market communication | edifact, asx, rubo4e |
| Telecom interfaces | telco-interop, rutmf, mediation |
| Quantities | metering, meterstore |
| Money & ledger | billing, en16931, sepa, doubleentry |
| Security | utility-pki |
| Runtime | agentplane, krafka, chronix, rawether |


## License

MIT OR Apache-2.0, like every member.
