+++
title = "Contracts"
description = "Every role contract the platforms exchange: what it says, who emits and consumes it, the standard it profiles, and how to check a document against it."
weight = 27
[extra]
data = "contracts"
group = "The stack"
short = "Contracts"
toc = false
+++

A contract is data, not a crate: a JSON Schema with examples and cases it must refuse.
Any system that emits or consumes one takes a role in the stack, whether it is one of
the platforms, a vendor system behind an adapter, or something you write yourself.

<div class="steps">
<div><b>1 · Route by the URN</b><p>Set the contract's URN as the CloudEvent's <code>dataschema</code>, under your own <code>type</code>. Consumers route on it, never on your type name.</p></div>
<div><b>2 · Check your documents</b><p>Run the checker against your output in CI. It validates the schema and the profile's own rules.</p></div>
<div><b>3 · Read the rules</b><p>Each profile's states, codes and mappings are in the <a href="../../contracts/README.md">contracts README</a>; the envelope rules on <a href="../conventions/">Conventions</a>.</p></div>
</div>

Vendor the files you use, all at once from
[`contracts.tar.gz`](../../contracts.tar.gz), and let CI compare your copy with the
served one.
