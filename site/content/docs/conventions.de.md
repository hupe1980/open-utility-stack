+++
title = "Konventionen für die Anbindung an den Stack"
description = "Die Regeln für jedes System im Open Utility Stack: Owner von Contracts, CloudEvents-Profil, idempotente Kommandos, Autonomiestufen für KI, Versionierung."
weight = 26
updated = 2026-12-24
[extra]
group = "The stack"
short = "Konventionen"
+++

Die Konventionen sind die verbindlichen Regeln für jedes System, das mit Open Utility
Stack Contracts austauscht, ob Plattform, Adapter für ein Herstellersystem oder eigener
Code. Ein System, das sie befolgt, kann jede Rolle im Stack übernehmen, ohne dass jemand
anderes Code ändert.

- MUSS, SOLL und DARF entsprechen MUST, SHOULD und MAY in
  [BCP 14](https://www.rfc-editor.org/info/bcp14) (RFC 2119, RFC 8174); DARF NICHT steht
  für MUST NOT.
- Jede Regel hat eine Id, etwa `CE-3`. Die maschinenlesbaren Profile und ihr Prüfskript
  liegen im [Contracts-Ordner](https://hupe1980.github.io/open-utility-stack/contracts/README.md).
- **Version:** Konventionen 1, 29. November 2026. Eine Änderung, die eine Regel
  verschärft, ist eine neue Version.

## Welche Regeln gelten zwischen Plattformen (G1–G9)? {#seam-rules-g1-g9}

| Id | Regel | Geprüft durch |
|---|---|---|
| **G1** | **Jeder Contract hat genau einen Owner und wird als Daten veröffentlicht, nie als gemeinsames Crate.** Ein *Port* (ein Kommando, das eine Plattform erfüllt braucht) gehört dieser Plattform, ein *Event* seinem Emitter, ein *Rollen-Contract* (was jeder Erfüller einer Rolle emittiert, etwa `order@1`) dem Contracts-Katalog des Umbrella-Repositorys. Jeder ist ein JSON Schema plus eine Probe; Konsumenten schreiben oder generieren ihre eigenen Typen. | der Katalog enthält die Rollen-Contracts; G9 |
| **G2** | **Nach Contract routen, nicht nach Absender.** Ein Konsument MUSS Events nach `dataschema` auswählen, nie nach einem `type`-Präfix. Der Emitter behält seinen eigenen `type`-Namensraum (`de.<platform>.*`). | Konsumenten-Probe: dieselbe Payload unter fremdem `type` wird trotzdem verarbeitet |
| **G3** | **Standard-Payloads verwenden, wo es sie gibt:** TM Forum Open APIs für spartenübergreifende Strukturen (Auftrag, Verbrauch, Rechnung, Konto, Partei, Termin); BO4E in fester Version für Energie-Details; die EDI@Energy API-Webdienste wie veröffentlicht; OCPI-Konzepte für das Laden; EN 16931 für Rechnungen. Erweiterungen stehen in einem eigenen Namensraum, nie in einem Fork. | Schema-Review |
| **G4** | **Ein Event trägt den Geschäftszustand, den es verspricht, nicht nur einen Schlüssel.** Der Empfänger braucht keinen Lesezugriff auf den Absender, um zu handeln. Personenbezogene Daten begrenzt G7. | Probe ohne Zugangsdaten für Rückfragen |
| **G5** | **Kommandos sind idempotent, ihr Ergebnis kommt als Events.** Siehe [die Client-Referenz](#the-client-reference-and-idempotency). | REF-1 bis REF-6 |
| **G6** | **Rollen benennen, nicht Plattformen.** Konfiguration und Dokumentation sagen „das Vertragssystem“, „das Gateway für die Marktkommunikation“, nie einen Produktnamen. | Review von Konfigurationsschlüsseln und Dokumentation |
| **G7** | **Geschäftszustand verteilen, keine personenbezogenen Daten.** Jedes Event deklariert seine Klassifizierung (CE-6). Personenbezogene Daten, die nicht jeder Konsument braucht (Bankverbindung, Kontakt, Geburtsdatum), bleiben hinter einer Referenz: dem `dataref`-Claim-Check oder einem Aufruf mit den eigenen Zugangsdaten des Empfängers. Jede Rolle, die personenbezogene Daten hält, emittiert `erasure@1`, und jeder Konsument setzt es um. Crypto-Shredding ist eine zusätzliche Schutzschicht, kein Nachweis der Löschung. | Schema-Scan verteilter Events; Löschungs-Probe |
| **G8** | **Die Authentifizierung zwischen Plattformen bringt der Betreiber mit.** Webhooks werden mit [Standard Webhooks](https://www.standardwebhooks.com/) signiert. Kein nicht authentifizierter, zustandsändernder Endpunkt auf einem Netzwerk-Port. Kein gemeinsames statisches Geheimnis (ein API-Key oder Token, fest in beiden Seiten hinterlegt), mit dem sich eine Plattform bei einer anderen authentifiziert; der Betreiber setzt ein Gateway, OIDC oder ein Service Mesh davor. Ein Webhook-Signaturschlüssel (`whsec_`) je Paar, rotiert mit zwei während der Überlappung gültigen Schlüsseln, ist erlaubt. Ein Empfänger akzeptiert einen `webhook-timestamp`, der höchstens 300 Sekunden von seiner Uhr abweicht, in beide Richtungen; ein Absender signiert jeden Zustellversuch beim Senden und verwendet nie eine Signatur wieder. Eine Plattform, die OAuth-Access-Tokens des Betreibers annimmt, validiert sie als JWTs nach [RFC 9068](https://www.rfc-editor.org/rfc/rfc9068) (`typ` `at+jwt`, ihre eigene Audience); ein MCP-Endpunkt nennt den Issuer in Metadaten nach [RFC 9728](https://www.rfc-editor.org/rfc/rfc9728). | Probe: weist einen nicht signierten Webhook, einen 301 s alten Zeitstempel und einen nicht authentifizierten, zustandsändernden Aufruf ab; akzeptiert 299 s |
| **G9** | **Abhängigkeiten zeigen nach unten, nie zur Seite.** Eine Plattform hängt von eigenständigen Crates und Standard-Crates ab, nie vom internen Crate einer anderen Plattform. Ein Crate, das von keinem Plattform-Crate abhängt und keinen Stack kennt, ist eigenständig, auch im Repository einer Plattform. Eine domänenübergreifende Plattform (esales, fieldlink, konto, nameplate, trasse) hält Sparten-Crates aus ihrem Kern heraus: Nur ein Adapter-Crate, das einen ihrer Ports für eine Sparte erfüllt, darf von ihnen abhängen, und nur der unveröffentlichte Daemon bindet einen Adapter ein. | `just check`, aus der `Cargo.toml` jedes Mitglieds und `stack.toml` |

## Was ist das CloudEvents-Profil? {#the-cloudevents-profile}

Events zwischen Plattformen sind [CloudEvents 1.0.2](https://github.com/cloudevents/spec).
Dieses Profil legt fest, welche Erweiterungsattribute verwendet werden und wie.

| Id | Attribut | Regel |
|---|---|---|
| **CE-1** | `id`, `source` | Ein Konsument MUSS auf `source` + `id` deduplizieren, je authentifiziertem Absender; dasselbe Paar von einem anderen Absender ist ein Konflikt (`409`), kein Duplikat. Eine `id` hat höchstens 256 Zeichen und bleibt auch nach dem Wiederherstellen einer Datenbank eindeutig (eine UUIDv7 verwenden oder die Epoche der Datenbank in die Id aufnehmen). Der Mandant ist Teil von `source` (`https://estate.example/tenants/swm/esales`, wahlweise `…/emob/billd`); es gibt keine Mandanten-Erweiterung, und Konsumenten parsen nie über den Mandanten hinaus. |
| **CE-2** | `type` | `de.<platform>.<aggregate>.<event>` in der Vergangenheitsform: `de.esales.order.accepted`. Das Aggregat darf Punkte enthalten: `de.mako.gpke.lieferbeginn.completed`. Die Bedeutung kommt aus `dataschema` (G2). Subscriptions sind Filter der [CloudEvents Subscriptions API](https://github.com/cloudevents/spec/blob/main/subscriptions/spec.md): `exact` auf `dataschema` für einen Contract, `prefix` oder `suffix` auf `type` innerhalb eines Namensraums, der `sql`-Dialekt für einen Treffer in der Mitte (`type LIKE 'de.%.rechnung.%'`). Filter unterscheiden Groß- und Kleinschreibung; ein ungültiger Filter wird abgewiesen, nie übersprungen. Glob-Muster (`*`, `?`) sind keine Subscription-Sprache. |
| **CE-3** | `dataschema` | **Pflicht.** Eine absolute URI **ohne Fragment**, die das Schema von `data` benennt und nur die Major-Version trägt. Ein Rollen-Contract verwendet die `$id` seines Schemas (`urn:open-utility-stack:product-lifecycle:1`); ein Port oder Event die URI seines Owners mit der Major-Version im Pfad (`…/events/v1/<type>.json`). Eine einzeln gesendete Definition hat ihre eigene `$id` (`urn:open-utility-stack:order:1:request`). Konsumenten vergleichen exakt. |
| **CE-4** | `subject` | Die Geschäftsreferenz, um die es im Event geht, für Middleware, die `data` nicht lesen kann. Für das Ergebnis eines Kommandos MUSS sie gleich `data.client_reference` sein (REF-2); für ein anderes Objekt, das das Kommando geändert hat, ist sie dessen Id. Sonst optional. |
| **CE-5** | `partitionkey` | **Pflicht,** außer wo ein Profil keinen festlegt (`erasure@1` und seine Bestätigung): das Aggregat, um das es geht, etwa ein Vertrag oder ein Auftrag. Events mit demselben Schlüssel sind geordnet. Auf Kafka MUSS der Record-Key ihm gleich sein; Producer setzen ihn ausdrücklich. Über signierte Webhooks SOLL der Schlüssel eines Absenders die Partitionen begrenzen, in die er schreiben darf, und ein Empfänger DARF ein Event außerhalb davon abweisen. |
| **CE-6** | `dataclassification`, `dataregulation`, `datacategory` | `dataclassification` ist **Pflicht**: `public`, `internal`, `confidential` oder `restricted`, je Event gesetzt. Der Katalog gibt den Standardwert eines Typs vor; ein Emitter DARF ihn für ein Event anheben, nie absenken. Ein Event mit personenbezogenen Daten hat `GDPR` in `dataregulation` (eine kommagetrennte Liste). `datacategory` (`non-sensitive`, `standard`, `sensitive`, `special-category`) ist **Pflicht, sobald `dataregulation` gesetzt ist**. Ein Konsument MUSS ein Event ohne `dataclassification` oder mit einem Wert außerhalb dieser Listen abweisen. |
| **CE-7** | `correlationid`, `causationid` | Pflicht in jedem Event, das ein Kommando oder ein anderes Event ausgelöst hat: `correlationid` benennt die ganze Kette, `causationid` die `id` der direkten Ursache. Die Geschäftsreferenz bleibt in `data` (REF-1). |
| **CE-8** | `traceparent`, `tracestate` | Der Trace-Kontext von Hop zu Hop reist in den Headern des Transports (W3C Trace Context). Die Attribute tragen, wenn gesetzt, den Trace, der die Kette **begonnen** hat, und DÜRFEN NICHT je Hop neu geschrieben werden. Spans folgen den OpenTelemetry-Konventionen für [Messaging](https://opentelemetry.io/docs/specs/semconv/messaging/messaging-spans/) und [CloudEvents](https://opentelemetry.io/docs/specs/semconv/cloudevents/cloudevents-spans/): Der verarbeitende Span verlinkt auf den Entstehungskontext des Events, und ein Event aus mehreren Eingaben verlinkt jede davon. Trace-Ids sind zufällig oder, für reproduzierbare Wiederholungen, abgeleitet mit gelöschtem `random`-Flag nach W3C Level 2. |
| **CE-9** | `sequence` | Optional: ein Zähler je `partitionkey`, mit führenden Nullen, damit er lexikografisch sortiert, für Konsumenten, die Webhooks außer der Reihe erhalten. |
| **CE-10** | `authtype`, `authid` | Pflicht in Events, die ein Agent oder eine Person ausgelöst hat (AUT-6), für den Audit-Trail. Nur informativ; Sicherheit regelt G8. |
| **CE-11** | `deprecated`, `deprecationfrom`, `deprecationsunset`, `deprecationmigration` | In jedem Event einer Contract-Version gesetzt, die in ihrer Deprecation-Frist ist (siehe [Contract-Versionen](#contract-versions)). |
| **CE-12** | `time` | RFC 3339 in UTC (`Z`). Geschäftsdaten (ein Liefertag, ein Abrechnungszeitraum) stehen in `data`, mit ihrer Zeitzone. |

**Binding-Modi.** Über Webhooks reisen Events im **Structured Mode**
(`application/cloudevents+json`), weil die Signatur nach Standard Webhooks nur den Body
abdeckt. Über Kafka im Binary Mode, mit dem Record-Key nach CE-5. Ein Batch ist ein
JSON-Array strukturierter Events (`application/cloudevents-batch+json`), jedes einzeln
dedupliziert.

## Wie werden Kommandos idempotent? {#the-client-reference-and-idempotency}

Eine Übergabe zwischen Plattformen ist ein Kommando. Der Absender benennt es, und der Name
begleitet es bis zum Ende.

| Id | Regel |
|---|---|
| **REF-1** | Ein Kommando trägt `client_reference` im Body: 1 bis 128 druckbare ASCII-Zeichen, vom Absender gewählt, Byte für Byte verglichen, nie geparst, gekürzt oder normalisiert. Ihre Identität ist das Paar (authentifizierter Absender, `client_reference`). |
| **REF-2** | Jedes Event über das Ergebnis des Kommandos trägt `data.client_reference` unverändert und `subject` mit demselben Wert. Konsumenten MÜSSEN über `data.client_reference` korrelieren. Ein Event über ein Objekt, das das Kommando geändert hat (`product-lifecycle@1` nach `order@1`), hat eine eigene `id`, die Id des Objekts als `subject`, die `data.client_reference` des Kommandos und dieselbe `correlationid`. |
| **REF-3** | Über REST trägt das Kommando zusätzlich den HTTP-Header `Idempotency-Key` mit demselben Wert ([IETF-Draft](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) -09). |
| **REF-4** | Eine Wiederholung mit demselben Inhalt liefert die ursprüngliche Bestätigung. Abgewiesen als RFC 9457 Problem Details: dieselbe Referenz mit anderem Inhalt `422`; eine fehlende Referenz `400`; ein `Idempotency-Key`, der von `client_reference` abweicht, `400`; eine Wiederholung, während das erste noch läuft, `409` mit `Retry-After`. Ein Sender wiederholt bei `Retry-After`, einem `5xx` oder ohne Antwort und behandelt jeden anderen `4xx` als endgültig. Eine abgewiesene Referenz wird nie wiederverwendet. |
| **REF-5** | Der Empfänger veröffentlicht, wie lange er sich Referenzen merkt, mindestens 30 Tage. Eine Referenz, die danach erneut auftaucht, wird abgewiesen, nie ein zweites Mal ausgeführt. |
| **REF-6** | Das Ergebnis kommt als Lifecycle-Events (`order@1` für den Auftrag, `product-lifecycle@1` für das Produkt); die synchrone Antwort ist nur eine Bestätigung. |
| **REF-7** | **Marktnachrichten korrelieren über ihr vollständiges Referenz-Tupel**, nie allein über eine MaLo, MeLo oder Dokumentnummer: BGM-Dokumentnummer und Vorgangsnummer der ursprünglichen Nachricht (REQOTE, QUOTES, ORDERS und ORDRSP haben keine), die Marktpartner-Ids beider Seiten mit ihren Rollen und die Richtung. Siehe [Marktkorrelation](https://hupe1980.github.io/open-utility-stack/contracts/common/market-correlation.md). |

`client_reference` ist ein fachlicher Name, der in Briefen und Telefonaten genannt wird;
`correlationid` ist eine technische Ketten-Id, die die Laufzeit setzt (CE-7). Ein
Wiederholungsversuch bekommt eine neue `id` und dieselbe `client_reference`.

## Wie viel darf ein KI-Agent? {#autonomy-levels}

Jede Operation, die ein Agent aufrufen kann, deklariert eine von vier Stufen, und die
Laufzeit setzt sie durch, nie ein Prompt.

| Stufe | Bedeutung | Mechanismus | MCP-Tool-Annotations |
|---|---|---|---|
| `read` | beantwortet Fragen | ein einfacher Tool-Aufruf | `readOnlyHint: true` |
| `propose` | legt einen Entwurf, eine Antwort oder eine Freigabeanfrage an | der Kern speichert den Vorschlag | `readOnlyHint: false`, `destructiveHint: false` |
| `act-with-approval` | führt aus, nachdem eine Person genau diesen Aufruf freigegeben hat | eine Freigabe in agentplane, gebunden an die Argumente des Aufrufs | wie bei der Operation |
| `act` | führt selbstständig aus | durch Policy abgesichert und im Journal protokolliert | wie bei der Operation; `idempotentHint` nur dann true, wenn REF-4 gilt |

| Id | Regel |
|---|---|
| **AUT-1** | Die Stufe wird je Operation in der OpenAPI-Erweiterung `x-mcp` deklariert (`"x-mcp": {"level": "read"}`); ein Tool ohne REST-Gegenstück deklariert sie in seinem MCP-`_meta` unter demselben Schlüssel. Eine MCP-Oberfläche mit einer Operation ohne Stufe startet nicht und nennt das Tool. |
| **AUT-2** | Die Obergrenze folgt aus der Entscheidungsklasse dessen, worauf die Operation wirkt. **D0** betrieblich, ohne Wirkung auf eine Person: bis `act`. **D1** ein umkehrbarer Geschäftsschritt: `act` nur innerhalb eines Rahmens, den eine Person freigegeben hat, mit dokumentiertem Weg zurück. **D2** erheblich für eine Person (Bonität, Ablehnung oder Beendigung eines Vertrags, Mahnwesen bis zur Versorgungsunterbrechung): `propose`, und die Entscheidung der Person läuft als `act-with-approval`. **D3** ein Gerät, ein Grenzwert, das Netz: `read` und `propose` für eine Erklärung; keine KI im Steuerungspfad. |
| **AUT-3** | **Nie `act` als Voreinstellung** für eine Operation, die Geld bewegt, einen Vertrag schließt oder ändert, ein Gerät schaltet oder die Versorgung begrenzt (§ 14a EnWG, eine Sperrung). Eine Anhebung braucht D1 und einen Rahmen. |
| **AUT-4** | Die Laufzeit setzt die Stufe durch (das Policy-Gate von agentplane, Cedar): Das Modell sieht nie ein Tool oberhalb seiner Stufe. MCP-Annotations passen zur Stufe, sind aber Hinweise, nie die Durchsetzung. |
| **AUT-5** | Maßgebliche Berechnungen bleiben deterministisch: Preise, Mengen, Grenzwerte, Rechnungen, Fristen, EDIFACT. Ein Agent darf sie vorschlagen oder erklären; der Kern rechnet nach und prüft, bevor etwas wirksam wird. |
| **AUT-6** | Jedes Event, das ein Agent auslöst, trägt `authtype` und `authid` (CE-10), und das Journal hält seine Entscheidung mit den Eingaben fest, die er gesehen hat. |

## Welche Health-Checks und Metriken liefert ein Daemon? {#operations}

| Id | Regel |
|---|---|
| **OPS-1** | Ein Daemon SOLL `/livez`, `/readyz` und OpenMetrics unter `/metrics` auf einem separaten Betriebs-Listener anbieten, nie auf dem öffentlichen Port. Metriknamen beginnen mit dem Plattformnamen (`fms_`, `ems_`). `service.name` von OpenTelemetry ist der Daemon, `service.namespace` die Plattform, damit gleichnamige Daemons unterscheidbar bleiben; Images heißen `<platform>-<daemon>`. Kein Label trägt personenbezogene Daten (Anschrift, Zähler, Messwert, Konto, Zertifikatsinhaber). |

## Wie werden Contracts versioniert? {#contract-versions}

- **JSON Schema ist der Contract.** AsyncAPI-3-Dokumente dürfen daraus generiert werden,
  nie umgekehrt.
- **Producer-Schemas sind geschlossen** (`additionalProperties: false`). **Konsumenten
  sind tolerante Leser:** Sie ignorieren unbekannte Felder (kein `deny_unknown_fields`)
  und prüfen Empfangenes nie gegen das geschlossene Producer-Schema.
- **Additiv behält das `dataschema`; ein Breaking Change ist eine neue Major-Version mit
  neuer URI.** Die CI prüft jede OpenAPI-Änderung mit `oasdiff breaking` und jede
  Änderung eines Event-Schemas auf Kompatibilität.
- **Vor der Produktion ist ein Breaking Change ein harter Schnitt:** Die neue
  Major-Version ersetzt die alte im selben Release, altes Schema und alter Codepfad werden
  entfernt, Emitter und Konsumenten werden gemeinsam released, und das CHANGELOG sagt, was
  gebrochen wurde. Keine CE-11-Attribute, keine doppelte Emission.
- **Ab dem ersten Produktions-Deployment einer Plattform** (im CHANGELOG angekündigt)
  bleibt die vorherige Major-Version mindestens 12 Monate unterstützt, angekündigt mit
  CE-11 und im Katalog.
- **Jeder Contract liefert eine Probe**, die jeder Implementierer gegen sein eigenes
  System laufen lässt.
