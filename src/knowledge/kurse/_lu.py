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

from . import lu_merk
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


_FUND = {}
_fp = Path(__file__).with_name("lu_fundstellen.json")
if _fp.exists():
    for _r in json.loads(_fp.read_text(encoding="utf-8")):
        if _r.get("wortlaut") and _r["status"] in ("wörtlich", "inhaltlich", "anderer Abs.", "prüfen"):
            _FUND.setdefault((_r["teil"], _r["begriff"]), []).append(_r)
_ARTLAW = {"GGV", "EPÜ", "GG", "PVÜ", "UMV"}
_VERGRL = {x["nr"]: x for x in json.loads((Path(__file__).resolve().parents[3] / "data" / "arbnerfg_vergrl.json").read_text(encoding="utf-8"))["nummern"]}


def _gesetz(i):
    """[G] und [RL]: steht im Gesetz bzw. in den Vergütungsrichtlinien; dort zählt die Fundstelle, der Inhalt nur grob."""
    return (i.get("tag") or "") in ("G", "RL")


def _fundstelle(i):
    """Erste Fundstelle aus der Quellenangabe („**[G]** § 3 Abs. 1 S. 1 PatG; Art. 54 …“ -> „§ 3 Abs. 1 S. 1 PatG“)."""
    if i.get("tag") == "RL":
        m = re.search(r"Nr\.\s*(\d+)", i["quelle"])
        if m:
            return f"RL Nr. {m.group(1)}"
    for t in (i["quelle"], i["definition"]):
        t = re.sub(r"\*\*|\[[A-Z/]+\]", " ", t)
        m = re.search(r"(?:§§?|Art\.|RL Nr\.|Nr\.)\s*\d[^;()]*", t)
        if m:
            return re.sub(r"\s+", " ", re.split(r"\.\s+[A-ZÄÖÜ„]|,\s+(?:Begriff|Inhalt|Bemessung)|\s[–-]\s|\s/\s", m.group(0))[0]).strip(" .,:")
    return i["quelle"]


def _normnr(f):
    """„§ 3 Abs. 1 S. 1 PatG“ -> „§ 3“ (für Abgleich und Ablenker)."""
    m = re.match(r"(§§?|Art\.|RL Nr\.|Nr\.)\s*(\d+[a-z]?)", f)
    return f"{m.group(1).replace('§§', '§')} {m.group(2)}" if m else f


def _unverlinkt(s):
    """Zitat als reiner Text (Wortverbinder nach §/Art.): in Antwortoptionen der Fundstellenfrage, damit ein Tipp auf die Option
    sie auswählt und nicht die Norm öffnet; verlinkt ist die Fundstelle in der Lösung."""
    return re.sub(r"(§+|\bArt(?=\.)|\bNr(?=\.))", lambda m: m.group(1) + "\u2060", s)


def _normteile(fs):
    """Fundstelle in Prüfpunkte zerlegen: „§ 3 Abs. 1 S. 2 PatG“ -> ["§ 3", "Abs. 1", "S. 2", "PatG"].
    Bei Aufzählungen („Abs. 1, 2“, „Nr. 1–3“) zählt die erste Zahl; die volle Fundstelle steht in der Lösung."""
    fs = fs.split(":")[0]
    out = []
    for m in re.finditer(r"(§§?|Art\.|RL Nr\.|UAbs\.|Abs\.|S\.|Nr\.|Alt\.)\s*(\d+[a-z]?(?:\s[A-F]\b)?)|\b([A-ZÄÖÜ][A-Za-zÄÖÜäöü]*(?:G|O|VO|Ü|V|B|ZV))\b", fs):
        t = m.group(3) or f"{m.group(1).replace('§§', '§')} {m.group(2)}"
        if t not in out:
            out.append(t)
    return out


def _normstich(fs, Q):
    """Stichwort der Fundstelle mit Gesetz („§ 1 DesignG“); die App vergleicht nur „§ 1“."""
    lw = re.search(r"\s([A-ZÄÖÜ][A-Za-zÄÖÜäöü]*(?:G|O|VO|Ü|V|B|ZV|RL))$", fs)
    t = _normnr(fs)
    return t if t.startswith("RL") else f"{t} {lw.group(1)}" if lw else Q(t)


