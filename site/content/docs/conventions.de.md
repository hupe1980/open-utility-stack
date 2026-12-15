+++
title = "Konventionen für die Anbindung an den Stack"
description = "Die MUSS- und SOLL-Regeln für die Anbindung an Open Utility Stack: Owner von Contracts, CloudEvents-Profil, idempotente Kommandos, Autonomiestufen für KI."
weight = 26
updated = 2026-12-15
[extra]
group = "The stack"
short = "Konventionen"
+++

Die Konventionen sind die verbindlichen Regeln für jedes System, das mit Open Utility
Stack Contracts austauscht: eine Plattform, ein Adapter für ein Herstellersystem oder Ihr
eigener Code. Ein System, das sie befolgt, kann jede Rolle im Stack übernehmen, ohne dass
jemand anderes Code ändert.

- MUSS, SOLL und DARF entsprechen MUST, SHOULD und MAY in
  [BCP 14](https://www.rfc-editor.org/info/bcp14) (RFC 2119, RFC 8174): MUSS für MUST,
  DARF NICHT für MUST NOT, SOLL für SHOULD, DARF oder KANN für MAY.
- Jede Regel hat eine Id, etwa `CE-3`, und sagt, wie sie geprüft wird. Die
  Konformitäts-Probes melden je Id bestanden, nicht bestanden oder nicht unterstützt.
- **Version:** Konventionen 1, 29. November 2026. Eine Änderung, die eine Regel
  verschärft, bekommt eine neue Version, wie jeder Contract, mit einer Deprecation-Frist,
  sobald der Stack in Produktion läuft.

## Welche Regeln gelten zwischen Plattformen (G1–G9)? {#seam-rules-g1-g9}

| Id | Regel | Geprüft durch |
|---|---|---|
| **G1** | **Jeder Contract hat genau einen Owner und wird als Daten veröffentlicht, nie als gemeinsames Crate.** Ein *Port* (ein Kommando, das eine Plattform von jemandem erfüllt braucht) gehört dieser Plattform; ein *Event* seinem Emitter; ein *Rollen-Contract* (was jeder Erfüller einer Rolle emittiert, etwa `order@1` oder `appointment@1`) ist ein Profil des Standards, dem er folgt, und liegt im Contracts-Katalog des Umbrella-Repositorys. Alle drei sind JSON Schema plus eine Probe. Konsumenten generieren oder schreiben ihre eigenen Typen. Der veröffentlichte Event-Katalog einer Plattform (Typnamen, Schema-URIs, Payload-Typen) ist kein Contract; das Schema ist es. | der Katalog nennt je Contract einen Owner; kein Mitglied hängt vom Crate einer anderen Plattform ab (`just check`) |
| **G2** | **Events werden nach Contract geroutet, nicht nach Absender.** Ein Konsument MUSS Events nach `dataschema` auswählen, nie nach einem `type`-Präfix. Der Emitter behält seinen eigenen `type`-Namensraum (`de.<platform>.*`). | Konsumenten-Probe: dieselbe Payload unter einem fremden `type` wird trotzdem verarbeitet |
| **G3** | **Wo es eine Standard-Payload gibt, wird sie verwendet.** TM Forum Open APIs für spartenübergreifende Strukturen (Auftrag, Verbrauch, Rechnung, Konto, Partei, Termin); BO4E, in fester Version, für Energie-Details; die EDI@Energy API-Webdienste genau wie veröffentlicht; OCPI-Konzepte für das Laden; EN 16931 für Rechnungen. Erweiterungen sind Attribute in einem eigenen Namensraum, nie ein Fork. | Schema-Review; Erweiterungen liegen unter einem Namensraum |
| **G4** | **Events tragen den Geschäftszustand, den sie versprechen, nicht nur einen Schlüssel.** Ein Empfänger braucht keinen Lesezugriff auf den Absender, um zu handeln. Personenbezogene Daten begrenzt G7. | das Schema hat die Zustandsfelder; Probe ohne Zugangsdaten für Rückfragen |
| **G5** | **Kommandos sind idempotent, und ihr Ergebnis kommt als Events.** Siehe [die Client-Referenz](#the-client-reference-and-idempotency). | REF-1 bis REF-6 |
| **G6** | **Rollen benennen, nicht Plattformen.** Konfiguration und Dokumentation sagen „das Vertragssystem“, „das Gateway für die Marktkommunikation“, nie einen Produktnamen. | Konfigurationsschlüssel und Dokumentation nennen Rollen |
| **G7** | **Geschäftszustand verteilen, keine personenbezogenen Daten.** Jedes Event deklariert seine Klassifizierung (CE-6). Personenbezogene Daten, die nicht jeder Konsument braucht (Bankverbindung, Kontakt, Geburtsdatum), bleiben hinter einer Referenz: dem `dataref`-Claim-Check oder einem Aufruf mit den eigenen Zugangsdaten des Empfängers. Jede Rolle, die personenbezogene Daten hält, emittiert `erasure@1`, und jeder Konsument setzt es um. Crypto-Shredding ist eine zusätzliche Schutzschicht, kein Nachweis der Löschung. | Schema-Scan auf personenbezogene Felder in verteilten Events; Löschungs-Probe |
| **G8** | **Plattformen erfinden keine Authentifizierung untereinander; der Betreiber bringt sie mit.** Webhooks werden mit [Standard Webhooks](https://www.standardwebhooks.com/) signiert. Kein nicht authentifizierter, zustandsändernder Endpunkt auf einem Netzwerk-Port. Kein gemeinsames statisches Geheimnis (ein API-Key oder Bearer-Token, fest in beiden Seiten hinterlegt) als Weg, auf dem eine Plattform eine andere authentifiziert: Der Betreiber setzt seinen eigenen Standard davor (ein Gateway, OIDC, ein Service Mesh). Ein Webhook-Signaturschlüssel (`whsec_`) je Absender und Empfänger, rotiert mit zwei während der Überlappung akzeptierten Schlüsseln, gilt nicht als gemeinsames statisches Geheimnis. Ein Empfänger akzeptiert einen `webhook-timestamp`, der höchstens 300 Sekunden von seiner eigenen Uhr abweicht, in beide Richtungen (die Toleranz der Referenzbibliotheken); ein Absender signiert jeden Zustellversuch beim Senden und verwendet nie eine alte Signatur wieder. Wo eine Plattform ihren Aufrufer kennen muss, wählt sie selbst, wie. Eine Plattform, die OAuth-Access-Tokens des Betreibers annimmt, validiert sie als JWTs nach [RFC 9068](https://www.rfc-editor.org/rfc/rfc9068) (`typ` `at+jwt`, ihre eigene Audience); ein MCP-Endpunkt nennt den Issuer in Metadaten nach [RFC 9728](https://www.rfc-editor.org/rfc/rfc9728). | Probe: nicht signierte Webhooks werden abgewiesen; ein 301 Sekunden alter Zeitstempel wird abgewiesen, ein 299 Sekunden alter akzeptiert; ein zustandsändernder Endpunkt auf einem Netzwerk-Port weist einen nicht authentifizierten Aufruf ab |
| **G9** | **Abhängigkeiten zeigen nach unten, nie zur Seite.** Eine Plattform hängt von eigenständigen Crates und Standard-Crates ab, nie vom internen Crate einer anderen Plattform. Eine Crate wird danach beurteilt, wovon es abhängt, nicht nach dem Workspace, in dem es liegt: Eine Crate, das von keinem Plattform-Crate abhängt und keinen Stack kennt, ist eigenständig, auch wenn es im Repository einer Plattform entwickelt wird. Eine domänenübergreifende Plattform (esales, fieldlink, konto, nameplate, trasse) hängt von keinem Sparten-Crate ab. | `just check`, aus `cargo metadata` und `stack.toml` |

## Was ist das CloudEvents-Profil? {#the-cloudevents-profile}

Events zwischen Plattformen sind [CloudEvents 1.0.2](https://github.com/cloudevents/spec).
Erweiterungen haben in CloudEvents keinen offiziellen Status, deshalb legt dieses Profil
genau fest, welche verwendet werden und wie.

| Id | Attribut | Regel |
|---|---|---|
| **CE-1** | `id`, `source` | `source` + `id` ist eindeutig, deshalb MUSS ein Konsument auf diesem Paar deduplizieren, je authentifiziertem Absender: Dasselbe Paar von einem anderen Absender ist kein Duplikat, sondern ein Konflikt (`409`), weil `source` nur ist, was der Absender behauptet. Eine `id` hat höchstens 256 Zeichen und bleibt über eine Wiederherstellung hinweg eindeutig: Ein Zähler, den eine wiederhergestellte Datenbank zurückdreht, ist keine Id (eine UUIDv7 verwenden oder die Epoche der Datenbank in die Id aufnehmen). Der Mandant ist Teil von `source`, zum Beispiel `https://estate.example/tenants/swm/esales`; es gibt keine Mandanten-Erweiterung. Die emittierende Komponente darf auf die Plattform folgen (`…/tenants/swm/emob/billd`); Konsumenten parsen nie über den Mandanten hinaus. |
| **CE-2** | `type` | `de.<platform>.<aggregate>.<event>` in der Vergangenheitsform: `de.esales.order.accepted`. Das Aggregat darf Punkte enthalten, wo eine Plattform Aggregate gruppiert: `de.mako.gpke.lieferbeginn.completed`, `de.fms.flex.request.sent`. Die Bedeutung kommt aus `dataschema` (G2). **Subscriptions** werden als Filter der [CloudEvents Subscriptions API](https://github.com/cloudevents/spec/blob/main/subscriptions/spec.md) (ein Working Draft) geschrieben: `exact` auf `dataschema` für einen Contract (G2), `prefix: "de.ems.grid."` oder `suffix: ".erased"` auf `type` innerhalb eines Namensraums; ein Treffer in der Mitte ist der `sql`-Dialekt (`type LIKE 'de.%.rechnung.%'`). Filter unterscheiden Groß- und Kleinschreibung, und ein ungültiger Filter wird abgewiesen, nie übersprungen. Glob-Muster (`*`, `?`) sind keine Subscription-Sprache. |
| **CE-3** | `dataschema` | **Pflicht.** Die URI des Contracts, nur mit seiner Major-Version: `urn:open-utility-stack:product-lifecycle:1` für einen Rollen-Contract (die `$id` des Schemas in `contracts/` des Umbrella-Repositorys), die eigene URI des Owners für einen Port oder ein Event, die die Major-Version im Pfad tragen MUSS (`…/events/v1/<type>.json`); ein älterer Pfad ohne Version wird für die Deprecation-Frist weiter ausgeliefert (CE-11). Sie ist eine absolute URI **ohne Fragment**, wie CloudEvents sie typisiert (RFC 3986 § 4.3), und benennt das Schema von `data` selbst, nicht ein Umschlag-Schema. Eine Definition, die einzeln gesendet wird, hat ihre eigene `$id`: `urn:open-utility-stack:erasure:1:confirmation`, `urn:open-utility-stack:order:1:request`. Konsumenten vergleichen sie exakt. Eine additive Änderung behält die URI; eine Breaking Change bekommt eine neue Major-Version und eine neue URI (siehe [Contract-Versionen](#contract-versions)). |
| **CE-4** | `subject` | Die Geschäftsreferenz, um die es im Event geht, zum Filtern durch Middleware, die `data` nicht lesen kann. Für das Ergebnis eines Kommandos MUSS sie gleich `data.client_reference` sein (REF-2). Ein Event über ein anderes Objekt, das das Kommando geändert hat (ein Produkt, das ein Auftrag angelegt hat), hat die Id dieses Objekts als `subject`. Sonst optional. |
| **CE-5** | `partitionkey` | **Pflicht,** außer wo die Contracts-Tabelle keinen festlegt (`erasure@1` und seine Confirmation, die kein Aggregat benennen): das Aggregat, um das es im Event geht, etwa ein Vertrag oder ein Auftrag. Events mit demselben Schlüssel sind geordnet. Auf Kafka MUSS der Record-Key ihm gleich sein; das Binding bildet ihn standardmäßig nicht ab, deshalb aktiviert jeder Producer diese Zuordnung. Über signierte Webhooks SOLL der Schlüssel eines Absenders die Partitionen begrenzen, in die er schreiben darf (der Schlüssel eines Standorts, die Events dieses Standorts), und ein Empfänger DARF ein Event außerhalb davon abweisen. |
| **CE-6** | `dataclassification`, `dataregulation`, `datacategory` | `dataclassification` ist **Pflicht**: `public`, `internal`, `confidential` oder `restricted`. Sie wird **je Event** gesetzt: Ein Katalogeintrag gibt den Standardwert für seinen Typ vor, und ein Emitter DARF ihn für ein einzelnes Event anheben (ein Alarm zur Batterie eines einzelnen Haushalts ist personenbezogen), aber nie absenken. In Events mit personenbezogenen Daten enthält `dataregulation` den Wert `GDPR` (das Attribut ist eine kommagetrennte Liste: `GDPR,ISO-27001` ist gültig). `datacategory` (`non-sensitive`, `standard`, `sensitive` oder `special-category`) ist **Pflicht, sobald `dataregulation` gesetzt ist**; ein Empfänger nimmt nie einen Standardwert an. Dieses Profil schließt die Listen: Ein Konsument MUSS ein Event abweisen, dem `dataclassification` fehlt oder das einen Wert außerhalb der Liste trägt. |
| **CE-7** | `correlationid`, `causationid` | Pflicht in jedem Event, das ein Kommando oder ein anderes Event ausgelöst hat: `correlationid` ist die ganze Kette, `causationid` die `id` der direkten Ursache. Diese sind technisch; die Geschäftsreferenz bleibt in `data` (REF-1). |
| **CE-8** | `traceparent`, `tracestate` | Der Trace-Kontext von Hop zu Hop reist in den Headern des Transports (W3C Trace Context). Die Attribute tragen, wenn gesetzt, den Trace, der die Kette **begonnen** hat, und DÜRFEN NICHT je Hop neu geschrieben werden. **Spans folgen den semantischen Konventionen von OpenTelemetry für [Messaging](https://opentelemetry.io/docs/specs/semconv/messaging/messaging-spans/)- und [CloudEvents](https://opentelemetry.io/docs/specs/semconv/cloudevents/cloudevents-spans/)-Spans:** Der Span, der ein Event verarbeitet, SOLL auf den Entstehungskontext des Events verlinken, gelesen aus dessen `traceparent`; er DARF diesen Kontext nur dann als Parent übernehmen, wenn ein einzelnes Event außerhalb jedes anderen Spans verarbeitet wird, und es wird NICHT EMPFOHLEN, wenn er innerhalb eines anderen Spans läuft. Ein Event, das aus mehreren Eingaben entsteht, setzt den Trace seines eigenen Prozesses fort, verlinkt jede Eingabe und benennt seine direkte Ursache über `causationid` (CE-7). Der Link liegt am exportierten Span, nicht in einem CloudEvents-Attribut. Spans tragen `cloudevents.event_id` und `cloudevents.event_source` (Pflicht) sowie `cloudevents.event_type`, `cloudevents.event_subject` (empfohlen). **Trace-Ids** sind zufällig oder abgeleitet (damit wiederholt eingespielte Eingaben identische Events ergeben), dann mit gelöschtem `random`-Flag nach W3C Level 2; in beiden Fällen ist eine Id je Trace eindeutig. |
| **CE-9** | `sequence` | Optional: ein Zähler je `partitionkey`, lexikografisch geordnet (mit führenden Nullen), für Konsumenten, die Webhooks außer der Reihe erhalten. |
| **CE-10** | `authtype`, `authid` | Pflicht in Events, die ein Agent oder eine Person ausgelöst hat (AUT-6): wer gehandelt hat, für den Audit-Trail. Nur informativ; Sicherheit regelt G8. |
| **CE-11** | `deprecated`, `deprecationfrom`, `deprecationsunset`, `deprecationmigration` | Vom Emitter in jedem Event einer Contract-Version gesetzt, die in ihrer Deprecation-Frist ist (mindestens 12 Monate). Vor der Produktion gibt es keine Frist (siehe Contract-Versionen). |
| **CE-12** | `time` | RFC 3339 mit UTC-Offset `Z`. Geschäftsdaten (ein Liefertag, ein Abrechnungszeitraum) stehen in `data` und nennen ihre Zeitzone. |

**Binding-Modi.** Über Webhooks reisen Events im **Structured Mode**
(`application/cloudevents+json`): Die Signatur nach Standard Webhooks deckt nur den Body
ab, Attribute, die im Binary Mode als HTTP-Header gesendet werden, wären also nicht
signiert. Über Kafka im Binary Mode, mit dem Record-Key nach CE-5. Batches sind
JSON-Arrays strukturierter Events (`application/cloudevents-batch+json`), jedes einzeln
dedupliziert (CE-1).

## Wie werden Kommandos idempotent? {#the-client-reference-and-idempotency}

Eine Übergabe zwischen Plattformen ist ein Kommando. Der Sender benennt es, und der Name
begleitet es bis zum Ende.

| Id | Regel |
|---|---|
| **REF-1** | Ein Kommando trägt `client_reference` in seinem Body: eine opake Zeichenkette aus 1 bis 128 druckbaren ASCII-Zeichen, vom Absender gewählt, Byte für Byte verglichen. Der Empfänger parst, kürzt oder normalisiert sie nie. Ihre Identität ist das Paar (authentifizierter Absender, `client_reference`), sodass zwei Absender nicht kollidieren können. |
| **REF-2** | Jedes Event über das Ergebnis des Kommandos trägt `data.client_reference` unverändert und `subject` mit demselben Wert (CE-4). `data` ist normativ: Ein Konsument MUSS über `data.client_reference` korrelieren. `subject` erlaubt einem Broker das Filtern, und die beiden DÜRFEN NICHT voneinander abweichen. Das Ergebnis ist das Profil, das auf das Kommando antwortet (`order@1` für einen Auftrag). Ein Event über ein Objekt, das das Kommando geändert hat (`product-lifecycle@1`), ist ein eigenes Event: eigene `id`, als `subject` die Id des Objekts, `data.client_reference` weiterhin die des Kommandos, dieselbe `correlationid`. |
| **REF-3** | Über REST trägt das Kommando zusätzlich den HTTP-Header `Idempotency-Key` mit demselben Wert, wie im [Idempotency-Key-Draft](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) der IETF (Draft -09). |
| **REF-4** | Ein wiederholtes Kommando mit demselben Inhalt gibt die ursprüngliche Bestätigung zurück. Dieselbe Referenz mit anderem Inhalt wird mit `422` abgewiesen, eine fehlende Referenz mit `400`, ein `Idempotency-Key`, der von der `client_reference` im Body abweicht, mit `400`, eine Wiederholung, während das erste noch verarbeitet wird, mit `409`, jeweils als RFC 9457 Problem Details. Eine Abweisung ist endgültig: Eine Referenz wird nie wiederverwendet. |
| **REF-5** | Der Empfänger veröffentlicht, wie lange er sich Referenzen merkt, und das sind mindestens 30 Tage. Eine Referenz, die nach diesem Zeitraum erneut auftaucht, wird abgewiesen, nicht ein zweites Mal ausgeführt. |
| **REF-6** | Das Ergebnis kommt als Lifecycle-Events, für einen Auftrag die Zustände von `order@1` (`acknowledged`, `rejected`, `inProgress`, `completed`, `failed`, …) und für das Produkt `product-lifecycle@1`; die synchrone Antwort ist nur eine Bestätigung. |
| **REF-7** | **Marktnachrichten korrelieren über ihr vollständiges Referenz-Tupel**, nie allein über eine MaLo, eine MeLo oder eine Dokumentnummer: die BGM-Dokumentnummer und die Vorgangsnummer (CNI) der ursprünglichen Nachricht (REQOTE, QUOTES, ORDERS und ORDRSP haben keine, dort steht ihre Dokumentnummer allein), die Marktpartner-Ids beider Seiten mit ihren Rollen und die Richtung. An einer Lokation können mehrere Prozesse gleichzeitig laufen, und Nummern wiederholen sich zwischen Marktpartnern. Die Regeln stehen in `common/market-correlation.md` der Contracts. |

Die Client-Referenz ist ein fachlicher Name, vom System einer Person gewählt und in Briefen
und Telefonaten genannt. `correlationid` ist eine technische Ketten-Id, die die Laufzeit
setzt (CE-7). Beide auseinanderhalten: Ein Wiederholungsversuch bekommt eine neue `id` und
dieselbe `client_reference`.

## Wie viel darf ein KI-Agent? {#autonomy-levels}

Ein KI-Agent entscheidet nie selbst, wie viel er darf. Jede Operation, die er aufrufen
kann, deklariert eine von vier Stufen, und die Laufzeit setzt sie durch, nie ein Prompt.

| Stufe | Bedeutung | Mechanismus | MCP-Tool-Annotations |
|---|---|---|---|
| `read` | beantwortet Fragen | ein einfacher Tool-Aufruf | `readOnlyHint: true` |
| `propose` | legt einen Entwurf, eine Antwort oder eine Freigabeanfrage an; die Entscheidung bleibt beim System | der Kern speichert den Vorschlag | `readOnlyHint: false`, `destructiveHint: false` |
| `act-with-approval` | führt aus, nachdem eine Person genau diesen Aufruf freigegeben hat | eine Aufsichtsaufgabe in agentplane | wie bei der Operation; die Freigabe ist an die Argumente des Aufrufs gebunden |
| `act` | führt selbstständig aus | durch Policy abgesichert und im Journal protokolliert | wie bei der Operation, mit `idempotentHint` nur dann true, wenn REF-4 gilt |

| Id | Regel |
|---|---|
| **AUT-1** | Die Stufe wird je Operation in der OpenAPI-Erweiterung `x-mcp` deklariert, neben dem Tool-Namen. Ein Tool ohne REST-Gegenstück deklariert sie in seinem MCP-`_meta` unter demselben Schlüssel (`"x-mcp": {"level": "read"}`). **Eine Operation ohne deklarierte Stufe wird keinem Agenten angeboten**: Die MCP-Oberfläche, die sie tragen würde, startet nicht und nennt das Tool; sie lässt das Tool nie stillschweigend weg. |
| **AUT-2** | Die Obergrenze ergibt sich aus der Entscheidungsklasse dessen, worauf die Operation wirkt: **D0** betrieblich (keine Wirkung auf eine Person): bis `act`. **D1** umkehrbarer Geschäftsschritt: `act` nur innerhalb eines Rahmens, den eine Person freigegeben hat, mit einem dokumentierten Weg zurück. **D2** erheblich für eine Person (Bonität, Ablehnung oder Beendigung eines Vertrags, Mahnwesen bis zur Versorgungsunterbrechung): `propose`; die Entscheidung der Person wird dann per `act-with-approval` ausgeführt. **D3** ein Gerät, ein Grenzwert, das Netz: `read` und `propose` für eine Erklärung; keine KI im Steuerungspfad. |
| **AUT-3** | **Nie `act` als Voreinstellung** für eine Operation, die Geld bewegt, einen Vertrag schließt oder ändert, ein physisches Gerät schaltet oder die Versorgung eines Kunden begrenzt (§ 14a EnWG, eine Sperrung). Eine Anhebung braucht D1 und einen Rahmen (AUT-2). |
| **AUT-4** | Die Durchsetzung liegt in der Laufzeit (dem Policy-Gate von agentplane, Cedar), nicht im Modell: Das Modell sieht nie ein Tool oberhalb seiner Stufe. MCP-Annotations passen zur Stufe, damit Clients eine Person warnen können, sind aber nicht vertrauenswürdige Hinweise, nie die Durchsetzung. |
| **AUT-5** | Maßgebliche Berechnungen bleiben deterministisch: Preise, Mengen, Grenzwerte, Rechnungen, Fristen, EDIFACT. Ein Agent darf sie vorschlagen oder erklären; bevor etwas wirksam wird, rechnet der Kern es nach und prüft es. |
| **AUT-6** | Jedes Event, das ein Agent auslöst, trägt `authtype` und `authid` (CE-10), und seine Entscheidung steht im Journal, zusammen mit den Eingaben, die er gesehen hat. |

## Welche Health-Checks und Metriken liefert ein Daemon? {#operations}

Eine Regel, damit Probes und Dashboards eines Betreibers auf jeder Plattform gleich
funktionieren.

| Id | Regel |
|---|---|
| **OPS-1** | Ein Daemon SOLL `/livez`, `/readyz` (die Kubernetes-Namen) und OpenMetrics unter `/metrics` auf einem separaten Betriebs-Listener anbieten, nie auf dem öffentlichen Port. Metriknamen beginnen mit dem Namen der Plattform (`fms_`, `ems_`). Die Telemetrie nennt den Daemon als `service.name` von OpenTelemetry und die Plattform als `service.namespace`, damit die drei `accountingd`s unterscheidbar bleiben; Images heißen `<platform>-<daemon>`. Kein Label trägt personenbezogene Daten: keine Anschrift, kein Zähler, kein Messwert, kein Konto und kein Zertifikatsinhaber. |

## Wie Contracts versioniert werden {#contract-versions}

- **JSON Schema ist der Contract.** AsyncAPI-3-Dokumente dürfen daraus für die
  Auffindbarkeit generiert werden, nie umgekehrt.
- **Producer-Schemas sind geschlossen** (`additionalProperties: false`), damit eine
  additive Änderung als kompatibel nachgewiesen werden kann. **Konsumenten sind tolerante
  Leser:** Sie ignorieren ein Feld, das sie nicht kennen, und weisen ein Profil deswegen nie
  ab (kein `deny_unknown_fields`), damit eine additive Änderung niemanden bricht.
- **Eine additive Änderung behält das `dataschema`; eine Breaking Change ist eine neue
  Major-Version und eine neue URI.** `oasdiff breaking` prüft jede OpenAPI-Änderung, eine
  Schema-Kompatibilitätsprüfung jede Event-Änderung, in der CI.
- **Vor der Produktion ist eine Breaking Change ein harter Schnitt.** Solange kein Deployment
  des Emitters oder eines Konsumenten in Produktion läuft, ersetzt die neue Major-Version
  die alte im nächsten Release: Das alte Schema und der alte Codepfad werden entfernt, das
  CHANGELOG sagt, was gebrochen wurde, keine CE-11-Attribute, keine doppelte Emission.
  Emitter und Konsumenten werden gemeinsam released. Die neue URI sorgt trotzdem dafür, dass
  ein Konsument, der noch nicht umgestellt hat, das Event abweist, statt es falsch zu lesen.
- **Ab dem ersten Produktions-Deployment**, das die Plattform in ihrem CHANGELOG ankündigt,
  bleibt die vorherige Major-Version mindestens 12 Monate unterstützt, angekündigt mit CE-11
  und im Katalog.
- **Konformität wird von der Spezifikation getrieben.** Jeder Contract liefert eine Probe,
  die jeder Implementierer gegen sein eigenes System laufen lässt, sodass jeder Hersteller
  seinen Adapter nachweisen kann.
