# IPelico – Markenrecht in Fällen: Fallkurs, Wissensgraph, Karteikarten, Lernnavigator

Lernmaterial zum deutschen Markenrecht (MarkenG), zum Patentrecht (PatG, PatV, IntPatÜG, PatKostG) und zum Einheitlichen
Patentgericht, aufgebaut auf einem Wissensgraphen aus Gesetzestext, Begriffen, Prüfungsschemata, Abgrenzungen, IPWiki-Verweisen
und Leitentscheidungen von BGH, EuGH, BPatG, EPG und den Beschwerdekammern des EPA.

## Was ist drin?

| Pfad | Inhalt |
|---|---|
| `docs/index.html` | **IPelico**, der Fallkurs: 41 Kurse in fünf Rechtsgebieten zur Auswahl (EU und internationales Recht, Marken, Patent, DesignG, Einheitliches Patentgericht), 249 Kapitel, 3.289 Lerneinheiten (1.860 Ja/Nein-Fragen, 813 Auswahlfragen, 224 Abfragekarten zum Tippen oder Diktieren, 60 Prüfungsschemata, 332 Einführungen; davon 429 Fallketten im Jurafuchs-Format: kurzer Sachverhalt, mehrere Fragen, Abwandlungen), sofortiges Feedback, Wiederholung, Streak und Punkte; Fortschritt per Cookie (über 4 KB im localStorage); Gestaltung nach `DESIGN.md` |
| `docs/en/index.html` | **IPelico auf Englisch** für das Gebiet EPG und den EPÜ-Kurs: 11 Kurse, 871 Einheiten, Lernkarten mit dem amtlichen englischen Wortlaut von EPGÜ, VerfO (Fassung 2022), EPatVO, EPatÜVO, DOEPS, GebOEPS, DurchsetzungsRL und EPÜ, EPG-Rechtsprechung und Rechtsprechung der Beschwerdekammern; Fortschritt mit der deutschen App geteilt (PLAYBOOK 17) |
| `docs/didaktik.md` | Didaktisches Konzept von IPelico und Kursaufbau |
| `DESIGN.md`, `src/templates/ipelico/` | Gestaltungsrichtlinie (Glas-Stil, Rhein-IP-Blau, Zeichen, Icons, Schriften) und die Assets dazu; `tools/gen_assets.py` erzeugt die Icons |
| `docs/navigator/index.html` | **Lernnavigator** (eigenständige HTML-Datei, offline nutzbar): Prüfungsschemata zum Durchklicken mit Definitionen, Normtext und Entscheidungen inline; Begriffe; Abgrenzungen; Rechtsprechung; Gesetz; Karteikarten-Modus; Graph-Explorer |
| `graph/markenrecht_graph.json` | **Wissensgraph** (5.773 Knoten, ca. 21.900 Kanten; Markenrecht, Patentrecht, Designrecht, EPG und EPÜ in einem Graphen) |
| `flashcards/karteikarten.csv` | **Karteikarten** für Anki (Tab-getrennt: Vorderseite, Rückseite, Tags) |
| `flashcards/karteikarten.md` / `.json` | dieselben Karten als Markdown bzw. JSON |
| `data/markeng.json` | Gesetzestext des MarkenG (amtliches XML von gesetze-im-internet.de, `src/parse_markeng.py`) |
| `data/patg.json`, `patv.json`, `intpatueg.json`, `patkostg.json` | Gesetzestexte PatG, PatV, IntPatÜG (IntPatÜbkG) und PatKostG aus der XML-Fassung von gesetze-im-internet.de (`tools/fetch_patent.py`) |
| `data/patent_decisions.json`, `docs/patent_entscheidungen.json` | Entscheidungskorpus BPatG (Nichtigkeits-, Technische, Juristische und Gebrauchsmuster-Senate) und BGH (Patentsachen) aus der RheinIP-Datenbank: Metadaten, Leitsätze, zitierte Normen |
| `src/knowledge/patent/` | Wissenspaket Patentrecht: Begriffe, Schemata, Abgrenzungen, Leitentscheidungen, Normfamilien mit Hinweisen und Brücken (siehe unten) |
| `src/knowledge/markenrl.py` | Markenrechtsrichtlinie (EU) 2015/2436: alle 57 Artikel als Paraphrase je Absatz, Erwägungsgründe, Umsetzungstabelle zum MarkenG |
| `src/knowledge/durchsetzungsrl.py` | Durchsetzungsrichtlinie 2004/48/EG: alle 22 Artikel im amtlichen Wortlaut (berichtigte Fassung ABl. L 195/16), Erwägungsgründe, je Artikel die Umsetzung in MarkenG, PatG, GebrMG, DesignG, UrhG, HalblSchG, SortSchG und im allgemeinen Recht; Umsetzungstabelle über alle Gesetze |
| `src/knowledge/` | kuratiertes Fachwissen (Begriffe, Schemata, Abgrenzungen, Entscheidungen, IPWiki-Index) |
| `src/knowledge/klausur.py` | Klausurwissen zur Aufsichtsarbeit „Nichttechnische Schutzrechte“: Aufgabentypen, Zeitplan, Fristen- und Gebührentabellen, Tenorformeln, typische Fehler, alle 23 Klausuren (Export: `data/klausur.json`) |
| `src/knowledge/kurse/` | die vierzehn Fallkurse (`data/kurse.json` ist der Export); Kurs 14 „Die Durchsetzungsrichtlinie 2004/48/EG“ erklärt Auskunft, Vorlage, Sicherung, Eilrechtsschutz, Mittelspersonen und Kosten anhand der EuGH-Rechtsprechung und zeigt die Umsetzungstabelle für alle Schutzrechtsgesetze; Kurs 12 „Klausurtraining NS“ folgt den Klausuren der Patentanwaltsprüfung, Kurs 13 „Wirksamkeit und Zulässigkeit“ übt das Verfahrensrecht nach Verfahrensart mit den Anschlussnormen aus BGB, HGB, GmbHG, ZPO, GVG und InsO |
| `klausuren/` | NS-Klausuren 2018–2025 (kandidatentreff.de) und die Zuordnung zu den zugrunde liegenden BPatG-/BGH-Beschlüssen (`klausuren/README.md`) |
| `src/*.py`, `build.py` | Build-Pipeline |

