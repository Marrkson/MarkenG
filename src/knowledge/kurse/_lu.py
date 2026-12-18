# -*- coding: utf-8 -*-
"""Kurse „Auswendig für die Prüfung“: die Lernübersicht der DE-Patentanwaltsprüfung (Top-3-Prüfungsschemata und Definitionen je
Prüfungsteil) als Lerneinheiten. Daten: lernuebersicht.json (erzeugt von tools/import_lernuebersicht.py aus der Markdown-Vorlage).

Je Teil:
  Kapitel „Überblick“        Häufigkeit in den Altklausuren 2018–2025, Merkhilfen und Hinweise (intro)
  Kapitel je Schema          ein intro je Gliederungspunkt (I., II. … / A., B. …) und „Typische Fallen“, danach Drill zur Reihenfolge (mc)
  Kapitel je Definitionsgruppe  je Begriff eine Frage „Was bedeutet …?“ (mc), bei [R]-Definitionen zusätzlich die Umkehrfrage
[R] = Rechtsprechung/Lehre (auswendig lernen), [G] = im Gesetz (Norm kennen), [RL] = Vergütungsrichtlinien.
Zitate ohne Gesetzesangabe werden mit dem Hauptgesetz des Teils qualifiziert (TS: PatG, RP1: DesignG, RP2: ArbnErfG; NS: MarkenG ist
ohnehin Kontextgesetz des Markenpakets)."""
import hashlib
import json
import re
from pathlib import Path

from ._helpers import intro, karte, mc
from ..gesetze import resolve

DATA = json.loads((Path(__file__).with_name("lernuebersicht.json")).read_text(encoding="utf-8"))
REIHE = "Auswendig für die Prüfung (Juni 2027)"
MAXOPT = 220
TAGTEXT = {"R": "Rechtsprechung/Lehre – steht nicht im Gesetz, also auswendig lernen.",
           "G": "Steht im Gesetz – Norm kennen und schnell finden.",
           "RL": "Vergütungsrichtlinien – kein Gesetz; Nummer der RL kennen."}


def _rng(key):
    return int(hashlib.md5(key.encode("utf-8")).hexdigest(), 16)


def _pick(pool, exclude, n, key):
    """n Ablenker aus pool (deterministisch nach key), ohne exclude und ohne Dubletten."""
    cand = [p for p in dict.fromkeys(pool) if p and p not in exclude]
    cand.sort(key=lambda p: _rng(key + "|" + p))
    return cand[:n]


def _shuffle(correct, distractors, key):
    opts = [correct] + distractors
    opts.sort(key=lambda p: _rng(key + "#" + p))
    return opts, opts.index(correct)


