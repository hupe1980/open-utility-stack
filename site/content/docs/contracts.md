+++
title = "Role contracts"
description = "The role contracts Open Utility Stack platforms exchange as JSON Schema: what each says, who emits and consumes it, its standard, and how to check a document."
weight = 27
updated = 2026-12-24
[extra]
data = "contracts"
group = "The stack"
short = "Contracts"
toc = false
+++

A contract is the JSON Schema of a document the platforms exchange, with examples and
cases it must refuse. It is data, not a crate. Any system that emits or consumes a
contract takes a role in the stack: one of the platforms, a vendor system behind an
adapter, or something you write yourself.

## How to use a contract

<div class="steps">
<div><b>1 · Route by the URN</b><p>Set the contract's URN as the CloudEvent's <code>dataschema</code>, under your own <code>type</code>. Consumers route on it, never on your type name.</p></div>
<div><b>2 · Check your documents</b><p>Run <code>uv run contracts/check.py order@1 out.json</code> against your output in CI. It validates the schema and the profile's own rules.</p></div>
<div><b>3 · Read the rules</b><p>Each profile's states, codes and mappings are in the <a href="../../contracts/README.md">contracts README</a>; the envelope rules on <a href="../conventions/">Conventions</a>.</p></div>
</div>

Copy the files you use into your repository, all at once from
[`contracts.tar.gz`](../../contracts.tar.gz), and let CI compare your copy with the
served one.
