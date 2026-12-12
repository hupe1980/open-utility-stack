+++
title = "Open Utility Stack"
template = "index.html"

[extra]
sectors = ["Energie", "E-Mobilität", "Telekommunikation", "Spartenübergreifend"]
status_note = "<strong>Experimentell</strong> · vor 1.0 · APIs und Contracts können sich ändern"
h1 = "Das offene, nachprüfbare Betriebssystem für das Stadtwerk."
lead = "Vierzehn Plattformen leisten, was ein Stadtwerk der Zukunft tut: Marktkommunikation, Smart-Meter-Gateway-Administration, Flexibilität im Haus und im Netz, Niederspannungsnetzplanung, virtuelle Kraftwerke, Betriebskosten und Mieterstrom, Ladeinfrastruktur, Glasfaserabrechnung, Vertrieb, Außendienst, Gerätebestand und ein Kundenkonto für alle Sparten. Gebaut sind sie aus {crates} offenen Rust-Crates – jede einzeln nutzbar, exakt gerechnet und gegen unabhängige Implementierungen getestet."
cta_primary = "Zur Einführung"
cta_secondary = "So sieht es aus"
cta_ghost = "Warum Stadtwerke das jetzt brauchen →"
art_title = "Der Stack: Plattformen auf gemeinsamen Contracts, gebaut aus eigenständigen Crates"
art_platforms = ["Plattformen", "Referenzimplementierungen"]
art_contracts = ["Contracts", "Schemas, Ereignisse, Regeln"]
art_crates = ["Crates", "eigenständige Protokolle & Bibliotheken"]
stats = ["Plattformen", "Protokoll- & Bibliotheks-Crates", "Normen & Regeln umgesetzt", "Tests", "Zeilen Rust"]
stats_note = "Live aus <code>stack.toml</code> und den Repositorys der Mitglieder, erzeugt am {date}. Die Zeilenzahl enthält generierten Codec- und Schema-Code."

shots_kicker = "So sieht es aus"
shots_lead = "Jede Plattform bringt ihren eigenen Arbeitsplatz oder ihr Portal mit. Das sind die echten Oberflächen, mit erfundenen Daten aus der Demo-Stadt Musterstadt."
shots_more = "Alle Plattformen →"

why_kicker = "Warum jetzt"
why_lead = "Vier Entwicklungen treffen zur selben Zeit ein."
forces = [
  { title = "Regulierung alle sechs Monate", text = "BDEW-Formatversionen jeden April und Oktober, AS4-Profil 1.2 seit Oktober 2026, Änderungen an MaBiS und Redispatch, neue Netzentgelte ab 2029." },
  { title = "Flexibilität wird zum Geschäft", text = "§ 14a-Steuerung von Wärmepumpen und Wallboxen, dynamische Tarife, Energy Sharing, bidirektionales Laden. Der Wert liegt hinter dem Zähler, doch Geräte-, Netz- und Marktsysteme sind getrennt." },
  { title = "Software muss nachweisen", text = "Cyber Resilience Act, NIS2, Eichrecht, GoBD und die E-Rechnungspflicht verlangen für jede Aussage einen Nachweis." },
  { title = "KI schlägt vor, Menschen entscheiden", text = "Klärfälle und Ausnahmen eignen sich für Assistenten. „Das Modell hat entschieden“ akzeptiert keine Behörde – also schlagen Assistenten vor, und Menschen entscheiden." },
]

stack_kicker = "Der Stack"
stack_lead = "Oben vierzehn Plattformen: drei Fachplattformen, fünf spartenübergreifende und sechs Spezialisten. Darunter die Protokoll-, Bibliotheks- und Laufzeit-Crates, nach Schichten geordnet. Jede Crate ist ein eigenes Produkt; die Plattformen setzen sie zusammen."
platforms_label = ["Plattformen", "Referenzimplementierungen: betreiben oder selbst bauen"]
legend = ["tragend", "findet seine Form", "erste Commits", "Vollständiger Katalog →"]

