+++
title = "Conventions for connecting to the stack"
description = "The rules every system follows to join Open Utility Stack: contract ownership, the CloudEvents profile, idempotent commands, AI autonomy levels, versioning."
weight = 26
updated = 2026-12-24
[extra]
group = "The stack"
short = "Conventions"
+++

The conventions are the normative rules for every system that exchanges contracts with
Open Utility Stack, whether a platform, a vendor adapter or your own code. A system that
follows them can fill any role in the stack without anyone else changing code.

- MUST, SHOULD and MAY are used as in [BCP 14](https://www.rfc-editor.org/info/bcp14)
  (RFC 2119, RFC 8174).
- Every rule has an id, such as `CE-3`. The machine-readable profiles and their checker
  are in the [contracts folder](https://hupe1980.github.io/open-utility-stack/contracts/README.md).
- **Version:** conventions 1, 2026-11-29. A change that tightens a rule is a new version.

## Which rules apply between platforms (G1–G9)? {#seam-rules-g1-g9}

| Id | Rule | Checked by |
|---|---|---|
| **G1** | **Every contract has exactly one owner and is published as data, never as a shared crate.** A *port* (a command a platform needs filled) belongs to that platform, an *event* to its emitter, a *role contract* (what every filler of a role emits, such as `order@1`) to the umbrella's contracts catalogue. Each is a JSON Schema plus a probe; consumers write or generate their own types. | the catalogue holds the role contracts; G9 |
| **G2** | **Route by contract, not by sender.** A consumer MUST select events by `dataschema`, never by a `type` prefix. The emitter keeps its own `type` namespace (`de.<platform>.*`). | consumer probe: the same payload under a foreign `type` is still handled |
| **G3** | **Use a standard payload where one exists:** TM Forum Open APIs for cross-sector shapes (order, usage, bill, account, party, appointment); BO4E, pinned, for energy details; the EDI@Energy API-Webdienste as published; OCPI concepts for charging; EN 16931 for invoices. Extensions are namespaced, never a fork. | schema review |
| **G4** | **An event carries the business state it promises, not just a key.** The receiver needs no read access to the sender to act. Personal data is limited by G7. | probe without callback credentials |
| **G5** | **Commands are idempotent, and their outcome arrives as events.** See [the client reference](#the-client-reference-and-idempotency). | REF-1 to REF-6 |
| **G6** | **Name roles, not platforms.** Configuration and docs say "the contract system", "the market-communication gateway", never a product name. | review of configuration keys and docs |
| **G7** | **Broadcast business state, not personal data.** Every event declares its classification (CE-6). Personal data not every consumer needs (bank, contact, birth date) stays behind a reference: the `dataref` claim check, or a call with the receiver's own credentials. Every role that holds personal data emits `erasure@1`, and every consumer acts on it. Crypto-shredding is defence in depth, not proof of erasure. | schema scan of broadcast events; erasure probe |
| **G8** | **The operator brings authentication between platforms.** Webhooks are signed with [Standard Webhooks](https://www.standardwebhooks.com/). No unauthenticated state-changing endpoint on a network port. No shared static secret (an API key or token baked into both sides) as the way one platform authenticates another; the operator puts a gateway, OIDC or a service mesh in front. A per-pair webhook signing key (`whsec_`), rotated with two keys valid during the overlap, is allowed. A receiver accepts a `webhook-timestamp` within 300 seconds of its clock, either way; a sender signs each attempt when sending and never reuses a signature. A platform that takes the operator's OAuth access tokens validates them as [RFC 9068](https://www.rfc-editor.org/rfc/rfc9068) JWTs (`typ` `at+jwt`, its own audience); an MCP endpoint names the issuer in [RFC 9728](https://www.rfc-editor.org/rfc/rfc9728) metadata. | probe: refuses an unsigned webhook, a 301 s old timestamp and an unauthenticated state-changing call; accepts 299 s |
| **G9** | **Dependencies point down, never sideways.** A platform depends on standalone and standards crates, never on another platform's internal crate. A crate that depends on no platform crate and knows no stack is standalone, even inside a platform's repository. A cross-domain platform (esales, fieldlink, konto, nameplate, trasse) keeps sector crates out of its core: only an adapter crate that fills one of its ports for one sector may depend on them, and only the unpublished daemon wires an adapter in. | `just check`, from every member's `Cargo.toml` and `stack.toml` |

## What is the CloudEvents profile? {#the-cloudevents-profile}

Events between platforms are [CloudEvents 1.0.2](https://github.com/cloudevents/spec).
This profile fixes which extension attributes are used and how.

| Id | Attribute | Rule |
|---|---|---|
| **CE-1** | `id`, `source` | A consumer MUST deduplicate on `source` + `id`, per authenticated sender; the same pair from another sender is a conflict (`409`), not a duplicate. An `id` has at most 256 characters and stays unique across a database restore (use a UUIDv7, or put the database's epoch in the id). The tenant is part of `source` (`https://estate.example/tenants/swm/esales`, optionally `…/emob/billd`); there is no tenancy extension, and consumers never parse past the tenant. |
| **CE-2** | `type` | `de.<platform>.<aggregate>.<event>` in the past tense: `de.esales.order.accepted`. The aggregate may be dotted: `de.mako.gpke.lieferbeginn.completed`. Meaning comes from `dataschema` (G2). Subscriptions are [CloudEvents Subscriptions API](https://github.com/cloudevents/spec/blob/main/subscriptions/spec.md) filters: `exact` on `dataschema` for a contract, `prefix` or `suffix` on `type` within a namespace, the `sql` dialect for an infix match (`type LIKE 'de.%.rechnung.%'`). Filters are case-sensitive; an invalid filter is refused, never skipped. Globs (`*`, `?`) are not a subscription language. |
| **CE-3** | `dataschema` | **Required.** An absolute URI **without a fragment** that names the schema of `data` and carries the major version only. A role contract uses its schema's `$id` (`urn:open-utility-stack:product-lifecycle:1`); a port or event uses its owner's URI with the major in the path (`…/events/v1/<type>.json`). A definition sent on its own has its own `$id` (`urn:open-utility-stack:order:1:request`). Consumers match it exactly. |
| **CE-4** | `subject` | The business reference the event is about, for middleware that cannot read `data`. For a command's outcome it MUST equal `data.client_reference` (REF-2); for another object the command changed, it is that object's id. Optional otherwise. |
| **CE-5** | `partitionkey` | **Required,** except where a profile sets none (`erasure@1` and its confirmation): the aggregate the event is about, such as a contract or job. Events with the same key are ordered. On Kafka the record key MUST equal it; producers set it explicitly. Over signed webhooks a sender's key SHOULD bound the partitions it may write, and a receiver MAY refuse an event outside them. |
| **CE-6** | `dataclassification`, `dataregulation`, `datacategory` | `dataclassification` is **required**: `public`, `internal`, `confidential` or `restricted`, set per event. The catalogue gives a type's default; an emitter MAY raise it for one event, never lower it. An event with personal data has `GDPR` in `dataregulation` (a comma-separated list). `datacategory` (`non-sensitive`, `standard`, `sensitive`, `special-category`) is **required whenever `dataregulation` is set**. A consumer MUST reject an event without `dataclassification` or with a value outside these lists. |
| **CE-7** | `correlationid`, `causationid` | Required on every event caused by a command or another event: `correlationid` names the whole chain, `causationid` the direct cause's `id`. The business reference stays in `data` (REF-1). |
| **CE-8** | `traceparent`, `tracestate` | Hop-by-hop trace context travels in transport headers (W3C Trace Context). The attributes, when set, carry the trace that **started** the chain and MUST NOT be rewritten per hop. Spans follow the OpenTelemetry [messaging](https://opentelemetry.io/docs/specs/semconv/messaging/messaging-spans/) and [CloudEvents](https://opentelemetry.io/docs/specs/semconv/cloudevents/cloudevents-spans/) conventions: the processing span links to the event's creation context, and an event built from several inputs links each one. Trace ids are random, or derived for reproducible replays with the W3C Level 2 `random` flag cleared. |
| **CE-9** | `sequence` | Optional: a counter per `partitionkey`, zero-padded so it sorts lexicographically, for consumers that receive webhooks out of order. |
| **CE-10** | `authtype`, `authid` | Required on events an agent or a person caused (AUT-6), for the audit trail. Informational only; security is G8. |
| **CE-11** | `deprecated`, `deprecationfrom`, `deprecationsunset`, `deprecationmigration` | Set on every event of a contract version in its deprecation window (see [Contract versions](#contract-versions)). |
| **CE-12** | `time` | RFC 3339 in UTC (`Z`). Business dates (a delivery day, a billing period) are in `data` with their zone. |

**Binding modes.** Over webhooks, events are in **structured mode**
(`application/cloudevents+json`), because the Standard Webhooks signature covers only the
body. Over Kafka, binary mode with the record key from CE-5. A batch is a JSON array of
structured events (`application/cloudevents-batch+json`), each deduplicated on its own.

## How are commands made idempotent? {#the-client-reference-and-idempotency}

A hand-over between platforms is a command. The sender names it, and the name follows
it to the end.

| Id | Rule |
|---|---|
| **REF-1** | A command carries `client_reference` in its body: 1 to 128 printable ASCII characters, chosen by the sender, compared byte for byte, never parsed, trimmed or normalised. Its identity is the pair (authenticated sender, `client_reference`). |
| **REF-2** | Every event about the command's outcome carries `data.client_reference` unchanged and `subject` with the same value. Consumers MUST correlate on `data.client_reference`. An event about an object the command changed (`product-lifecycle@1` after `order@1`) has its own `id`, the object's id as `subject`, the command's `data.client_reference` and the same `correlationid`. |
| **REF-3** | Over REST, the command also carries the HTTP `Idempotency-Key` header with the same value ([IETF draft](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) -09). |
| **REF-4** | A repeat with the same content returns the original acknowledgement. Refused as RFC 9457 problem details: the same reference with different content `422`; a missing reference `400`; an `Idempotency-Key` that differs from `client_reference` `400`; a repeat while the first is in progress `409` with `Retry-After`. A sender retries on `Retry-After`, a `5xx` or no answer, and treats every other `4xx` as final. A refused reference is never reused. |
| **REF-5** | The receiver publishes how long it remembers references, at least 30 days. A reference seen after that window is refused, never executed twice. |
| **REF-6** | The outcome arrives as lifecycle events (`order@1` for the order, `product-lifecycle@1` for the product); the synchronous answer is only an acknowledgement. |
| **REF-7** | **Market messages correlate by their full reference tuple**, never by a MaLo, MeLo or document number alone: the original's BGM document number and transaction number (REQOTE, QUOTES, ORDERS and ORDRSP have none), both market partner ids with their roles, and the direction. See [market correlation](https://hupe1980.github.io/open-utility-stack/contracts/common/market-correlation.md). |

`client_reference` is a business name, quoted in letters and calls; `correlationid` is a
technical chain id set by the runtime (CE-7). A retry gets a new `id` and the same
`client_reference`.

## How much may an AI agent do? {#autonomy-levels}

Every operation an agent can call declares one of four levels, and the runtime enforces
it, never a prompt.

| Level | Meaning | Mechanism | MCP tool annotations |
|---|---|---|---|
| `read` | answers questions | a plain tool call | `readOnlyHint: true` |
| `propose` | creates a draft, a reply or an approval request | the core records the proposal | `readOnlyHint: false`, `destructiveHint: false` |
| `act-with-approval` | dispatches after a person approved this exact call | an approval in agentplane, bound to the call's arguments | as the operation is |
| `act` | dispatches on its own | policy-gated and journaled | as the operation is; `idempotentHint` true only if REF-4 holds |

| Id | Rule |
|---|---|
| **AUT-1** | The level is declared per operation in the OpenAPI `x-mcp` extension (`"x-mcp": {"level": "read"}`); a tool without a REST twin declares it in its MCP `_meta` under the same key. An MCP surface with an undeclared operation refuses to start and names the tool. |
| **AUT-2** | The ceiling follows the decision class of what the operation affects. **D0** operational, no effect on a person: up to `act`. **D1** a reversible business step: `act` only inside an envelope a person approved, with a recorded way back. **D2** significant for a person (credit, refusing or ending a contract, dunning towards a supply stop): `propose`, and the person's decision runs as `act-with-approval`. **D3** a device, a limit, the grid: `read`, and `propose` an explanation; no AI on the control path. |
| **AUT-3** | **Never `act` by default** for an operation that moves money, concludes or changes a contract, switches a device or limits a supply (§ 14a EnWG, a Sperrung). Raising it needs D1 and an envelope. |
| **AUT-4** | The runtime enforces the level (agentplane's policy gate, Cedar): the model never sees a tool above its level. MCP annotations match the level but are hints, never the enforcement. |
| **AUT-5** | Calculations of record stay deterministic: prices, quantities, limits, invoices, deadlines, EDIFACT. An agent may propose or explain them; the core recomputes and checks before anything takes effect. |
| **AUT-6** | Every event an agent causes carries `authtype` and `authid` (CE-10), and the journal keeps its decision with the inputs it saw. |

## Which health checks and metrics does a daemon serve? {#operations}

| Id | Rule |
|---|---|
| **OPS-1** | A daemon SHOULD serve `/livez`, `/readyz` and OpenMetrics at `/metrics` on a separate operations listener, never on the public port. Metric names start with the platform name (`fms_`, `ems_`). OpenTelemetry `service.name` is the daemon and `service.namespace` the platform, so same-named daemons stay apart; images are `<platform>-<daemon>`. No label carries personal data (premises, meter, reading, account, certificate subject). |

## How are contracts versioned? {#contract-versions}

- **JSON Schema is the contract.** AsyncAPI 3 documents may be generated from it, never
  the other way round.
- **Producer schemas are closed** (`additionalProperties: false`). **Consumers are
  tolerant readers:** they ignore unknown fields (no `deny_unknown_fields`) and never check
  what they receive against the closed producer schema.
- **Additive keeps the `dataschema`; breaking is a new major and a new URI.** CI runs
  `oasdiff breaking` on every OpenAPI change and a compatibility check on every event
  schema change.
- **Before production, a breaking change is a hard cut:** the new major replaces the old
  in the same release, the old schema and code path are removed, emitter and consumers
  release together, and the CHANGELOG says what broke. No CE-11 attributes, no dual
  emission.
- **From a platform's first production deployment** (announced in its CHANGELOG), the
  previous major stays supported for at least 12 months, announced with CE-11 and in the
  catalogue.
- **Every contract ships a probe** that any implementer runs against their own system.