## IPelico starten

`docs/index.html` im Browser öffnen, am besten über einen kleinen Webserver (`python3 -m http.server` im Ordner `docs`), damit der Fortschritt in Cookies gespeichert wird. Als lokale Datei geöffnet, nutzt die App automatisch den Browserspeicher.

- **Kurse → Kapitel → Einheiten**: Sachverhalt, Frage, Ja/Nein oder Auswahl, sofortiges Feedback, Lösung im Gutachtenstil, Merksatz; Begriffe, Normen und Entscheidungen inline aufklappbar.
- **Wiederholen**: falsch beantwortete Fälle und fällige Wiederholungen (Intervalle 1, 3, 7, 14, 30, 60 Tage).
- **Tagesziel**: 100 XP pro Tag; nur ein erreichtes Tagesziel verlängert den Streak. Ring und Wochenübersicht auf der Startseite, Stufen und Abzeichen im Profil.
- **Profil**: Stufe, Streak, Punkte, Abzeichen, tägliche Erinnerung zur Wunschzeit (Web Push über den Cloudflare Worker `push/`, siehe `PLAYBOOK.md` 14), Fortschritt je Kurs, Fortschritt löschen.
- Tastatur: `J`/`N`, `1`–`4`, `Enter`.

## Lernnavigator starten

`docs/navigator/index.html` im Browser öffnen. Keine Installation, keine externen Ressourcen.

- **Klausur NS**: eigene Sektion zur Aufsichtsarbeit „Nichttechnische Schutzrechte“ der Patentanwaltsprüfung.
  Aufgabentypen mit Häufigkeit und Aufgabenformeln, Zeitplan für vier Stunden, das Zulässigkeitsraster als
  klickbare Prüfungsschemata (Widerspruch, Beschwerde, Wiedereinsetzung), Fristen- und Gebührentabellen
  mit Zahlungstag nach der PatKostZV, zwölf Tenorformeln aus veröffentlichten Beschlüssen, Textbausteine,
  typische Fehler und alle 23 Klausuren 2018 bis 2025 mit Schwerpunkten und zugeordnetem Beschluss.