def _flat(s, limit=MAXOPT):
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s).replace("\n", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= limit else s[:limit].rsplit(" ", 1)[0].rstrip(",;:") + " …"


STOP = set("""aber alle allem allen aller alles also andere anderen anderer anderes auch auf aus bei beim bereits bzw dabei daher damit dann darf dass davon dazu deren derer dessen diese diesem diesen dieser dieses durch eine einem einen einer eines etwa falls ferner für gegen gegenüber hierbei hinaus insbesondere jede jedem jeden jeder jedes jedoch kann kein keine keinem keinen keiner können müssen nach nicht noch nur oder ohne sein seine seinem seinen seiner selbst sich sind soll sowie über unter vgl vom von vor während weil welche welchem welchen welcher wenn werden wird wobei worden zwar zwischen beziehungsweise jeweils regelmäßig grundsätzlich mindestens solche solchen solcher gilt liegt vorliegt
sinne verschiedene tatsächlich bestimmten bestimmte gesetzes gesetz begriff begriffe fundstelle beispiel beispiele klausur siehe definition definiert definiere einzelfall
haben hatte einer eines muss gemäß bereits wurde wurden würde lässt daraus darauf dadurch hierzu sodass soweit""".split())


def _kern(definition):
    """Kerndefinition: der erste Satz (Abkürzungen wie „z.B.“, „i.S.d.“, „Abs.“ zählen nicht als Satzende); Zusätze danach
    (Beispiele, Fundstellen, Klausurhinweise) liefern keine Schlüsselwörter, solange der erste Satz genug hergibt."""
    for m in re.finditer(r"[.!?]“?\s+(?=[A-ZÄÖÜ„])", definition):
        wort = re.search(r"(\S*)$", definition[:m.start()]).group(1)
        if len(wort) > 3 and "." not in wort:
            return definition[:m.end()]
    return definition


def _stichworte(definition, begriff, n=8):
    """Bis zu n Schlüsselwörter der Definition für den Abgleich in der Abfragekarte: inhaltstragende Wörter (ab 5 Buchstaben), ohne
    Füllwörter, Gesetzeskürzel und Wörter des gesuchten Begriffs selbst; in der Reihenfolge des Textes."""
    kern = _kern(definition)
    if kern != definition and len(re.findall(r"[A-Za-zÄÖÜäöüß]{5,}", kern)) >= 5:
        definition = kern
    t = re.sub(r"\*\*|\[[A-Z]+\]", " ", definition)
    t = re.sub(r"(?:§§?|Art\.|R\.|Rn\.)\s*[\d\w.,–\- ]*?(?=[;:)(]|$|\s[A-ZÄÖÜa-zäöü]{4,})", " ", t)
    eigen = {w.lower()[:6] for w in re.findall(r"[A-Za-zÄÖÜäöüß]{4,}", begriff)}
    out = []
    for w in re.findall(r"[A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß-]{4,}", t):
        w = w.strip("-")
        k = w.lower()
        if len(w) < 5 or (w[0].islower() and len(w) < 8) or k in STOP or w in PARAS or k[:6] in eigen or any(k[:6] == o.lower()[:6] for o in out):
            continue
        out.append(w)
    # lange und großgeschriebene Wörter (Substantive) tragen den Inhalt; bei Überzahl die längsten, Reihenfolge des Textes bleibt
    if len(out) > n:
        keep = set(sorted(out, key=lambda w: (w[0].isupper(), len(w)), reverse=True)[:n])
        out = [w for w in out if w in keep]
    return out


def _unterpunkte(text):
    """Nummerierte Unterpunkte eines Schemablocks („1. **Statthaftigkeit:** …“) als kurze Stichzeile „1. Statthaftigkeit“."""
    out = []
    for m in re.finditer(r"^(\d+)\.\s+(.+)$", text, re.M):
        z = m.group(2)
        b = re.match(r"\*\*(.+?)\*\*", z)
        z = b.group(1) if b else re.split(r"[:;(]|\s[–-]\s", z)[0]
        z = re.sub(r"\*\*", "", z).strip().rstrip(":.,")
        out.append(f"{m.group(1)}. {_flat(z, 70)}")
    return out


def _kurztitel(t):
    return re.sub(r"\s*\(.*$", "", t).strip()


# Stellen der Vorlage, die der Zitaterkenner sonst falsch liest (vor der allgemeinen Kettenauflösung)
FIXES = [("§§ 4 Nr. 2, 3 und 5", "§ 4 Nr. 2 und 3, § 5"), ("Art. 8 Abs. 2 DesignG Rom II", "Art. 8 Abs. 2 Rom-II-VO"),
         ("Art. 8 Abs. 2 Rom II", "Art. 8 Abs. 2 Rom-II-VO"), ("Rom I-VO", "Rom-I-VO"), ("§ 5 Abs. 1 PatG", "§ 5 PatG"),
         ("a.F.: § 8 Abs. 1 Nr. 1–3", "§ 8 Abs. 1 Nr. 1–3 ArbnErfG a.F."), ("§ 42 Nr. 4 – 30 %", "§ 42 Nr. 4: 30 %"),
         ("(a.F. §§ 6, 7, 10)", "(§§ 6, 7, 10 ArbnErfG a.F.)")]
_ITEM = r"\d+[a-z]?(?:\s*[–-]\s*\d+[a-z]?|\s+ff?\.)?(?:\s+(?:Abs\.|Nr\.|S\.|lit\.)\s*\d+[a-z]?(?:\s*[–-]\s*\d+)?)*"
_KETTE = re.compile(r"§§\s+(" + _ITEM + r"(?:(?:,\s+|\s+und\s+)" + _ITEM + r")+)")
PARAS = {k: set(v) for k, v in json.loads((Path(__file__).resolve().parents[3] / "data" / "gesetze_paragraphen.json")
                                         .read_text(encoding="utf-8")).items()}
_LAWWORD = re.compile(r"\b(" + "|".join(sorted((re.escape(k) for k in PARAS), key=len, reverse=True)) + r")\b")


def _ketten(s):
    """„§§ 43 Abs. 1, 26, 25“ -> „§ 43 Abs. 1, § 26, § 25“, sobald ein Glied einen Absatz/eine Nummer trägt; sonst liest der
    Zitaterkenner die folgenden Zahlen als Absätze des ersten Paragraphen (PLAYBOOK 4). Reine Paragraphenlisten bleiben."""
    for a, b in FIXES:
        s = s.replace(a, b)

    def rep(m):
        glieder = re.split(r"(,\s+|\s+und\s+)", m.group(1))
        if not any(re.search(r"Abs\.|Nr\.|S\.|lit\.", g) for g in glieder[0::2]):
            return m.group(0)
        return "".join(g if i % 2 else "§ " + g for i, g in enumerate(glieder))
    return _KETTE.sub(rep, s)


def _para(m):
    x = re.match(r"\s*§§?\s*(\d+[a-z]?)", m.group(0))
    return x.group(1) if x else None


def _qualifier(law, art_law):
    """Zitate ohne Gesetz: Artikel bekommen `art_law` (RP1: GGV, TS: EPÜ). Paragraphen bekommen das zuletzt davor in derselben Zeile
    `law`, wenn es den Paragraphen dort gibt; sonst das zuletzt davor in derselben Zeile genannte Gesetz, das ihn hat
    („§§ 741–758 BGB (v. a. § 743 Abs. 2 …)“), sonst das BGB."""
    def q(s):
        s = _ketten(s)
        if not law:
            return s
        out, pos = [], 0
        for m, _, how in resolve(s, None):
            if how != "kontext":
                continue
            if m.group(0).lstrip().startswith("Art"):
                g = art_law
            else:
                nr = _para(m)
                zeile = s[s.rfind("\n", 0, m.start()) + 1:m.start()]
                vorher = [w for w in _LAWWORD.findall(zeile)]
                if nr in PARAS.get(law, ()) or law not in PARAS:
                    g = law
                else:
                    g = next((c for c in reversed(vorher) if nr in PARAS.get(c, ())), "BGB" if nr in PARAS["BGB"] else law)
            if not g:
                continue
            out.append(s[pos:m.end()] + " " + g)
            pos = m.end()
        return "".join(out) + s[pos:]
    return q


def kurs(kid, teil, gebiet, law, titel, untertitel, farbe, beschreibung, art_law=None):
    d = DATA["teile"][teil]
    Q = _qualifier(law, art_law)
    kapitel = []
    letters = iter("abcdefghijklmnopqrstuvwxyz")

    # ------------------------------------------------------------ Überblick
    cid = kid + next(letters)
    ein = [intro(f"{cid}-{i}", Q(b["titel"]), Q(b["text"]), abschnitt="Überblick") for i, b in enumerate(d["ueberblick"])]
    ein += [intro(f"{cid}-{len(ein) + i}", Q(h["titel"]), Q(h["text"]), abschnitt="Hinweise") for i, h in enumerate(d["hinweise"])]
    kapitel.append(dict(id=cid, titel=f"{teil}: Überblick und Merkhilfen", einheiten=ein))

    # ------------------------------------------------------------ Schemata
    for s in d["schemata"]:
        cid = kid + next(letters)
        sname = re.sub(r"^(Schema \d+|Kurzschema \d+[^:]*):\s*", "", s["titel"])
        snr = re.match(r"^(Schema \d+|Kurzschema \d+|Kurz)", s["titel"])
        snr = snr.group(1) if snr else "Schema"
        ein = [intro(f"{cid}-{i}", Q(b["titel"]), Q(b["text"]) or Q(b["titel"]), abschnitt="Schema") for i, b in enumerate(s["bloecke"])]
        punkte = [b["titel"] for b in s["bloecke"] if b["punkt"]]
        kurz = [Q(_kurztitel(p)) for p in punkte]
        if len(punkte) >= 4:
            n = len(ein)
            o, r = _shuffle(kurz[0], _pick(kurz[1:], {kurz[0]}, 3, cid + "start"), cid + "start")
            ein.append(mc(f"{cid}-{n}", "Womit beginnt das Schema?", Q(f"{snr} ({sname}): Mit welchem Prüfungspunkt beginnen Sie?"),
                          [Q(x) for x in o], r, [Q("**Reihenfolge:** " + " → ".join(kurz))],
                          merke="Die Reihenfolge der Prüfungspunkte ist das Gerüst der Lösung.", level=1, abschnitt="Drill: Reihenfolge"))
            for i in range(len(kurz) - 1):
                key = f"{cid}-{i}-next"
                o, r = _shuffle(kurz[i + 1], _pick(kurz, {kurz[i], kurz[i + 1]}, 3, key), key)
                ein.append(mc(f"{cid}-{n + 1 + i}", f"Nach Punkt {i + 1}", Q(f"{snr}: Welcher Prüfungspunkt folgt auf „{kurz[i]}“?"),
                              [Q(x) for x in o], r, [Q("**Reihenfolge:** " + " → ".join(kurz))], level=2, abschnitt="Drill: Reihenfolge"))
        if len(punkte) >= 3:
            zeilen, sw = [], []
            for b in (b for b in s["bloecke"] if b["punkt"]):
                k = _kurztitel(b["titel"])
                zeilen.append(f"**{k}**")
                sw += _stichworte(re.sub(r"^[A-Z0-9IVX]+\.\s*", "", k), "", 1)
                for u in _unterpunkte(b["text"]):
                    zeilen.append(f"   {u}")
                    sw += _stichworte(u, "", 1)
            ein.append(karte(f"{cid}-k", f"Schema aus dem Kopf: {Q(sname)}",
                             Q(f"{snr} ({sname}): Nennen Sie die Prüfungspunkte mit Unterpunkten in der richtigen Reihenfolge."),
                             [Q("\n".join(zeilen))], stichworte=list(dict.fromkeys(sw)), level=2,
                             merke="Erst die Gliederung, dann der Inhalt: Wer die Reihenfolge sicher kann, vergisst in der Klausur keinen Punkt. "
                                   "Die Einzelheiten stehen in den Einheiten davor.",
                             abschnitt="Abfragekarte: Schema aus dem Kopf"))
        kapitel.append(dict(id=cid, titel=Q(f"{teil} {snr}: {sname}"), einheiten=ein))

    # ------------------------------------------------------------ Definitionen
    alle = [i for g in d["definitionen"] for i in g["items"]]
    for g in d["definitionen"]:
        cid = kid + next(letters)
        ein = []
        defs_g = [_flat(i["definition"]) for i in g["items"]]
        defs_a = [_flat(i["definition"]) for i in alle]
        for i in g["items"]:
            key = cid + i["begriff"]
            richtig = _flat(i["definition"])
            dist = _pick(defs_g, {richtig}, 3, key)
            if len(dist) < 3:
                dist += _pick(defs_a, {richtig, *dist}, 3 - len(dist), key + "a")
            o, r = _shuffle(richtig, dist, key)
            loes = [Q(f"**{i['begriff']}:** {i['definition']}"), Q(f"Quelle: {i['quelle']}")]
            if i.get("klausur"):
                loes.append(Q(f"In der Klausur: {i['klausur']}"))
            tag = i.get("tag") or ""
            merke = TAGTEXT.get(tag, "")
            ein.append(mc(f"{cid}-{len(ein)}", Q(i["begriff"]), Q(f"Was bedeutet „{i['begriff']}“?" + (f" [{tag}]" if tag else "")),
                          [Q(x) for x in o], r, loes, merke=merke, level=2 if tag == "R" else 1, abschnitt="Definition"))
            if tag == "R":
                begriffe = [x["begriff"] for x in g["items"]] + [x["begriff"] for x in alle]
                o, r = _shuffle(i["begriff"], _pick(begriffe, {i["begriff"]}, 3, key + "rev"), key + "rev")
                ein.append(mc(f"{cid}-{len(ein)}", Q(f"Begriff gesucht: {_flat(i['begriff'], 40)}"),
                              Q(f"Welcher Begriff ist so definiert? „{_flat(i['definition'], 260)}“"), [Q(x) for x in o], r, loes,
                              merke=merke, level=2, abschnitt="Umkehrfrage [R]"))
        for j, i in enumerate(g["items"]):
            tag = i.get("tag") or ""
            loes = [Q(f"**{i['begriff']}:** {i['definition']}"), Q(f"Quelle: {i['quelle']}")]
            if i.get("klausur"):
                loes.append(Q(f"In der Klausur: {i['klausur']}"))
            ein.append(karte(f"{cid}-k{j}", Q(i["begriff"]), Q(f"Definieren Sie „{i['begriff']}“." + (f" [{tag}]" if tag else "")), loes,
                             stichworte=_stichworte(i["definition"], i["begriff"]), merke=TAGTEXT.get(tag, ""),
                             level=2 if tag == "R" else 1, abschnitt="Abfragekarten: selbst formulieren"))
        kapitel.append(dict(id=cid, titel=Q(f"{teil} Definitionen: {re.sub(r'^[A-Za-z0-9IVX]+[.)]\s*', '', g['gruppe'])}"), einheiten=ein))

    n_def = len(alle)
    n_r = sum(1 for i in alle if i.get("tag") == "R")
    return dict(id=kid, gebiet=gebiet, reihe=REIHE, titel=titel, untertitel=untertitel, farbe=farbe, icon="schema",
                beschreibung=beschreibung + f" Stand der Vorlage: {DATA.get('stand', '')}; {len(d['schemata'])} Schemata, "
                                           f"{n_def} Definitionen, davon {n_r} aus der Rechtsprechung [R].",
                kapitel=kapitel)