journeys_kicker = "Drei Abläufe, durchgängig"
journeys_lead = "Jede Plattform ist für sich nützlich. Diese Abläufe gehen über Plattformen hinweg; der Stack weist sie zuerst in der CI nach, dann mit Stadtwerken."
journeys = [
  { cls = "energy", title = "§ 14a durchgängig", text = "Ein Netzbetreiber begrenzt einen Abgang. Die Begrenzung erreicht Wärmepumpe und Wallbox. Jeder Schritt hinterlässt einen Nachweis.", steps = [["fms", "Grenzwert aus CGMES"], ["imsys", "Gateway-Admin"], ["cls-eedi", "CLS-Kanal"], ["eebus", "Use Case LPC"], ["ems", "hemsd drosselt"], ["metering", "Nachweis"]] },
  { cls = "emobility", title = "Vom Laden zur Zahlung", text = "Ein Auto wird eingesteckt. Aus einem signierten Messwert wird eine versiegelte Buchung, und Dritte können jeden Schritt prüfen.", steps = [["iso15118", "Plug & Charge"], ["ocpp-kit", "CSMS"], ["ocmf", "Eichrecht"], ["emob", "CDR, Tarif"], ["en16931", "XRechnung"], ["sepa → doubleentry", "einziehen, buchen"]] },
  { cls = "market", title = "Vom Wechsel zur Abrechnung", text = "Ein Kunde wechselt binnen 24 Stunden den Lieferanten. Nachrichten, Fristen, Messwerte und Rechnung laufen durch eine prüfbare Kette.", steps = [["asx", "AS4"], ["edifact", "UTILMD"], ["mako", "GPKE, Fristen"], ["meterstore", "MSCONS"], ["billing", "exakt"], ["doubleentry", "GoBD-Hauptbuch"]] },
]

principles_kicker = "Grundsätze"
principles_lead = "Jedes Mitglied folgt denselben Regeln, und jede Regel lässt sich im Repository prüfen."
principles = [
  { title = "Exakt gerechnet", text = "Geld und Energie sind nie Gleitkommazahlen. Zeit ist Europe/Berlin, mit 23- und 25-Stunden-Tagen und dem Gastag ab 6 Uhr. Die CI schlägt fehl, sobald ein Float auftaucht." },
  { title = "Sans-I/O-Kerne", text = "Protokolllogik enthält keine Sockets und keine Uhren. Derselbe Kern läuft auf einem Mikrocontroller, in einem Tokio-Dienst, im Browser oder unter einem Fuzzer." },
  { title = "Regulierung mit Quelle", text = "Jede regulatorische Regel nennt Quelle und Fundstelle, etwa BK6-22-300, einen MsbG-Paragrafen oder eine AHB-Tabelle, damit sie prüfbar ist." },
  { title = "Nachweis statt Behauptung", text = "Konformitätssuiten, Interoperabilitätserklärungen und Differenztests gegen EVerest, exificient, OpenSSL und andere. Was nicht nachgewiesen ist, steht als nicht nachgewiesen da." },
  { title = "Lückenlose Nachweise", text = "Signierte Journale, ein Hauptbuch auf einem Merkle-Baum, OCMF-Belege und ein Nachweispaket für jeden Steuerbefehl. Prüfer können nachvollziehen, was geschah." },
  { title = "Menschen entscheiden", text = "Assistenten laufen in einer dauerhaften, regelgesteuerten Laufzeitumgebung. Sie bereiten Vorschläge vor; eine Person gibt frei, bevor etwas versendet wird." },
]

adopt_kicker = "Schritt für Schritt einführen"
adopt_lead = "Am ersten Tag muss nichts ersetzt werden. Beginnen Sie dort, wo der Stack Ihnen nützt, behalten Sie Ihre Systeme – oder bauen Sie etwas, das es noch nicht gab."
adopt = [
  { title = "Eine Crate nutzen", text = "Ein Protokoll oder eine Bibliothek ins eigene Produkt aufnehmen: OCPP, EEBUS, EDIFACT, exakte Messgrößen. Veröffentlicht auf crates.io, dokumentiert auf eigener Website.", link = "@/docs/getting-started.md", link_text = "Erste Schritte →" },
  { title = "Eine Plattform betreiben", text = "Die Dienste einer Plattform neben dem Kernsystem starten, etwa Marktkommunikation, § 14a-Steuerung oder ein Lade-Backend.", link = "@/docs/platforms.md", link_text = "Die Plattformen →" },
  { title = "Die Contracts sprechen", text = "Das eigene System über die veröffentlichten JSON Schemas und CloudEvents-Regeln anbinden und die eigenen Dokumente mit denselben Tests prüfen, die die Plattformen bestehen.", link = "@/docs/contracts.md", link_text = "Die Contracts →" },
  { title = "Etwas Neues bauen", text = "Ein Startup oder ein neues Geschäftsmodell, etwa Energy Sharing, ein dynamischer Tarif oder ein Flexibilitätsdienst, startet auf geprüfter Marktkommunikation, Geräteprotokollen und exakter Abrechnung, statt sie erst selbst zu bauen.", link = "@/docs/catalogue.md", link_text = "Was schon nutzbar ist →" },
]

