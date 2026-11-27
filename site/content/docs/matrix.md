+++
title = "Version matrix"
description = "Current versions, activity and intra-stack version drift, generated from the member repositories."
weight = 25
[extra]
data = "matrix"
group = "The stack"
toc = false
+++

The stack is coupled only through published crate versions. This page shows every
member's current version and every place where one member depends on an older minor
version of another (*drift*). Clearing the drift is the first item on the
[roadmap](@/docs/roadmap.md). Regenerate it with `just matrix`.

