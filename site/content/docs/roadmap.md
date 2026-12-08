+++
title = "Roadmap"
description = "The 2027 roadmap: three journeys end to end in CI — German market communication, § 14a on the grid operator's side, and energy sharing — with their data and the stack's agents evaluated on it."
weight = 30
[extra]
group = "Direction"
data = "calendar"
+++

Each member keeps its own roadmap. This page covers what no single repository can do
alone.

## Where we start

The platforms and the crates in the [catalogue](@/docs/catalogue.md) exist and are
tested; esales and quartier are not released yet. No journey runs end to end in CI yet, tests against independent implementations
are the exception, and no utility runs the stack in production.

## 2027: three journeys

Each journey is defined as data in the umbrella's `journeys/` folder (roles, steps,
deadlines, the expected outcome) and runs in
[musterstadt](https://github.com/hupe1980/musterstadt), the platforms started together as
one demo utility.

| Journey | Done when |
|---|---|
| **German market communication** | The 24-hour supplier switch runs through to settlement in CI, with mako in the roles on both sides over AS4 |
| **§ 14a, the grid operator's side** | A limit computed for a feeder reaches the device through the gateway in CI |
| **Energy sharing (§ 42c)** | One community's month is settled at quarter-hour resolution, with a bill each member can recompute |

## Data and AI

Each journey's events land in an Apache Iceberg lakehouse under the same contracts the
platforms speak. Agents read that data through governed tools, propose rather than act
on anything that moves money or devices, and are evaluated in CI.

## Tests against others

Results against independent implementations and public test suites are published on
this site as they exist.

## The regulatory calendar behind the trains