def _wortlaut(teil, i, law, art_law, n=2, maxlen=700):
    """Amtlicher Wortlaut der zitierten Normen (tools/check_lu_fundstellen.py, gesetze-im-internet.de, EUR-Lex, epo.org)."""
    out, seen = [], set()
    if i.get("tag") == "RL":
        m = re.search(r"Nr\.\s*(\d+)", i["quelle"])
        x = _VERGRL.get(m.group(1)) if m else None
        if x:
            w = " ".join(x["absaetze"])
            w = w if len(w) <= maxlen else w[:maxlen].rsplit(" ", 1)[0] + " …"
            return [f"**Wortlaut RL Nr. {x['nr']} ({x['titel']}):** „{w}“"]
        return []
    for r in _FUND.get((teil, i["begriff"]), []):
        art = r["law"] in _ARTLAW
        nr = r["nr"].replace("§", " § ") if "§" in r["nr"] else r["nr"]
        z = f"{'Art.' if art or '§' in r['nr'] else '§'} {nr}{' Abs. ' + r['abs'] if r.get('abs') else ''} {r['law']}"
        if (r["law"], r["nr"]) in seen:
            continue
        seen.add((r["law"], r["nr"]))
        w = r["wortlaut"]
        w = w if len(w) <= maxlen else w[:maxlen].rsplit(" ", 1)[0] + " …"
        # Wortlaut als Zitat ohne Verlinkung: Verweise darin („§ 73 Abs. 2 des Patentgesetzes“) meinen oft ein anderes Gesetz;
        # ein Wortverbinder nach §/Art. verhindert, dass App und check_zitate sie als Zitate lesen. Verlinkt ist die Fundstelle darüber.
        w = re.sub(r"(§+|\bArt(?=ikel|\.)|\bRegel(?=\s+\d))", lambda m: m.group(1) + "\u2060", w)
        out.append(_qualifier(law, art_law)(f"**Wortlaut {z}:**") + " " + f"„{w}“")
        if len(out) >= n:
            break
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
    # Je Gruppe zuerst die [R]-Begriffe (auswendig: Bedeutung, Umkehrfrage, Abfragekarte zum Ausformulieren), dann die [G]/[RL]-Begriffe
    # (im Gesetz: Fundstelle, Bedeutung grob, Abfragekarte „Wo steht es?“ mit dem amtlichen Wortlaut). IDs: die bisherigen laufenden
    # Nummern (Bedeutung, Umkehrfrage) und cid-k<j> (Karte [R]) bleiben, damit der Lernstand erhalten bleibt; neu sind cid-f<j>
    # (Fundstellenfrage) und cid-g<j> (Karte [G]).
    alle = [i for g in d["definitionen"] for i in g["items"]]
    fund_teil = [_fundstelle(i) for i in alle if _gesetz(i)]
    for g in d["definitionen"]:
        cid = kid + next(letters)
        ids, n = {}, 0
        for i in g["items"]:
            ids[(i["begriff"], "def")] = f"{cid}-{n}"
            n += 1
            if (i.get("tag") or "") == "R":
                ids[(i["begriff"], "rev")] = f"{cid}-{n}"
                n += 1
        defs_g = [_flat(i["definition"]) for i in g["items"]]
        defs_a = [_flat(i["definition"]) for i in alle]
        rq, rk, gq, gk = [], [], [], []
        for j, i in enumerate(g["items"]):
            key = cid + i["begriff"]
            tag = i.get("tag") or ""
            lern = "G" if _gesetz(i) else "R"
            richtig = _flat(i["definition"])
            dist = _pick(defs_g, {richtig}, 3, key)
            if len(dist) < 3:
                dist += _pick(defs_a, {richtig, *dist}, 3 - len(dist), key + "a")
            o, r = _shuffle(richtig, dist, key)
            loes = [Q(f"**{i['begriff']}:** {i['definition']}"), Q(f"Quelle: {i['quelle']}")]
            if i.get("klausur"):
                loes.append(Q(f"In der Klausur: {i['klausur']}"))
            merke = TAGTEXT.get(tag, TAGTEXT["G"] if lern == "G" else TAGTEXT["R"])
            if lern == "R":
                rq.append(mc(ids[(i["begriff"], "def")], Q(i["begriff"]), Q(f"Was bedeutet „{i['begriff']}“? [R]"),
                             [Q(x) for x in o], r, loes, merke=merke, level=2, abschnitt="Auswendig [R]: erkennen"))
                if (i["begriff"], "rev") in ids:
                    begriffe = [x["begriff"] for x in g["items"]] + [x["begriff"] for x in alle]
                    o2, r2 = _shuffle(i["begriff"], _pick(begriffe, {i["begriff"]}, 3, key + "rev"), key + "rev")
                    rq.append(mc(ids[(i["begriff"], "rev")], Q(f"Begriff gesucht: {_flat(i['begriff'], 40)}"),
                                 Q(f"Welcher Begriff ist so definiert? „{_flat(i['definition'], 260)}“"), [Q(x) for x in o2], r2, loes,
                                 merke=merke, level=2, abschnitt="Auswendig [R]: erkennen"))
                mk = lu_merk.karten(teil, i["begriff"])
                if not mk:
                    print(f"  Hinweis: kein Merksatz für [R] {teil}|{i['begriff']} (lu_merk.py)")
                    mk = [(i["begriff"], i["definition"], _stichworte(i["definition"], i["begriff"]))]
                nk = len(mk)
                for m, (mt, kurz, sw) in enumerate(mk):
                    lk = [Q(f"**Merksatz:** {kurz}")] + ([Q(f"**Ausführlich:** {i['definition']}")] if m == 0 and _flat(kurz) != _flat(i["definition"]) else []) + loes[1:]
                    e = karte(f"{cid}-k{j}" + ("" if m == 0 else chr(96 + m)), Q(mt),
                              Q(f"Definieren Sie „{mt.strip('„“')}“ – auswendig, mit allen Schlagworten."), lk,
                              stichworte=[Q(x) for x in sw], merke=merke, level=2, abschnitt="Auswendig [R]: selbst formulieren")
                    e["kurz"] = Q(kurz)
                    rk.append(e)
                for e in (rq[-2:] if (i["begriff"], "rev") in ids else rq[-1:]) + rk[-nk:]:
                    e["lern"] = "R"
                continue
            # [G] / [RL]: Fundstelle zuerst
            fs = _fundstelle(i)
            wl = _wortlaut(teil, i, law, art_law)
            loes_g = [Q(f"**Fundstelle:** {fs}")] + wl + [Q(f"**Kurz:** {i['definition']}")] + loes[1:]
            fd = _pick([f for f in fund_teil if _normnr(f) != _normnr(fs)], {fs}, 3, key + "fs")
            o3, r3 = _shuffle(fs, fd, key + "fs")
            gq.append(mc(f"{cid}-f{j}", Q(f"Fundstelle: {i['begriff']}"), Q(f"Wo steht „{i['begriff']}“ im Gesetz?" + (f" [{tag}]" if tag else "")),
                         [_unverlinkt(Q(x)) for x in o3], r3, loes_g, merke=merke, level=1, abschnitt="Im Gesetz [G]: Fundstelle und Inhalt"))
            gq.append(mc(ids[(i["begriff"], "def")], Q(i["begriff"]), Q(f"Was bedeutet „{i['begriff']}“ ungefähr?" + (f" [{tag}]" if tag else "")),
                         [Q(x) for x in o], r, loes_g, merke=merke, level=1, abschnitt="Im Gesetz [G]: Fundstelle und Inhalt"))
            gk.append(karte(f"{cid}-g{j}", Q(i["begriff"]), Q(f"Wo steht „{i['begriff'].strip('„“')}“? Norm so genau wie möglich: Paragraf, Absatz, Satz, Nummer, Gesetz."),
                            loes_g, stichworte=[_unverlinkt(x) for x in _normteile(fs)], merke=merke, level=1,
                            abschnitt="Im Gesetz [G]: Fundstelle aus dem Kopf"))
            gk[-1]["fund"] = _unverlinkt(Q(fs.split(":")[0]))
            for e in gq[-2:] + gk[-1:]:
                e["lern"] = "G"
        ein = rq + rk + gq + gk
        kapitel.append(dict(id=cid, titel=Q(f"{teil} Definitionen: {re.sub(r'^[A-Za-z0-9IVX]+[.)]\s*', '', g['gruppe'])}"), einheiten=ein))

    n_def = len(alle)
    n_r = sum(1 for i in alle if i.get("tag") == "R")
    return dict(id=kid, gebiet=gebiet, reihe=REIHE, titel=titel, untertitel=untertitel, farbe=farbe, icon="schema",
                beschreibung=beschreibung + f" Stand der Vorlage: {DATA.get('stand', '')}; {len(d['schemata'])} Schemata, "
                                           f"{n_def} Definitionen: {n_r} aus der Rechtsprechung [R] zum Auswendiglernen, {n_def - n_r} im Gesetz [G] "
                                           f"mit Fundstellenfrage und amtlichem Wortlaut.",
                kapitel=kapitel)
