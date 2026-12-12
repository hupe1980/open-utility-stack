+++
title = "Grid, metering and flexibility"
description = "How German grids are metered and steered: smart-meter gateways, §14a EnWG control of heat pumps and wallboxes, IEC 61850 and 104, and flexibility markets."
weight = 12
updated = 2026-12-12
[extra]
group = "Background"
short = "Grid & flexibility"
+++

German distribution grids are moving from passive cables to observed and steered networks.
Smart-meter gateways measure, §14a EnWG lets grid operators limit flexible devices when a
cable nears its limit, and flexibility markets pay for shifted load. This page explains
that background for the platforms **imsys**, **ems**, **fms** and **flexpool**.

## Why the low-voltage grid needs control

Low-voltage grids were built for predictable household load: a street of twenty houses
peaked at perhaps 40 kW. Ten 11 kW wallboxes and ten heat pumps can push the same cable well
over 100 kW when they run together, and rooftop PV reverses the flow at noon. Rebuilding
every cable takes decades. The faster answer is to **measure** what happens in the grid and
**briefly reduce** flexible devices when a cable is close to its limit.

## How a smart-meter gateway works (iMSys)

Germany's intelligent metering system is specified by the BSI (Federal Office for
Information Security):

<figure class="diagram">
<pre>
  ┌───────────────── home ─────────────────┐            ┌──────────── outside ───────────┐
  │                                        │            │                                │
  │  meters ──LMN──┐                       │    WAN     │  Gateway administrator (GWA)   │  ← imsys
  │  (DLMS, SML,   │   ┌───────────────┐   │ ═════════► │  external market participants  │
  │   wM-Bus)      └──►│ Smart-Meter-  │   │   TLS,     │  (MSB, NB, LF, ESA)            │
  │                    │ Gateway (SMGW)│   │   BSI PKI  │                                │
  │  CLS devices ─HAN─►│ TR-03109-1    │   │            │  CLS backend (e.g. DSO)        │  ← cls-eedi
  │  (control box,     └───────────────┘   │            │                                │
  │   HEMS, wallbox)                       │            │                                │
  └────────────────────────────────────────┘            └────────────────────────────────┘
</pre>
<figcaption>The intelligent metering system (iMSys): meters on the LMN, controllable devices on the HAN, the smart meter gateway, and an administrator on the WAN side.</figcaption>
</figure>

- The **smart-meter gateway** (SMGW) collects meter data on the local metrological network
  (LMN), sends it encrypted over the WAN to authorised participants, and provides a secure
  channel to **controllable local systems** (CLS) on the home area network (HAN).
- The **gateway administrator** (GWA) configures gateways, manages certificates and tariff
  profiles and monitors operation. **imsys** implements the GWA side of BSI TR-03109-1 v2.0,
  with gateway and meter simulators.
- Meters talk to the gateway in **DLMS/COSEM** (IEC 62056, `dlms-cosem-kit`), **SML**
  (`sml-kit`) or wired and **wireless M-Bus** with OMS (`mbus-kit`).
- Over the CLS channel a grid operator reaches a **control box** or a HEMS; **CLS.EEDI**
  (`cls-eedi`) and **EEBUS** (`eebus`) carry power limits and states.

The Metering Point Operation Act (MsbG) sets rollout duties and price caps for metering point
operators.

## What §14a EnWG means for heat pumps and wallboxes

Under BNetzA decision BK6-22-300, since 1 January 2024 new heat pumps, non-public charging
points (wallboxes), air conditioning and batteries above 4.2 kW are *controllable consumption
devices*. When the grid is about to be overloaded, the grid operator may reduce their grid
draw to a guaranteed minimum (4.2 kW per device, scaled for several devices). In return the
customer pays reduced grid charges, and the connection cannot be refused for lack of grid
capacity.

| Module | What the customer gets |
|---|---|
| Module 1 | A flat-rate reduction of grid charges |
| Module 2 | A percentage reduction of the grid-charge energy price (requires a separate meter) |
| Module 3 | Time-variable grid charges (since 2025, combined with module 1) |

### The control path from grid to device

1. **fms** estimates the loading of a low-voltage feeder from the grid model (CIM/CGMES via
   `cim-kit`), measurements and known devices, sets a limit and records why.
2. The limit reaches the device through the gateway's CLS channel (**imsys**,
   **cls-eedi**), or via **OpenADR** or **IEC 60870-5-104** where the grid operator uses them.
3. In the building, **ems** (hemsd/bemsd) receives the limit, for example over the **EEBUS**
   use case *LPC* (limitation of power consumption), and spreads it across heat pump,
   wallbox (**OCPP** via `ocpp-kit`) and battery, respecting comfort and the customer's tariff.
4. The meter shows what actually happened, and the evidence is kept.

## Substation and telecontrol protocols

Above the low-voltage grid, operators run substations and control centres with their own
protocols:

| Protocol | Where | Member |
|---|---|---|
| **IEC 61850** | Substation automation: GOOSE for fast protection signals, Sampled Values for digitised current and voltage, MMS for client/server access, SCL for configuration | `iec61850-kit` |
| **IEC 60870-5-101/104** | Telecontrol between control centres and stations; the dominant SCADA protocol in Europe | `iec60870` |
| **IEC 61968/61970 CIM, CGMES** | The grid model: topology, equipment and parameters, exchanged between operators | `cim-kit` |
| **IEC 62351** | Security for the protocols above | `utility-pki` (TLS and certificate profiles) |

## Flexibility markets: where shifted load earns money

| Market | What it pays for |
|---|---|
| **Wholesale** | Day-ahead and intraday trading at the power exchange, in quarter-hour products |
| **Balancing (Regelenergie)** | Automatic and manual frequency restoration reserve (aFRR, mFRR) bought by the TSOs to hold 50 Hz; assets must be *prequalified* |
| **Redispatch 2.0** | Grid operators order plants up or down to relieve congestion and compensate them |
| **Dynamic tariffs** | Since 2025 suppliers must offer tariffs that follow the exchange price, so a battery or car can charge when power is cheap |

**flexpool** is a virtual power plant: it pools sites run by `ems` and larger plants (via
IEC 104 and SunSpec/Modbus), forecasts prices and bids into these markets, replayed in a
market sandbox first. **OpenADR 3** (`openadr`) and **S2** (`s2-kit`, EN 50491-12-2) are open
protocols for sending price and flexibility signals to devices without vendor lock-in.

## Building automation protocols

An energy manager for large buildings and industrial sites must speak their building
automation. `ems`'s bemsd uses **KNX** (`knx`), **BACnet** (`bacnet-kit`) and **OPC UA**
(`opcua-kit`), and **Matter** (`matter-kit`) for smart-home devices.
