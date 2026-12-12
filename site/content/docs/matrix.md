+++
title = "Version matrix"
description = "Current version, activity and version drift of every Open Utility Stack member, generated from the repositories: which member depends on an outdated release."
weight = 25
updated = 2026-12-12
[extra]
data = "matrix"
group = "The stack"
toc = false
+++

The version matrix shows every member's current version and activity, and every place
where one member depends on an older minor version of another (*drift*). The stack is
coupled only through published crate versions, so drift is fixed in the member that
lags. The page is regenerated with `just matrix`.