roadmap_kicker = "Roadmap"
roadmap = [
  { when = "Q1 2027", what = "gemeinsam laufen", text = "Ein Lieferantenwechsel in 24 Stunden über drei Marktpartner, gestartet aus veröffentlichten Images und in der CI Schritt für Schritt bewertet." },
  { when = "Q2", what = "einen Fall erklären", text = "Die Sachbearbeitung öffnet einen festgefahrenen Fall und liest, was geschah, was fehlt und was als Nächstes kommen darf – jede Aussage mit ihrer Nachricht verknüpft." },
  { when = "Q2–Q3", what = "Energy Sharing", text = "Der Monat einer Gemeinschaft, von den Messwerten bis zu Rechnungen, die jedes Mitglied nachrechnen kann." },
  { when = "Ab Q4", what = "§ 14a-Kette", text = "Eine Netzbegrenzung erreicht ein Gerät so, wie der Markt es vorschreibt, quittiert und abgelaufen, mit veröffentlichten Zeiten." },
]
roadmap_link = "Die vollständige Roadmap →"

faq_kicker = "Fragen"
faq = [
  { q = "Was ist Open Utility Stack?", a = "Open-Source-Software für Mehrspartenunternehmen, typischerweise ein Stadtwerk, das Strom und Gas liefert, das Verteilnetz und die Messstellen betreibt, Ladepunkte anbietet und oft Glasfaser ausbaut. Sie besteht aus vierzehn Plattformen und den offenen Rust-Crates für Protokolle und Fachlogik, aus denen sie gebaut sind." },
  { q = "Für wen ist das?", a = "Für Stadtwerke, Netz- und Messstellenbetreiber, Ladepunktbetreiber, Glasfaseranbieter die Softwareteams und Dienstleister, die für sie arbeiten, und Startups, die neue Produkte für Energie, Mobilität oder Glasfaser bauen. Gerätehersteller und Integratoren nutzen einzelne Crates." },
  { q = "Kann ich einen Teil ohne den Rest nutzen?", a = "Ja. Jede Crate ist auf crates.io veröffentlicht und funktioniert allein, und jede Plattform läuft für sich neben bestehenden Systemen. Plattformen treffen sich nur über veröffentlichte Contracts, nie über eine gemeinsame Datenbank." },
  { q = "Ist es produktionsreif?", a = "Noch nicht. Jedes Mitglied liegt vor Version 1.0, und kein Stadtwerk setzt es produktiv ein. Die Dokumentation jedes Mitglieds sagt, was nachgewiesen ist und was nicht, und die Roadmap nennt die nächsten Nachweise." },
  { q = "Welche Normen setzt es um?", a = "Unter anderem EDI@Energy (EDIFACT, AS4), GPKE, WiM, MaBiS, Redispatch 2.0, § 14a EnWG, BSI TR-03109, EEBUS, OCPP, ISO 15118, OCPI, OCMF, IEC 61850, IEC 60870-5-104, CIM/CGMES, EN 16931 und SEPA. Die Normenübersicht listet jede einzelne je Mitglied." },
  { q = "Welche Rolle spielt KI?", a = "Assistenten lesen, prüfen und schlagen vor, etwa eine Antwort auf eine abgelehnte Marktnachricht. Eine Person mit der passenden Rolle entscheidet. Jede Operation legt fest, wie viel ein Assistent tun darf, und die Laufzeitumgebung setzt das durch." },
  { q = "Unter welcher Lizenz steht es?", a = "Jedes Mitglied steht unter MIT OR Apache-2.0." },
]
+++