- **Markenrechtsrichtlinie**: alle 57 Artikel der RL (EU) 2015/2436 mit Kapitelgliederung, je Artikel die umsetzenden MarkenG-Normen, Hinweise zu den Änderungen durch das MaMoG 2019 und die zugehörigen EuGH-Entscheidungen; Umsetzungstabelle als Abgrenzung; Schema „Markenrechtsrichtlinie anwenden“.
- **Durchsetzungsrichtlinie**: alle 22 Artikel der RL 2004/48/EG im Wortlaut, je Artikel die Umsetzung in allen sieben Schutzrechtsgesetzen und in ZPO/BGB (Tabelle „Artikel → Gesetz“), Schema „Durchsetzung einer Markenverletzung“, Abgrenzung §§ 19/19a/19b und 16 EuGH-/BGH-Entscheidungen (Coty, Constantin Film, L'Oréal/eBay, Tommy Hilfiger, NovaText, Koch Media, …).
- **Prüfungsschemata**: Gutachtenaufbau z.B. für die Markenverletzung ([§ 14](https://www.gesetze-im-internet.de/markeng/__14.html)), die Verwechslungsgefahr,
  den Bekanntheitsschutz, die Eintragungsfähigkeit (§§ [3](https://www.gesetze-im-internet.de/markeng/__3.html), [8](https://www.gesetze-im-internet.de/markeng/__8.html)), §§ [23](https://www.gesetze-im-internet.de/markeng/__23.html)/[24](https://www.gesetze-im-internet.de/markeng/__24.html), Benutzungszwang, §§ [5](https://www.gesetze-im-internet.de/markeng/__5.html)/[15](https://www.gesetze-im-internet.de/markeng/__15.html),
  Widerspruch und Löschung, die relativen Schutzhindernisse im Register ([§ 9 Abs. 1 Nr. 1](https://www.gesetze-im-internet.de/markeng/__9.html)-3) sowie
  das Vorgehen aus einer Unionsmarke (UMV, [§ 125b](https://www.gesetze-im-internet.de/markeng/__125b.html) ff.) und aus einer IR-Marke (PMMA, §§ [112](https://www.gesetze-im-internet.de/markeng/__112.html)-[125](https://www.gesetze-im-internet.de/markeng/__125.html)). Jeder Prüfungspunkt lässt sich aufklappen; Begriffe (rot), Normen (blau)
  und Entscheidungen (violett) öffnen sich als Karte direkt an Ort und Stelle – auch verschachtelt.
- **Karteikarten**: 3.014 Karten (Definitionen, Umkehrkarten, Schemata, Prüfungspunkte, Abgrenzungen,
  Entscheidungen, Normen). Filter nach Typ und Thema, Karten pro Schema, Tastatursteuerung,
  Fortschritt „gewusst / nicht gewusst“ im Browser (localStorage).
- **Abgrenzungen**: Vergleichstabellen, z.B. Kennzeichnungskraft vs. Unterscheidungskraft,
  Verkehrsgeltung vs. Verkehrsdurchsetzung vs. Bekanntheit, Prägetheorie vs. selbständig
  kennzeichnende Stellung, Verfall vs. Nichtigkeit.
- **Graph-Explorer**: Nachbarschaft eines Knotens als Kräftegraph, Klick wechselt das Zentrum.
- **Suche** (Taste `/`): Begriffe, Paragraphen (z.B. `23`), Entscheidungen (Name oder Aktenzeichen).

## Einheitliches Patentgericht (EPGÜ, VerfO, EPG-Rechtsprechung)

Seit September 2026 enthält der Graph ein zweites Wissenspaket zum Verfahren vor dem Einheitlichen Patentgericht
(`src/knowledge/upc/`), im selben Graphen wie das Markenrecht und über die Durchsetzungsrichtlinie 2004/48/EG mit ihm
verbunden (Art. 59 bis 69 und 80 EPGÜ tragen `entspricht`-Kanten zu den Richtlinienartikeln, die Tabelle
„Durchsetzungsrichtlinie: Umsetzung im EPGÜ, in der VerfO und im deutschen Recht“ stellt EPGÜ, VerfO, MarkenG und PatG nebeneinander).

- **EPGÜ**: alle 89 Artikel im amtlichen deutschen Wortlaut (englischer Titel und Wortlaut je Artikel verlinkt), gegliedert nach
  Teilen und Kapiteln, mit Lern- und Klausurhinweisen zu den Kernnormen (Art. 25 bis 34, 47 bis 49, 56 bis 69, 73 bis 83).
- **Verfahrensordnung**: alle 303 Regeln der konsolidierten deutschen Fassung (Änderungen vom 4.11.2025, in Kraft seit 1.1.2026)
  mit Präambel, englischen Regeltiteln und der Kante „Bezug zum Übereinkommen“ (`konkretisiert`) zu den EPGÜ-Artikeln.
- **EPG-Rechtsprechung**: alle Entscheidungen und Anordnungen des EPG seit dem 1. Juni 2023 aus der RheinIP-Datenbank
  (`data/upc_decisions.json`, Volltexte bleiben in der Datenbank) mit Leitsätzen, Schlagworten und den zitierten Artikeln und
  Regeln; in IPelico als Datenbank `#/epg` mit Suche und Filtern (Kammer, Verfahrensart, nur mit Leitsatz), je Artikel und Regel
  unter `#/epg/norm/…` und als Abschnitt auf jeder EPGÜ-/VerfO-Lernkarte; jeder Norm-Knoten trägt die Zahl der zitierenden Entscheidungen.
- **Kuratiert**: 80 Begriffe, 65 Leitentscheidungen (überwiegend Berufungsgericht, Kernaussage auf Deutsch), 8 Prüfungsschemata
  (Zuständigkeit, Verletzungsklage, einstweilige Maßnahmen, Beweissicherung, Nichtigkeit, Berufung, Kosten, Vertraulichkeit),
  8 Abgrenzungen (u.a. Lokal- vs. Zentralkammer, Einspruch vs. Klageerwiderung, R. 262 vs. R. 262A, EPG vs. deutsches Verfahren).
- **Kurse 15 bis 24** (Rechtsgebiet „EPG“): Grundlagen, Zuständigkeit, Verletzungsverfahren, Verletzung und Auslegung, einstweilige
  Maßnahmen und Beweis, Nichtigkeit, Rechtsfolgen und Vollstreckung, Kosten, Berufung, EPGÜ und Durchsetzungsrichtlinie. Seit Oktober 2026
  sind alle Fälle Fallketten: kurzer Sachverhalt, danach mehrere kurze Fragen zu je einem Auslegungselement der Kernnorm des Kapitels
  (Maßstab, Beweislast, Grenzfall, Abwandlung); die Kapiteltitel nennen die Kernvorschriften (`kompakt="fragen"`, PLAYBOOK Abschnitt 15).
- **Zitierweise** in Texten und `norms`-Feldern: `Art. 33 Abs. 1 EPGÜ`, `R. 19.1 VerfO`, `R. 262A VerfO` (auch `UPCA`, `RoP`);
  `Art. … EPGÜ` verlinkt auf EUR-Lex, `R. … VerfO` auf das VerfO-PDF.

Aktualisieren: `python3 tools/fetch_upc.py` (Postgres-Zugang aus `~/github/RheinIP/.env`; `--no-net` nutzt nur die Datenbank und
den lokalen Cache der Normtexte), danach `python3 build.py`. Vorgehen und Datenmodell: `PLAYBOOK.md` Abschnitt 11.

## Patentrecht (PatG, PatV, IntPatÜG, PatKostG, BPatG- und BGH-Rechtsprechung)

Seit September 2026 enthält der Graph ein drittes Wissenspaket (`src/knowledge/patent/`), das über die Durchsetzungsrichtlinie
(PatG §§ 139 bis 142b `implements`), das EPGÜ (`entspricht`: §§ 9 bis 12, 139 bis 140e PatG ↔ Art. 25 bis 28, 59 bis 69, 80 EPGÜ) und
das IntPatÜG (Art. II §§ 15 bis 20 ↔ EPatVO, EPGÜ) mit den beiden anderen Paketen verbunden ist.

- **Normtexte**: alle 172 Paragraphen des PatG (mit redaktionellen Stichworten, weil das Gesetz keine amtlichen Überschriften hat),
  27 Vorschriften der PatV, 37 des IntPatÜG (Art. I, VII, X sowie die Paragraphen der Art. II, III und XI mit Artikelpräfix) und 16 des
  PatKostG einschließlich des Gebührenverzeichnisses, im amtlichen Wortlaut aus der XML-Fassung von gesetze-im-internet.de;
  Lern- und Klausurhinweise zu den Kernnormen; PatV, PatKostG und IntPatÜG zeigen mit `konkretisiert` auf die PatG-Vorschriften, die sie ausfüllen.
- **Rechtsprechungskorpus**: 17.535 Entscheidungen (15.800 BPatG seit 2000, 1.735 BGH) aus der RheinIP-Datenbank mit Entscheidungsnamen,
  Leitsätzen (1.066) und den zitierten Vorschriften aus PatG, PatV, IntPatÜG, PatKostG, GebrMG, ArbnErfG und EPÜ (Kennzeichen, ob die
  Entscheidung die Norm auslegt); in IPelico unter `#/bpatg` (Suche, Gericht, Senat, Verfahrensart, nur mit Leitsatz), je Vorschrift unter
  `#/bpatg/norm/…` und als Abschnitt auf jeder Lernkarte; jeder Norm-Knoten trägt die Zahl der zitierenden Entscheidungen.
- **Kuratiert**: 77 Begriffe (Patentfähigkeit, Schutzbereich und Äquivalenz, Verletzung und Schranken, Anmeldung und Erteilung, Einspruch,
  Nichtigkeit und Zwangslizenz, Verfahren und Fristen, Kosten, europäische und internationale Anmeldung), 86 Leitentscheidungen (BGH X./Xa.
  Zivilsenat und BPatG; Aktenzeichen, Datum, URL und ECLI werden beim Build gegen die Datenbank geprüft), 6 Prüfungsschemata
  (Patentfähigkeit, Patentverletzung, Einspruch, Nichtigkeitsklage, Anmeldung und Erteilung, Fristversäumung), 8 Abgrenzungen (Einspruch vs.
  Nichtigkeitsklage, Neuheit vs. erfinderische Tätigkeit, Wortsinn vs. Äquivalenz, Weiterbehandlung vs. Wiedereinsetzung, Zahlungsfristen
  des PatKostG, Widerruf/Nichtigkeit/Beschränkung/Erlöschen, deutsches/europäisches/Einheitspatent, Teilung/Ausscheidung/Abzweigung).
- **Zitierweise** in Texten und `norms`-Feldern: `§ 3 Abs. 1 PatG`, `§ 9 PatV`, `Art. II § 6 Abs. 1 Nr. 3 IntPatÜG` (auch `IntPatÜbkG`),
  `§ 6 Abs. 1 PatKostG`, `Anlage PatKostG`; alle verlinken auf gesetze-im-internet.de (IntPatÜG auf `intpat_bkg/art_ii__6.html`).
- **Kurs „Technische Schutzrechte“** (Rechtsgebiet Patent): Grundkurs mit 47 Einheiten in acht Kapiteln (Patentfähigkeit, Neuheit und
  erfinderische Tätigkeit, Recht auf das Patent und Erteilung, Schutzbereich und Äquivalenz, Verletzung und Rechtsfolgen, Einspruch und
  Nichtigkeit, Gebrauchsmuster, europäisches Patent/Einheitspatent/PCT), an die Leitentscheidungen des Patentpakets angelehnt.
- **Kurs „Die Prüfungsrichtlinien des DPMA“** (Rechtsgebiet Patent): 74 Einheiten in sieben Kapiteln entlang der Richtlinien für die
  Prüfung von Patentanmeldungen (Ausgabe vom 2. März 2026, Formular P 2796): Offensichtlichkeitsprüfung, Prüfungsantrag und Ausführbarkeit,
  Patentfähigkeit, Änderungen/Einheitlichkeit/Teilung/Priorität, Bescheid/Frist/Anhörung/Beschluss/Abhilfe, Hinterlegung biologischen
  Materials, programmbezogene und KI-bezogene Erfindungen, Akteneinsicht. Die 80 Abschnitte der Richtlinien sind `source`-Knoten
  (`data/dpma_pruefungsrichtlinien.json` aus `tools/fetch_pruefungsrichtlinien.py`) und hängen als „Quellen“ an den Patent-Begriffen;
  dazu die Schemata „Prüfungsverfahren nach den Prüfungsrichtlinien“ und „Programmbezogene Erfindung: dreistufige Prüfung“ sowie 24
  weitere BGH-/BPatG-Entscheidungen aus den Fußnoten der Richtlinien (gegen den Korpus geprüft).
- **Reihe „Anspruchsgrundlagen für die Klausur“** (November 2026): fünf Kurse, ein Kapitel je Anspruchsgrundlage bzw. Rechtsbehelf mit Prüfungsschema in Lösungssprache (AGL → V1 … mit Norm → ⇒), Definitionen mit Quelle, Drill zu Normenketten und Fristen (Frist · Berechnung · Verschiebung) und Klausurfällen in Schemareihenfolge: p05 Patent (14 Kapitel, 242 Einheiten), p06 Gebrauchsmuster (7, 107), k15 Marken (11, 134), d03 Design (8, 108), p07 ArbnErfG (8, 118). Grundlage sind die Klausurlösungen unter `klausuren/loesungen/`; die zugehörige Liste der klausurrelevanten Normen und Definitionen steht in `klausuren/normenliste.md`.
- **Kurs „Klausurtraining TS“** (Rechtsgebiet Patent, Reihe „Verfahren und Klausur“, neben dem NS-Training im Gebiet Marken): 61 Einheiten in neun Kapiteln aus den
  23 TS-Klausuren der Patentanwaltsprüfung 2018 bis 2025; Klausurliste in `klausuren/README.md`.

Aktualisieren: `python3 tools/fetch_patent.py` (Normtexte vom Netz, Entscheidungen aus der Datenbank; `--no-net`, `--no-db`), danach
`python3 build.py`. Vorgehen: `PLAYBOOK.md` Abschnitt 12.

## Designrecht (DesignG, DesignV, Designrichtlinien, Unionsgeschmacksmuster, Design-Rechtsprechung)

Seit September 2026 enthält der Graph ein viertes Wissenspaket (`src/knowledge/design/`), verbunden mit den anderen über die
Durchsetzungsrichtlinie (DesignG §§ 42 bis 47 `implements`), die Richtlinie 98/71/EG (DesignG `implements` DesignRL) und die
Verordnung über Unionsgeschmacksmuster (DesignG `entspricht` GGV).

- **Normtexte**: alle 88 Paragraphen des DesignG und 27 der DesignV im amtlichen Wortlaut (XML von gesetze-im-internet.de) mit
  Lern- und Klausurhinweisen; die Richtlinie 98/71/EG (21 Artikel, 21 Erwägungsgründe, Amtsblatt-PDF aus dem Cellar), die Neufassung
  Richtlinie (EU) 2024/2823 (39 Artikel, 48 Erwägungsgründe; Umsetzungsfrist 9.12.2027) und die Verordnung (EG) Nr. 6/2002 über
  Unionsgeschmacksmuster in der konsolidierten Fassung vom 1.7.2026 (158 Artikel), beide als Cellar-XHTML. Brücken: DesignRL-Artikel
  → DesignG (Umsetzung), DesignG → GGV (Entsprechung), DesignRL 2024 → Vorgängerartikel, DesignV → DesignG.
- **Rechtsprechungskorpus**: 168 Entscheidungen (75 BPatG in Design- und Geschmacksmustersachen seit 2000, 93 BGH des I. Zivilsenats)
  aus der RheinIP-Datenbank mit Leitsätzen (73) und zitierten Vorschriften; in IPelico unter `#/bpatg/design`, je Paragraph unter
  `#/bpatg/norm/…` und als Abschnitt auf den Lernkarten von DesignG und DesignV.
- **Kuratiert**: 62 Begriffe, 47 Leitentscheidungen (29 BGH und 3 BPatG gegen die Datenbank geprüft; 15 EuGH/EuG per Websuche
  verifiziert: PepsiCo, Karen Millen, Gautzsch, DOCERAM, Acacia, Nintendo, Ferrari, Monz, Cofemel, Brompton, Mio/konektra, Lego …),
  5 Prüfungsschemata (Schutzfähigkeit und Nichtigkeit, Designverletzung, Nichtigkeitsverfahren, Anmeldung, Unionsgeschmacksmuster),
  7 Abgrenzungen, darunter die **Anspruchsgrundlagentabelle** (Durchsetzungsrichtlinie → MarkenG, PatG, GebrMG, DesignG, UrhG,
  UMV/GGV, EPGÜ mit VerfO-Regeln), die Umsetzungstabelle DesignRL → DesignG → GGV → DesignRL 2024 und die Reparaturklausel im Zeitverlauf.
- **Zitierweise**: `§ 2 Abs. 3 DesignG`, `§ 7 DesignV`, `Art. 5 DesignRL`, `Art. 19 DesignRL 2024`, `Art. 20a GGV` (Alias `UGMV`).
- **Kurs „Designrecht“** (Rechtsgebiet DesignG): 54 Einheiten in sieben Kapiteln (Rechtsrahmen mit Umsetzungs- und
  Anspruchsgrundlagentabelle, Schutzvoraussetzungen, Anmeldung beim DPMA, Nichtigkeit, Schutzumfang und Verletzung, Rechtsfolgen,
  Unionsgeschmacksmuster und Abgrenzung zu Urheberrecht und UWG).
- **Normkurse „PatG und GebrMG nach Vorschriften“ (p03) und „DesignG nach Vorschriften“ (d02)** im Jurafuchs-Format: ein Kapitel je
  Vorschrift (p03: 22 Kapitel von § 1 PatG bis § 145 PatG und GebrMG; d02: 12 Kapitel von § 1 DesignG bis § 47 DesignG und GGV), Unterkapitel
  je Absatz oder Tatbestandsmerkmal, Fallketten mit Grundfall und Abwandlungen nach BGH-, BPatG- und EuGH-Entscheidungen. Auswahl der
  Vorschriften nach der Zahl der Entscheidungen, die sie auslegen (`tools/norm_ranking.py` → `data/norm_ranking.json`).

Aktualisieren: `python3 tools/fetch_design.py` (Normtexte und EU-Texte vom Netz, Entscheidungen aus der Datenbank; `--no-net`, `--no-db`),
danach `python3 build.py`. Vorgehen: `PLAYBOOK.md` Abschnitt 13.

## Graph-Modell

Knotentypen: `norm` (Paragraph des MarkenG mit Absätzen), `eunorm` (Vorschriften aller weiteren Normfamilien: MarkenRL als Paraphrase, DurchsetzungsRL, EPGÜ, VerfO, Einheitspatent-Verordnungen sowie PatG, PatV, IntPatÜG und PatKostG im Wortlaut; Feld `rl` nennt die Familie (`markenrl`, `durchsetzungsrl`, `upca`, `rop`, `epatvo`, `patg`, `intpatueg` …), `zitat` die Zitierform (`Art.`/`R.`/`§`), `korpus` den Entscheidungskorpus für `zitiert` (EPG bzw. BPatG/BGH), `umsetzung_weitere` die Parallelnormen der anderen Gesetze), `concept` (Definition + Erläuterung), `schema`,
`step` (Prüfungspunkt, baumförmig), `case` (Entscheidung mit Kernaussage, Aktenzeichen, Fundstelle,
dejure-Link), `distinction` (Vergleichstabelle), `source` (IPWiki-Artikel), `course`, `chapter`, `unit`
(Fallkurs; Einheiten verweisen mit `trains`, `cites`, `applies`, `covers` auf Begriffe, Entscheidungen, Normen, Prüfungspunkte und Abgrenzungstabellen).

Kanten: `defined_in`, `related_to`, `illustrated_by`, `documented_in`, `interprets`, `implements` (MarkenG-Norm setzt einen Richtlinienartikel um), `entspricht` (EPGÜ-Artikel setzt einen Artikel der DurchsetzungsRL für das EPG um), `konkretisiert` (VerfO-Regel → EPGÜ-Artikel), `has_step`,
`next_step`, `uses_concept`, `cites`, `applies`, `contrasts`.

## EPÜ und EQE Paper D (Artikel, Regeln, Beschwerdekammern, Richtlinien, Amtsblatt)

Seit Oktober 2026 enthält der Graph ein fünftes Wissenspaket (`src/knowledge/epc/`, PLAYBOOK Abschnitt 18):

- **EPÜ**: alle Artikel (`Art. 54 Abs. 3 EPÜ`) und Regeln der Ausführungsordnung (`R. 71 Abs. 3 EPÜ`) im amtlichen deutschen und englischen
  Wortlaut (epo.org), mit Hinweisen zu den prüfungsrelevanten Vorschriften. Jede Vorschrift zeigt, wie oft die Beschwerdekammern sie als
  einschlägig nennen, welche Abschnitte der Richtlinien für die Prüfung (Ausgabe 2026) und welche Mitteilungen im Amtsblatt sie zitieren,
  und in welchen Fragen der EQE Paper D (2015 bis 2025) sie in der Musterlösung vorkommt.
- **Beschwerdekammern**: 17.466 Entscheidungen (alle G, J, R und die T-Entscheidungen der Verteiler A bis C, aus 49.395 in der
  RheinIP-Datenbank) als `docs/boa_entscheidungen.json`, Ansicht `#/boa` und `#/boa/norm/…`; 56 Leitentscheidungen als Knoten.
- **Kurs „EPÜ nach Vorschriften (EQE Paper D)“** (Rechtsgebiet Patent, Reihe „Europäisches Patent (EPÜ)“): 22 Kapitel, 353 Einheiten,
  ausgewählt und gewichtet nach der Häufigkeit in den Paper-D-Fragen; auch englisch.
- 40 Begriffe, 6 Prüfungsschemata (Fristversäumnis, Stand der Technik, Einspruch, Beschwerde, Euro-PCT, Teilanmeldung), 5 Abgrenzungen.

## Karteikarten in Anki importieren

`flashcards/karteikarten.csv` → Anki „Datei › Importieren“, Feldtrenner Tab, HTML in Feldern erlauben,
drittes Feld als Tags.

## Neu bauen

```bash
python3 build.py
```

Die Pipeline liest die Gesetzestexte aus `data/`, baut den Graphen aus `src/knowledge/` (inklusive Kursen), erzeugt die Karten und
rendert beide Apps aus `src/templates/app.html` und `src/templates/kurs.html`; in IPelico werden dabei das SVG-Sprite
(Icons, Zeichen) und die Plex-Schriften aus `src/templates/ipelico/` eingebettet. Inhalte werden ausschließlich in `src/knowledge/`
gepflegt.

## Deployment auf GitHub Pages

Der Ordner `docs/` ist die fertige Website; er wird mitversioniert. Zwei Wege, beide brauchen
einmalig einen Klick in den Repo-Settings:

**A. GitHub Actions (empfohlen, baut bei jedem Push aus den Quellen):**
Settings → Pages → Source „GitHub Actions“ wählen. Danach läuft `.github/workflows/pages.yml`
bei jedem Push auf `main` (und manuell über „Run workflow“): `python3 build.py`, dann Upload von
`docs/`. Änderungen in `src/knowledge/` erscheinen so auch dann, wenn man vergisst, lokal zu bauen.

**B. Direkt aus dem Branch (kein Workflow nötig):**
Settings → Pages → Source „Deploy from a branch“, Branch `main`, Ordner `/docs`. GitHub
veröffentlicht dann die eingecheckten HTML-Dateien bei jedem Push. Vor dem Push `python3 build.py`
ausführen, damit `docs/` aktuell ist. Bei diesem Weg die Datei `.github/workflows/pages.yml`
löschen, sonst läuft der Workflow leer mit.

| URL | Inhalt |
|---|---|
| `https://<owner>.github.io/MarkenG/` | IPelico (Fallkurs) |
| `https://<owner>.github.io/MarkenG/navigator/` | Lernnavigator |

Der Lernfortschritt liegt in Cookies, die auf den Pfad der Seite begrenzt sind.

## Gesetzeszitate

Jedes Zitat einer deutschen Vorschrift wird automatisch auf
[gesetze-im-internet.de](https://www.gesetze-im-internet.de/) verlinkt: in beiden Web-Apps
(Fragen, Lösungen, Definitionen, Entscheidungen, Vergleichstabellen, Gesetzestext) sowie in
`flashcards/karteikarten.md` (Markdown-Links) und `flashcards/karteikarten.csv` (HTML-Links
für Anki).

Die Regeln stehen nur an einer Stelle, in `src/knowledge/gesetze.py`; die JavaScript-Fassung
für die HTML-Apps wird daraus erzeugt (`js_source`), damit beide identisch verlinken:

- Gesetz hinter dem Zitat (`§ 139 Abs. 1 PatG`, `Art. 33 EPGÜ`, `R. 19.1 VerfO`) oder als Langform in Gesetzestexten
  (`§ 125 des Patentgesetzes`, `§ 91 der Zivilprozessordnung`); in Leitsätzen auch davor (`PatG § 9 Nr. 1, § 139`).
- Ketten übernehmen das Gesetz des letzten Glieds, wenn nur „,“, „und“, „oder“, „sowie“, „bzw.“ dazwischen stehen
  (`§ 4, § 1 Nr. 4 DesignG`); eine Klammer direkt nach einem Kürzel gehört zu diesem Gesetz („im UrhG (§ 98 Abs. 3)“).
- Ohne Gesetzesangabe gilt ein Kontextgesetz: im Normtext das Gesetz selbst, in Inhalten des Markenpakets das MarkenG.
  In den Paketen Patent, Design und EPG gibt es keins – dort muss jedes Zitat sein Gesetz nennen.
- Verlinkt wird nur eine Vorschrift, die es gibt (`data/gesetze_paragraphen.json`); `… a.F.` bleibt unverlinkt.
- Andere deutsche Gesetze werden an ihrer Abkürzung erkannt (Tabelle `LAWS`, rund 55 Gesetze). Unionsrecht und
  Staatsverträge (UMV, MarkenRL, EPGÜ, VerfO, GGV, PVÜ, PMMA, TRIPS, EMRK …) führen auf das Gesamtdokument
  (EUR-Lex, WIPO, WTO), EPÜ-Artikel und -Regeln einzeln auf epo.org.
- Tabellen mit einer Spalte je Gesetz: `qualify(text, law)` hängt Zitaten ohne Gesetzesangabe das Gesetz der Spalte an.
- Ketten werden je Vorschrift einzeln verlinkt: `§§ 9 bis 13`, `§§ 3, 7, 8`, `§§ 23/24`.
- Normen-Chips tragen zusätzlich ein ↗ direkt zur amtlichen Fassung.

Prüfen: `python3 src/knowledge/gesetze.py` (Beispielzitate), `python3 tools/check_zitate.py` (jedes Zitat aller Inhalte:
Gesetz vorhanden, Paragraph/Absatz/Nummer existiert im geltenden Text; `--net --update` lädt die Normtexte und schreibt
`data/gesetze_paragraphen.json`), `python3 tools/check_links.py` (ruft jeden erzeugten Link ab).


## Quellen und Hinweise

- **Markenrechtsrichtlinie (EU) 2015/2436**: EUR-Lex war aus der Build-Umgebung nicht erreichbar.
  Die Artikel in `src/knowledge/markenrl.py` sind deshalb inhaltlich vollständige **Paraphrasen**
  je Absatz, kein amtlicher Wortlaut. Für Zitate den Text auf
  [EUR-Lex](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32015L2436) prüfen; beide
  Apps und die Karteikarten weisen darauf hin.
- **Durchsetzungsrichtlinie 2004/48/EG**: Der amtliche deutsche Wortlaut (berichtigte Fassung,
  ABl. L 195 vom 2.6.2004, S. 16) wurde über den EU-Cellar geladen; `src/knowledge/durchsetzungsrl.py`
  gibt ihn je Absatz wieder (Buchstabenaufzählungen eingerückt, Fußnoten weggelassen). Die Parallelnormen
  in PatG, GebrMG, DesignG, UrhG, HalblSchG und SortSchG sind am XML von gesetze-im-internet.de geprüft.

- **Gesetzestext**: gesetze-im-internet.de, bezogen über den Spiegel
  [bundestag/gesetze](https://github.com/bundestag/gesetze) (Stand im Repo: Änderungen bis 2021
  berücksichtigt; Metadaten in `data/markeng.json`).
- **IPWiki** (www.ipwiki.de): Die Artikel konnten aus der Build-Umgebung nicht direkt geladen werden
  (Netzwerk-Sperre). `src/knowledge/ipwiki.py` enthält den per Websuche ermittelten Artikelindex mit
  Kurzinhalt und Link; die Begriffe verweisen darauf.
- **Rechtsprechung**: 131 Entscheidungen zum Markenrecht (81 BGH, 40 EuGH, 10 BPatG), per Websuche recherchiert und mit
  Aktenzeichen/Datum gegen dejure.org, bundesgerichtshof.de und Fachveröffentlichungen abgeglichen.
  Die Kernaussagen sind Paraphrasen für Lernzwecke – für Zitate den Volltext prüfen
  (Link „dejure ↗“ in jeder Entscheidung).
- Die Definitionen und Schemata folgen der ständigen Rechtsprechung von BGH und EuGH sowie der
  gängigen Lehrbuchsystematik; sie ersetzen kein Lehrbuch und keine Rechtsberatung.
