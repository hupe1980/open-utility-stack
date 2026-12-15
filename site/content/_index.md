+++
title = "Open Utility Stack"
template = "index.html"

[extra]
sectors = ["Energy", "E-mobility", "Telco", "Cross-domain"]
status_note = "<strong>Experimental</strong> · pre-1.0 · APIs and contracts can change"
h1 = "The open, verifiable operating system for the multi-utility."
lead = "Open-source platforms for a German Stadtwerk: market communication and billing for electricity, gas, heat and water, smart-meter gateways, home and grid flexibility, grid planning, virtual power plants, EV charging, fibre billing, field work, the installed base and one customer account. They are built from {crates} open Rust crates, each usable on its own and exact by construction."
cta_primary = "Read the introduction"
cta_secondary = "See it run"
cta_ghost = "Why utilities need this now →"
art_title = "The stack: platforms on shared contracts, built from standalone crates"
art_platforms = ["Platforms", "reference implementations"]
art_contracts = ["Contracts", "schemas, events, shared rules"]
art_crates = ["Crates", "standalone protocols & libraries"]
stats = ["Platforms", "Protocol & library crates", "Standards & rules implemented", "Tests", "Lines of Rust"]
stats_note = "Live from <code>stack.toml</code> and the member repositories, generated {date}. Line counts include generated codec and schema code."

shots_kicker = "See it run"
shots_lead = "Every platform ships its own desk or portal. These are the real screens, on invented data from the Musterstadt demo town."
shots_more = "All platforms →"

why_kicker = "Why now"
why_lead = "Four forces arrive at once."
forces = [
  { title = "Regulation every six months", text = "BDEW format releases every April and October, AS4 profile 1.2 since October 2026, MaBiS and Redispatch revisions, new grid charges from 2029." },
  { title = "Flexibility is the business", text = "§ 14a control of heat pumps and wallboxes, dynamic tariffs, energy sharing, bidirectional charging. The value sits behind the meter, but device, grid and market systems are separate." },
  { title = "Software must be accountable", text = "The Cyber Resilience Act, NIS2, Eichrecht, GoBD and mandatory e-invoicing ask for evidence behind every claim." },
  { title = "AI proposes, people decide", text = "Exception queues and clearing cases suit assistants. The decision stays with an accountable person." },
]

stack_kicker = "The stack"
stack_lead = "Platforms at the top; below them the protocol, library and runtime crates, by layer. Every crate is a product of its own, and the platforms are compositions of them."
platforms_label = ["Platforms", "Reference implementations: run them or build your own"]
legend = ["load-bearing", "finding its shape", "first commits", "Full catalogue →"]

journeys_kicker = "Three journeys, end to end"
journeys_lead = "Each platform works on its own. These flows show where they meet."
journeys = [
  { cls = "energy", title = "§ 14a end to end", text = "A grid operator limits a feeder. The limit reaches a heat pump and a wallbox. Every step leaves evidence.", steps = [["fms", "feeder limit from CGMES"], ["imsys", "gateway admin"], ["cls-eedi", "CLS channel"], ["eebus", "LPC use case"], ["ems", "hemsd throttles"], ["metering", "evidence"]] },
  { cls = "emobility", title = "Charge to cash", text = "A car plugs in. A signed meter reading becomes a sealed posting, and a third party can verify each step.", steps = [["iso15118", "Plug & Charge"], ["ocpp-kit", "CSMS"], ["ocmf", "Eichrecht"], ["emob", "CDR, tariff"], ["en16931", "XRechnung"], ["sepa → doubleentry", "collect, seal"]] },
  { cls = "market", title = "Switch to settlement", text = "A customer switches supplier within 24 hours. Messages, deadlines, meter data and the invoice run through one auditable chain.", steps = [["asx", "AS4"], ["edi-energy", "UTILMD"], ["mako", "GPKE, deadlines"], ["meterstore", "meter data"], ["billing", "exact"], ["doubleentry", "GoBD ledger"]] },
]

principles_kicker = "Principles"
principles_lead = "Every member follows the same engineering rules, and each rule can be checked in its repository."
principles = [
  { title = "Exact by construction", text = "Money and metered energy are exact decimals, never floating-point. Time is Europe/Berlin, with 23- and 25-hour days and the 06:00 gas day." },
  { title = "Sans-I/O cores", text = "Protocol logic holds no sockets or clocks. The same engine runs on a microcontroller, in a Tokio service, in a browser or under a fuzzer." },
  { title = "Regulation, cited", text = "Every regulatory rule names its source and clause, such as BK6-22-300, an MsbG section or an AHB table." },
  { title = "Proof over claims", text = "Conformance suites, interoperability statements and differential tests against independent implementations such as EVerest and exificient. What is unproven is labelled unproven." },
  { title = "Evidence trails", text = "Signed journals, a Merkle-tree ledger, OCMF receipts and a hash-chained log of every control decision. An auditor can replay what happened." },
  { title = "People decide", text = "Assistants run on a durable, policy-governed runtime. They prepare proposals; a person approves before anything is sent." },
]

adopt_kicker = "Adopt one piece at a time"
adopt_lead = "Nothing has to be replaced on day one. Start where the stack helps, keep the systems you run, or build something new."
adopt = [
  { title = "Use a crate", text = "Add one protocol or library to your product: OCPP, EEBUS, EDIFACT, exact metering quantities. Published on crates.io.", link = "@/docs/getting-started.md", link_text = "Getting started →" },
  { title = "Run a platform", text = "Run a platform's services next to your core system, for example market communication, § 14a control or a charging back office.", link = "@/docs/platforms.md", link_text = "The platforms →" },
  { title = "Speak the contracts", text = "Connect your own system through the published JSON Schemas and CloudEvents rules, and check your documents with the tests the platforms pass.", link = "@/docs/contracts.md", link_text = "The contracts →" },
  { title = "Build something new", text = "Energy sharing, a dynamic tariff or a flexibility service starts on tested market communication, device protocols and exact billing.", link = "@/docs/catalogue.md", link_text = "What is ready to use →" },
]

faq_kicker = "Questions"
faq = [
  { q = "What is Open Utility Stack?", a = "Open-source software for a multi-utility, typically a German Stadtwerk that supplies energy, runs the grid and meters, operates charge points and builds fibre. It consists of platforms and the open Rust crates they are built from." },
  { q = "Who is it for?", a = "Municipal utilities, grid, metering and charge point operators, fibre providers, their software teams and service providers, and startups. Device makers and integrators use single crates." },
  { q = "Can I use one part without the rest?", a = "Yes. Every crate is on crates.io and works on its own, and every platform runs next to existing systems. Platforms meet only through published contracts, never a shared database." },
  { q = "Is it ready for production?", a = "Not yet. Every member is pre-1.0 and none runs in production. Each member's documentation says what is proven and what is not." },
  { q = "Which standards does it implement?", a = "Among others EDI@Energy (EDIFACT, AS4), GPKE, WiM, MaBiS, Redispatch 2.0, § 14a EnWG, BSI TR-03109, EEBUS, OCPP, ISO 15118, OCPI, OCMF, IEC 61850, IEC 60870-5-104, CIM/CGMES, EN 16931 and SEPA. The standards map lists every one by member." },
  { q = "How does AI fit in?", a = "Assistants read, check and propose, for example an answer to a rejected market message; a person with the right role decides. Each operation declares how much an assistant may do, and the runtime enforces it. Models can run in your own data centre." },
  { q = "How is it licensed?", a = "Every member is dual-licensed under MIT OR Apache-2.0." },
]
+++
