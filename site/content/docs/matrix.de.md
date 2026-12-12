+++
title = "Versionsmatrix"
description = "Aktuelle Version, Aktivität und Versionsdrift jedes Mitglieds von Open Utility Stack, erzeugt aus den Repositories: wer von einem veralteten Release abhängt."
weight = 25
updated = 2026-12-12
[extra]
data = "matrix"
group = "The stack"
toc = false
+++

Die Versionsmatrix zeigt die aktuelle Version und Aktivität jedes Mitglieds und jede
Stelle, an der ein Mitglied von einer älteren Minor-Version eines anderen abhängt
(*Drift*). Der Stack ist nur über veröffentlichte Crate-Versionen gekoppelt; Drift wird
deshalb in dem Mitglied behoben, das zurückliegt. Die Seite wird mit `just matrix` neu
erzeugt.

