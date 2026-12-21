"""Merksätze zu den [R]-Definitionen der Lernübersicht: kompakt genug zum Auswendiglernen, Schlagworte der Entscheidungen fett.

Schlüssel: „TEIL|Begriff“ wie in lernuebersicht.json. Wert: Liste von Karten; die erste trägt den Begriff als Titel, weitere
(Titel angegeben) zerlegen eine zusammengesetzte Definition in eigene Karten (eine Karte, ein Gedanke).
Fett (**…**) = Schlagwort: wird im Trainer zur Lücke, zum Anfangsbuchstaben und zum Prüfpunkt der Vollständigkeit.
Die ausführliche Fassung aus der Lernübersicht steht weiter in der Lösung. _lu.py meldet [R]-Begriffe ohne Merksatz.
"""

MERK = {
    # ---------------- TS ----------------
    "TS|Erfindung / Technik": [
        "**Lehre zum planmäßigen Handeln** unter Einsatz **beherrschbarer Naturkräfte** zur Erreichung eines **kausal übersehbaren Erfolgs**."],
    "TS|Öffentlich zugänglich / Öffentlichkeit": [
        "Die **nicht fernliegende Möglichkeit**, dass **beliebige Dritte** und damit auch **Fachkundige** **zuverlässige, ausreichende Kenntnis** vom Gegenstand erhalten; **keine Geheimhaltungspflicht**."],
    "TS|Offenkundige Vorbenutzung (Darlegung)": [
        "Darzulegen sind: (1) **bestimmter Gegenstand** der Benutzung, (2) **Umstände**, aus denen die **öffentliche Zugänglichkeit** folgt, (3) **nachprüfbare Angabe**, **wann** benutzt wurde."],
    "TS|Offenbarung („unmittelbar und eindeutig“)": [
        "Offenbart ist, was der **Fachmann** der **Gesamtheit der Unterlagen** **unmittelbar und eindeutig** entnehmen kann, einschließlich des **selbstverständlich Mitgelesenen**."],
    "TS|Erfinderischer Schritt (GebrM)": [
        "**Derselbe Maßstab** wie bei der **erfinderischen Tätigkeit**; **kein geringeres Maß**."],
    "TS|Fachmann": [
        "**Fiktive Person** mit **durchschnittlichen** **Kenntnissen**, **Fähigkeiten** und **Erfahrungen** des **einschlägigen technischen Gebiets**; das Gebiet richtet sich nach dem **technischen Problem**; ggf. ein **Team**."],
    "TS|Substantiierung": [
        "Die Begründung legt die **maßgeblichen Umstände im Einzelnen** so dar, dass Patentinhaber und DPMA **ohne eigene Ermittlungen** **abschließende Folgerungen** für das Vorliegen eines **Widerrufsgrundes** ziehen können."],
    "TS|Beschwer": [
        "**Formelle Beschwer**: Die Entscheidung **bleibt hinter dem Antrag zurück**."],
    "TS|„Dieselbe Erfindung“": [
        "Die Lehre der Nachanmeldung muss der **Voranmeldung** **in ihrer Gesamtheit** **unmittelbar und eindeutig** als **mögliche Ausführungsform** zu entnehmen sein (**Maßstab der Neuheitsprüfung**)."],
    "TS|Miterfinder": [
        "Wer einen **schöpferischen Beitrag** zur Erfindung geleistet hat; nicht nur **konstruktive Ausführung nach Weisung**."],
    "TS|Äquivalenz": [
        "(1) **Gleichwirkung**: Das abgewandelte Mittel löst das Problem mit **objektiv gleichwirkenden Mitteln**. (2) **Auffindbarkeit**: Der Fachmann konnte es **ohne erfinderische Überlegungen** auffinden. (3) **Gleichwertigkeit**: Seine Überlegungen orientieren sich am **Sinngehalt der Ansprüche**."],
    "TS|Erschöpfung": [
        "Die Rechte aus dem Patent erschöpfen sich für ein **Erzeugnis**, das vom **Patentinhaber** oder **mit seiner Zustimmung** im **EWR** **in Verkehr gebracht** wurde."],
    "TS|Berechtigungsanfrage vs. Abmahnung": [
        "**Hinweis auf das Schutzrecht** mit **Frage nach der Benutzungsberechtigung**, **ohne ernsthafte Unterlassungsaufforderung**; daher kein Risiko einer **unberechtigten Schutzrechtsverwarnung**."],
    # ---------------- NS ----------------
    "NS|Verkehrsgeltung": [
        "Ein **nicht unerheblicher Teil** der **beteiligten Verkehrskreise** sieht im Zeichen einen **Hinweis auf die Herkunft** der Waren/Dienstleistungen aus einem **bestimmten Unternehmen**."],
    "NS|Unterscheidungskraft": [
        "Die einer Marke **innewohnende** (konkrete) **Eignung**, vom Verkehr als **Unterscheidungsmittel** aufgefasst zu werden, das die Waren/Dienstleistungen als **von einem bestimmten Unternehmen stammend** kennzeichnet und sie von denen **anderer Unternehmen** unterscheidet.",
        ("Unterscheidungskraft: Maßstab", "**Großzügiger Maßstab**: **jede, auch noch so geringe** Unterscheidungskraft genügt. Sie fehlt bei **beschreibendem Begriffsinhalt** oder **gebräuchlichen Wörtern** ohne Herkunftshinweis.")],
    "NS|Bösgläubige Anmeldung": [
        "Die Anmeldung erfolgt **rechtsmissbräuchlich oder sittenwidrig**. Fallgruppen: **Störung des Besitzstands** des Vorbenutzers **ohne sachlichen Grund**; **Sperrung**; Einsatz der Sperrwirkung **zweckfremd als Mittel des Wettbewerbskampfes**. Maßgeblich: **Anmeldezeitpunkt**."],
    "NS|Verwechslungsgefahr / Wechselwirkung": [
        "Umfassende Beurteilung **aller Umstände des Einzelfalls**. **Wechselwirkung** zwischen **Ähnlichkeit der Waren**/Dienstleistungen, **Ähnlichkeit der Marken** und **Kennzeichnungskraft der älteren Marke**: Ein geringerer Grad des einen Faktors kann durch einen **höheren Grad** eines anderen **ausgeglichen** werden.",
        ("Verwechslungsgefahr: Rechtsfrage", "Es genügt die **Gefahr** von Verwechslungen; **tatsächliche Verwechslungen** müssen nicht nachgewiesen werden. Die Verwechslungsgefahr ist eine **Rechtsfrage** und **keiner Beweisaufnahme** zugänglich.")],
    "NS|Gedankliches In-Verbindung-Bringen": [
        "**Kein eigener Tatbestand**, sondern **Unterform der Verwechslungsgefahr**; eine **bloße Assoziation** genügt nicht.",
        ("Serienzeichen", "Der Verkehr erkennt in einem **übereinstimmenden Stammbestandteil** das Zeichen einer **Serie desselben Unternehmens**; eine **hinreichende Zahl** von Serienmarken muss **auf dem Markt benutzt** werden."),
        ("Selbständig kennzeichnende Stellung", "Ein Bestandteil eines **zusammengesetzten Zeichens** kann **auch ohne Prägung** eine selbständig kennzeichnende Stellung behalten; typisch: Ein Dritter kombiniert die **ältere Marke** mit seinem **Unternehmenskennzeichen**."),
        ("Verwechslungsgefahr im weiteren Sinne", "Der Verkehr **erkennt die Unterschiede**, nimmt aber **wirtschaftliche oder organisatorische Verbindungen** zwischen den Unternehmen an.")],
    "NS|Waren-/Dienstleistungsähnlichkeit": [
        "Die Waren/Dienstleistungen weisen unter Berücksichtigung **aller erheblichen Faktoren** (**Beschaffenheit**, **betriebliche Herkunft**, **Vertriebsart**, **Verwendungszweck**, **konkurrierend oder ergänzend**) **so enge Berührungspunkte** auf, dass der Verkehr meinen könnte, sie stammten aus **demselben** oder **wirtschaftlich verbundenen Unternehmen**.",
        ("Ähnlichkeit von Dienstleistungen", "In erster Linie **Art und Zweck** der Dienstleistung (**Nutzen für den Empfänger**) und die Vorstellung **gleicher Verantwortlichkeit**."),
        ("Absolute Unähnlichkeit", "Verwechslungsgefahr ist **trotz Identität der Marken** wegen des **Abstands der Waren**/Dienstleistungen **von vornherein ausgeschlossen**."),
        ("Auslegung des Waren- und Dienstleistungsverzeichnisses", "**Allgemeiner Sprachgebrauch**, **objektives Verkehrsverständnis**, **übliche Formulierungspraxis**; maßgeblich ist die **Registerlage**, nicht die tatsächlich vertriebenen Produkte.")],
    "NS|Kennzeichnungskraft": [
        "Die **Eignung** der Marke, sich **unabhängig von der Benutzungslage** als **Unterscheidungsmittel** für die Waren/Dienstleistungen eines Unternehmens bei den **beteiligten Verkehrskreisen** **einzuprägen**. Ohne konkrete Anhaltspunkte: **normale** Kennzeichnungskraft.",
        ("Steigerung der Kennzeichnungskraft", "Konkrete Angaben zu **Marktanteil**, **Intensität**, **geografischer Verbreitung** und **Dauer** der Benutzung sowie **Werbeaufwand**. Die Steigerung muss am **Anmeldetag der jüngeren Marke** bestehen und im **Entscheidungszeitpunkt fortbestehen**."),
        ("Schwächung durch Drittmarken", "**Ausnahmetatbestand**: **beträchtliche Zahl** von Drittzeichen auf **gleichen oder eng benachbarten** Waren/Dienstleistungen, deren **Benutzung** eine **Gewöhnung des Verkehrs** bewirkt; **reine Registereinträge** genügen nicht.")],
    "NS|Maßgeblicher Verkehrskreis / Durchschnittsverbraucher": [
        "**Normal informierter**, **angemessen aufmerksamer** und **verständiger** Durchschnittsverbraucher; der **Aufmerksamkeitsgrad** hängt von der **Warenart** ab; er verlässt sich auf ein **ungenaues Erinnerungsbild**."],
    "NS|Zeichenähnlichkeit / Gesamteindruck / Prägung": [
        "Maßgeblich ist der Gesamteindruck unter Berücksichtigung der **unterscheidungskräftigen und dominierenden Elemente**; der Verkehr nimmt die Marke auf, **wie sie ihm entgegentritt**, **ohne analysierende Betrachtung**. Beurteilt in **Bild, Klang und Sinngehalt**; Ähnlichkeit in **einem Bereich** genügt regelmäßig.",
        ("Prägung", "Ein Bestandteil prägt den **Gesamteindruck**, wenn die anderen Bestandteile **weitgehend in den Hintergrund treten** und den Gesamteindruck **nicht mitbestimmen**."),
        ("„Wort vor Bild“", "Bei Wort-/Bildmarken prägt der **Wortbestandteil** den **klanglichen Eindruck**, weil er die **einfachste Benennungsmöglichkeit** bietet.")],
    "NS|Neutralisierung": [
        "Eine klangliche Ähnlichkeit wird durch **Abweichungen im Bild** nur neutralisiert, wenn die Waren **regelmäßig nur auf Sicht** gekauft werden; nicht bei **mündlicher Nachfrage**, Empfehlung oder akustischer Werbung."],
    "NS|Komplexe Markenähnlichkeit": [
        "Übereinstimmungen in **Klang, Bild und Begriff**, die **einzeln nicht ausreichen**, können **zusammen** ein **sicheres Auseinanderhalten** aus der **Erinnerung** verhindern."],
    "NS|Bekannte Marke": [
        "Die Marke ist einem **bedeutenden Teil des Publikums** bekannt, das von den erfassten Waren/Dienstleistungen **betroffen** ist; Kriterien: **Marktanteil**, **Intensität**, **geografische Ausdehnung** und **Dauer** der Benutzung, **Werbeaufwand**."],
    "NS|Ernsthafte (rechtserhaltende) Benutzung": [
        "Benutzung entsprechend der **Hauptfunktion**, die **Ursprungsidentität** der Waren/Dienstleistungen zu garantieren, um für sie einen **Absatzmarkt zu erschließen oder zu sichern**; nicht bloß **symbolische Benutzung** zur **Wahrung der Rechte**."],
    "NS|Benutzungsschonfrist": [
        "**Fünf Jahre**, in denen die eingetragene Marke **ohne Benutzung voll durchsetzbar** ist; Beginn mit dem Tag, ab dem **kein Widerspruch mehr möglich** ist, bei Widerspruch mit **Rechtskraft der Entscheidung** oder **Rücknahme**."],
    "NS|Teilbenutzung / „erweiterte Minimallösung“": [
        "Bei Benutzung nur für eine **Spezialware** unter einem **weiten Oberbegriff** gilt die Marke nur für die **benutzte Ware** als benutzt, einschließlich **gleichartiger Waren** mit **gleichem Verwendungszweck**."],
    "NS|Benutzung im geschäftlichen Verkehr": [
        "Benutzung im Zusammenhang mit einer auf einen **wirtschaftlichen Vorteil** gerichteten **kommerziellen Tätigkeit** und **nicht im privaten Bereich**."],
    "NS|Markenmäßige Benutzung / Beeinträchtigung der Herkunftsfunktion": [
        "Der Verkehr versteht das Zeichen als **Hinweis auf die betriebliche Herkunft**; auch eine **Modellbezeichnung** neben einer **Herstellerangabe** kann markenmäßig sein."],
    "NS|Unberechtigte Schutzrechtsverwarnung": [
        "**Rechtswidriger und schuldhafter Eingriff** in den **eingerichteten und ausgeübten Gewerbebetrieb** (§ 823 Abs. 1 BGB); verpflichtet zu **Schadensersatz**."],
    "NS|Wiedereinsetzung „ohne Verschulden“": [
        "Kein Verschulden, wenn die **im Verkehr erforderliche** und **zumutbare Sorgfalt** beachtet wurde. Das **Verschulden des Bevollmächtigten** wird zugerechnet; Fehler **sorgfältig ausgewählter, angeleiteter und überwachter** Büroangestellter nicht, sofern kein **Organisationsverschulden** vorliegt."],
    "NS|Beschwer": [
        "**Formelle Beschwer**: Die Entscheidung **bleibt hinter dem Antrag** des Beteiligten **zurück**; sie ist **Voraussetzung für die Beschwerde**."],
    "NS|Unselbständige Anschlussbeschwerde": [
        "**Anschluss** des Beschwerdegegners an die Beschwerde des Gegners, auch **nach Ablauf der eigenen Beschwerdefrist**; sie **verliert ihre Wirkung**, wenn die Hauptbeschwerde **zurückgenommen** oder **als unzulässig verworfen** wird."],
    "NS|Wesentlicher Verfahrensmangel": [
        "Das Verfahren ist **nicht mehr als ordnungsgemäße Grundlage** für die **darauf beruhende Entscheidung** anzusehen."],
    "NS|Kostenauferlegung aus Billigkeit": [
        "Es bedarf **stets besonderer Umstände**, insbesondere eines Verhaltens, das mit der **prozessualen Sorgfalt** nicht zu vereinbaren ist, etwa Rechtsverfolgung in **aussichtsloser Situation**; der **Verfahrensausgang allein** genügt nicht."],
    # ---------------- RP1 ----------------
    "RP1|„Betreffender Sektor“ (Fachkreise)": [
        "**Nicht auf den Sektor** des Erzeugnisses **beschränkt**, in das das angegriffene Design **aufgenommen** werden soll."],
    "RP1|Informierter Benutzer": [
        "**Kennt verschiedene Designs** des betreffenden Wirtschaftsbereichs, hat **gewisse Kenntnisse** über deren übliche Elemente und benutzt die Produkte mit **vergleichsweise großer Aufmerksamkeit**; er steht **zwischen** dem **Durchschnittsverbraucher** und dem **Fachmann**."],
    "RP1|Gesamteindruck / „déjà-vu“": [
        "Eigenart ergibt sich aus einem **Gesamteindruck der Unähnlichkeit** bzw. dem **Fehlen** eines „déjà-vu“ aus Sicht des **informierten Benutzers**; **nicht markante Unterschiede** bleiben außer Betracht; **Einzelvergleich** mit älteren Designs, keine Kombination isolierter Elemente."],
    "RP1|Grad der Gestaltungsfreiheit": [
        "**Spielraum des Entwerfers**, begrenzt durch **technische Funktion**, **Normen** und **gesetzliche Vorschriften**, nicht durch Trends. Eine **Marktsättigung** kann den Benutzer für Unterschiede **sensibilisieren**."],
    "RP1|Wechselwirkung / Musterdichte": [
        "**Hohe Musterdichte** und damit **kleiner Gestaltungsspielraum** führen zu einem **engen Schutzumfang**: Schon **geringe Gestaltungsunterschiede** können einen anderen Gesamteindruck hervorrufen. Geringe Musterdichte und großer Gestaltungsspielraum führen zu einem **weiten Schutzumfang**."],
    "RP1|Schutzumfang (Bemessung)": [
        "Bestimmt durch die **Musterdichte** einerseits und die **Ausnutzung des Gestaltungsspielraums** bzw. den **Abstand zum vorbekannten Formenschatz** andererseits."],
    "RP1|Vorbekannter Formenschatz": [
        "**Gesamtheit** der vor dem **Anmelde- bzw. Prioritätstag** **offenbarten** Designs."],
    "RP1|Einheitlicher Schutzgegenstand": [
        "Eine Einzelanmeldung muss die Erscheinungsform **eines Erzeugnisses** zeigen. Zeigen die Darstellungen **verschiedene Ausführungsformen** mit unterschiedlichen Merkmalen, ist das Design **nichtig**; eine **Schnittmenge** ist unzulässig."],
    "RP1|Ausschließlich technisch bedingt": [
        "Die technische Funktion war der **einzige Faktor**, der das Merkmal bestimmt hat; dass **alternative Gestaltungen** existieren, ist **nicht allein entscheidend**; maßgeblich sind **objektive Umstände**."],
    "RP1|Wiederholungsgefahr": [
        "Die **ernsthafte, auf Tatsachen gegründete Gefahr** einer **erneuten gleichartigen Verletzung**; sie wird durch eine begangene Verletzung **vermutet** und grundsätzlich nur durch eine **strafbewehrte Unterlassungserklärung** ausgeräumt."],
    "RP1|Erstbegehungsgefahr": [
        "**Ernsthafte und greifbare tatsächliche Anhaltspunkte** dafür, dass eine Verletzung **in naher Zukunft bevorsteht**; sie entfällt schon durch einen **ernsthaften Gegenakt**, eine **Unterlassungserklärung** ist nicht nötig."],
    "RP1|Vorsatz": [
        "**Wissen und Wollen** der **Tatbestandsverwirklichung**."],
    "RP1|Abmahnung": [
        "**Aufforderung** an den Verletzer, ein **bestimmtes Verhalten zu unterlassen** und eine **strafbewehrte Unterlassungserklärung** abzugeben, unter **Androhung gerichtlicher Schritte**."],
    "RP1|Berechtigungsanfrage": [
        "**Anfrage**, aufgrund **welcher Rechte** der andere zu der Handlung **berechtigt** sei, **ohne Unterlassungsforderung**; daher kein Risiko einer **unberechtigten Schutzrechtsverwarnung**."],
    "RP1|Dringlichkeit (Verfügungsgrund)": [
        "Der Antragsteller darf **nicht zu lange zugewartet** haben, nachdem er **Kenntnis von Verletzung und Verletzer** hatte; die Frist ist **OLG-abhängig** (ca. 1 bis 2 Monate); im Designrecht **keine Dringlichkeitsvermutung**."],
    # ---------------- RP2 ----------------
    "RP2|Aufgaben- / Erfahrungserfindung": [
        "Aufgabenerfindung: aus der dem Arbeitnehmer im Betrieb **obliegenden Tätigkeit** **entstanden**. Erfahrungserfindung: beruht **maßgeblich** auf **Erfahrungen oder Arbeiten des Betriebs**."],
    "RP2|„Gemacht“ / fertige Erfindung": [
        "Fertig ist die Erfindung, wenn die **technische Lehre ausführbar** ist, d. h. der **Durchschnittsfachmann** nach den Angaben **mit Erfolgsaussicht arbeiten** kann."],
    "RP2|Monopolprinzip": [
        "Vergütet wird **nicht die Arbeitsleistung** (mit dem **Gehalt abgegolten**), sondern die **Teilhabe an den Vorteilen**, die dem Arbeitgeber **kausal** aus dem **rechtlichen Monopol** bzw. der **Vorzugsstellung** zufließen. Gegenbegriff: **Sonderleistungsprinzip**."],
    "RP2|Erfindungswert": [
        "Der **geldwerte Vorteil**, der dem **Arbeitgeber** aufgrund der Diensterfindung **tatsächlich zufließt**."],
    "RP2|Lizenzanalogie": [
        "**Fiktive Nachbildung eines Lizenzvertrags**, den **vernünftige Parteien** geschlossen hätten, wenn die Diensterfindung die Erfindung eines **freien Erfinders** wäre: **Bezugsgröße** mal **marktüblicher Lizenzsatz**."],
    "RP2|Konkrete vs. abstrakte Lizenzanalogie": [
        "Konkret: Bezugsgröße und Lizenzsatz werden einem **tatsächlich geschlossenen Lizenzvertrag** über die Erfindung entnommen. Das hat **Vorrang**; für eine abstrakte Lizenzanalogie bleibt dann **kein Raum**."],
    "RP2|Technisch-wirtschaftliche Bezugsgröße": [
        "Die technisch-wirtschaftliche (**funktionelle**) **Einheit**, die noch von der Erfindung **wesentlich geprägt** bzw. in ihren **Funktionen wesentlich beeinflusst** wird."],
    "RP2|Erfindungswert bei Lizenzeinnahmen": [
        "**Nettolizenzeinnahme** mal ca. **30 %** oder **Bruttolizenzeinnahme** mal ca. **20 %**; mit den 20 % sind **alle Abzüge pauschal** erfasst."],
    "RP2|Berufsgeläufige Überlegungen": [
        "Der Erfinder bewegt sich im Rahmen der **Denkgesetze und Kenntnisse**, die ihm durch **Ausbildung**, **Weiterbildung** und/oder **berufliche Praxis** vermittelt worden sind und die er für seine **berufliche Tätigkeit haben muss**."],
    "RP2|Pauschalvergütung": [
        "**Einmalbetrag**, der die gesamte, auch **künftige Verwertung** **abgelten** soll; die **Ungewissheit** über die Zukunft ist **eingepreist**."],
    "RP2|Vorläufige Vergütung": [
        "Vergütung **ab Benutzungsaufnahme** schon **vor der Erteilung**, mit **Risikoabschlag**; **keine Rückforderung**, wenn das Schutzrecht später versagt wird."],
    "RP2|„Wesentlich“ i.S.d. § 12 Abs. 6": [
        "Nachträgliche Veränderung, die zu einem derart **auffallenden Missverhältnis** von **Leistung und gesetzlichem Anspruch** führt, dass ein Festhalten am Grundsatz der **Vertragstreue** **nicht mehr zumutbar** erscheint."],
    "RP2|„Erheblich unbillig“": [
        "Eine Vertragspartei wird **bereits zum Zeitpunkt des Abschlusses** **erkennbar** **erheblich benachteiligt** (**ex ante**); in der Literatur: Abweichung ab ca. **50 %** von der angemessenen Vergütung."],
    "RP2|Auskunftsanspruch": [
        "Aus § 242 BGB, zu **Gewohnheitsrecht** erstarkt: Der Berechtigte ist **entschuldbar im Ungewissen** über **Bestehen oder Umfang** seines Rechts, und der Verpflichtete kann die Auskunft **unschwer erteilen**. Geschuldet ist eine reine **Wissenserklärung**."],
    "RP2|Rechnungslegung": [
        "**Geordnete Zusammenstellung der Einnahmen**, soweit üblich **mit Belegen** (§ 259 Abs. 1 BGB); setzt eine vom Arbeitgeber verursachte Situation **wachsenden Misstrauens** voraus."],
    "RP2|Erfinder": [
        "Wer den **Erfindungsgedanken erkennt**, dessen **schöpferischer Tätigkeit** die Erfindung also **entspringt**."],
    "RP2|Miterfinder": [
        "Alle, die einen **schöpferischen Beitrag** zur **technischen Lehre** der Erfindung geleistet haben; maßgeblich ist die **gesamte unter Schutz gestellte Lehre** und ihr **Zustandekommen**."],
}


def karten(teil, begriff):
    """[(Titel, Merksatz, Schlagworte)] zu einem [R]-Begriff; leer, wenn kein Merksatz hinterlegt ist."""
    import re
    out = []
    for n, k in enumerate(MERK.get(f"{teil}|{begriff}", [])):
        titel, kurz = (begriff, k) if isinstance(k, str) else k
        out.append((titel, kurz, re.findall(r"\*\*(.+?)\*\*", kurz)))
    return out
