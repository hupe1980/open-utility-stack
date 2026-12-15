+++
title = "AI and data"
description = "How Open Utility Stack uses AI and data: models propose, rules check, people decide; models measured on published tests; scored forecasts; a governed lakehouse."
weight = 28
updated = 2026-12-15
[extra]
group = "The stack"
short = "AI & data"
+++

The stack uses AI where it reads what rules cannot (a question in plain words, an unfamiliar
export, a photo of a nameplate) and keeps every bill, limit and deadline in deterministic code.
Four rules apply:

1. **Calculations of record stay deterministic.** Prices, quantities, limits, invoices and
   deadlines come from code that cites its rule. A model may propose or explain them; the core
   recomputes before anything takes effect ([Conventions](@/docs/conventions.md#autonomy-levels), AUT-5).
2. **A model proposes, rules check, a person decides.** Every proposal arrives in a fixed shape
   and passes the same checks as any other input.
3. **A model is measured before it is used,** on published test sets with thresholds, and the
   results are published, misses included.
4. **Your data stays where you put it.** A model can run in your own data centre; without a
   model, only the proposals are missing.

## Where does AI run today?

| Where | What AI does | What keeps it honest |
|---|---|---|
| **nameplate**, the meter register | Turns a question into a query, an unfamiliar ERP export into an import profile, a meter type into a row of the verification table, a photo into a nameplate's fields | The query parser, the full import and the register's rules check every proposal; nothing is written until a person accepts it |
| **telco**, fibre billing | Explains why a bill line costs what it costs and drafts a reply to the customer | Rules recompute the line and cite the tariff rule, contract date or usage behind each claim; a draft with a number the explanation lacks is withheld |
| **Every platform with MCP tools** | Assistants read, check and propose through the platform's own operations | Each operation declares its autonomy level; the runtime enforces it, and the model never sees a tool above its level |
| **agentplane**, the agent runtime | Runs agents durably and replayably | A hash-chained journal is the plan of record; a policy gate decides every call |

## How are models measured?

**nameplate** scores any model on four published test sets: 200 questions, 500 meter types,
5 ERP export dialects and 300 rendered nameplates, with thresholds of 90 to 99 %. On
15 December 2026, two open models running locally passed none; the better one reached 36 %,
55 %, 0 % and 59 %. The features stay behind the rules, and every result, misses included, is
published ([nameplate: AI proposals](https://hupe1980.github.io/nameplate/docs/ai/)).

**fms** ranks its day-ahead feeder forecast against Chronos-2 and `probcast`'s baselines on the
FeederBW data, with paired 95 % intervals. On ten held-out feeders with the same weather, it
ties Chronos-2 on the weighted interval score and does better at the daily peak.

The pattern for every AI feature: a rules version first, a model only where it does better on
the same tests.

## Which members work with grid data?

| Member | What it does with data |
|---|---|
| `gridflow` | Power flow for distribution grids, four-wire and unbalanced, and **state estimation**: weighted least squares from smart-meter and feeder measurements, with bad-data detection |
| `gridplan` | Draws hundreds of possible futures of heat pumps, cars and solar per street, and shows which streets hold in which year |
| `probcast` | **Probabilistic forecasts and how to judge them:** quantiles, conformal calibration, proper scores (pinball loss, WIS), interval coverage, peak alarms, paired comparisons, baselines |
| `pipegrid` | Finds, hour by hour over a year, the lowest supply temperature at which a heat network still serves every consumer, and which consumer sets it |
| `utilnet` | One network model in which every connection says **how it is known**: recorded, or inferred with its evidence; paths, rings and the customers a cut affects |
| `geopkg` | GeoPackage in pure Rust: reads, edits, creates and validates the files and writes the changesets QGIS and geodiff sync with; checked against SQLite, GDAL and geodiff |

## What is in the data platform?

Metering and market data belong to the utility. The data members keep it queryable and governed
on infrastructure the utility runs:

| Member | Role |
|---|---|
| `meterstore` | Metering time series: recent readings in PostgreSQL, settled history in Apache Iceberg, one SQL statement across both |
| `chronix` | An embedded time-series database with analytics built in |
| `rustcdc` (experimental) | Change data capture from PostgreSQL, MySQL, SQL Server and others behind one interface |
| `krafka`, `schemreg` | Apache Kafka client and schema-registry client for event streams |
| `rustberg` (experimental) | An Iceberg catalog that enforces row and column restrictions with Cedar policy on every request |
| `berglens` (experimental) | Read-only, governed SQL over Iceberg, with metrics and data-contract quality checks |
| `rustlineage` (experimental) | OpenLineage for Rust: where each table came from |
| `dataspace` | The Eclipse Dataspace Protocol, for sharing data under a contract |
| `factlog` | A signed, hash-chained journal of decided facts; one record can be proven with an RFC 9162 proof against a signed checkpoint |

## Where do models run?

The model is configuration, not a dependency. nameplate takes a hosted provider or a model in
your own data centre (Ollama, vLLM), addressed by URL; agentplane connects to a local model the
same way. Events that carry personal data say so in every envelope (`dataclassification`,
`dataregulation`; [Conventions](@/docs/conventions.md)), so a pipeline can keep them away from
a model.
