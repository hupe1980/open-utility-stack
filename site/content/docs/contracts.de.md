+++
title = "Rollenverträge"
description = "Die Rollenverträge, die Plattformen von Open Utility Stack als JSON Schema austauschen: Inhalt, Sender und Empfänger, Standard und wie man Dokumente prüft."
weight = 27
updated = 2026-12-24
[extra]
data = "contracts"
group = "The stack"
short = "Contracts"
toc = false
+++

Ein Contract ist das JSON Schema eines Dokuments, das die Plattformen austauschen, mit
Beispielen und Fällen, die es ablehnen muss. Er ist Daten, kein Crate. Jedes System, das
einen Contract sendet oder empfängt, übernimmt eine Rolle im Stack: eine der Plattformen,
ein Herstellersystem hinter einem Adapter oder etwas, das Sie selbst schreiben.

## Wie man einen Contract nutzt

<div class="steps">
<div><b>1 · Nach der URN routen</b><p>Setzen Sie die URN des Contracts als <code>dataschema</code> des CloudEvents, unter Ihrem eigenen <code>type</code>. Empfänger routen danach, nie nach Ihrem Typnamen.</p></div>
<div><b>2 · Dokumente prüfen</b><p>Lassen Sie <code>uv run contracts/check.py order@1 out.json</code> in der CI über Ihre Ausgabe laufen. Der Prüfer validiert das Schema und die eigenen Regeln des Profils.</p></div>
<div><b>3 · Die Regeln lesen</b><p>Zustände, Codes und Abbildungen jedes Profils stehen im <a href="../../../contracts/README.md">README der Contracts</a>, die Regeln für den Umschlag unter <a href="../conventions/">Konventionen</a>.</p></div>
</div>

Übernehmen Sie die Dateien, die Sie nutzen, alle auf einmal aus
[`contracts.tar.gz`](../../../contracts.tar.gz) in Ihr Repository, und lassen Sie die CI
Ihre Kopie mit der ausgelieferten vergleichen.
