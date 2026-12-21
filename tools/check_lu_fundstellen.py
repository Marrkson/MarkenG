# -*- coding: utf-8 -*-
"""Prüft die Fundstellen der [G]-Definitionen der Lernübersicht (src/knowledge/kurse/lernuebersicht.json) gegen den amtlichen Text.

Deutsche Gesetze: XML von gesetze-im-internet.de (frisch geladen, Zwischenspeicher --cache). GGV und EPÜ: data/ggv.json (EUR-Lex)
und data/epc.json (epo.org). PVÜ, UMV u. a. sind nicht prüfbar und werden als solche ausgewiesen.

Je Definition und zitierter Norm:
  wörtlich      ein Zitat „…“ der Definition steht in der zitierten Vorschrift (Absatz, sonst Paragraph)
  anderer Abs.  das Zitat steht im Paragraphen, aber nicht im zitierten Absatz
  inhaltlich    kein wörtliches Zitat, aber die tragenden Wörter der Definition stehen in der Vorschrift (Anteil >= 0,6)
  prüfen        weder noch; falls das Zitat anderswo im Gesetz steht, wird diese Stelle vorgeschlagen
  fehlt         Paragraph/Artikel oder Absatz gibt es nicht
Ausgabe: Tabelle auf stdout, mit --json zusätzlich maschinenlesbar (für _lu.py: Feld „fundstelle“ mit dem Wortlaut).

  python3 tools/check_lu_fundstellen.py [--cache DIR] [--json data/lu_fundstellen.json]
"""
import argparse
import io
import json
import re
import sys
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = {"PatG": "patg", "ArbnErfG": "arbnerfg", "DesignG": "geschmmg_2004", "MarkenG": "markeng", "BGB": "bgb", "GebrMG": "gebrmg",
        "ZPO": "zpo", "VwZG": "vwzg_2005", "PatKostG": "patkostg", "GG": "gg", "AÜG": "a_g", "UrhG": "urhg", "IntPatÜG": "intpat_bkg"}
DEFAULT = {"TS": "PatG", "NS": "MarkenG", "RP1": "DesignG", "RP2": "ArbnErfG"}
LAWS = sorted(list(SLUG) + ["GGV", "EPÜ", "PVÜ", "UMV", "MarkenRL", "TRIPS"], key=len, reverse=True)
LAWRE = "|".join(re.escape(x) for x in LAWS)


def fold(s):
    s = unicodedata.normalize("NFKC", s).lower().replace("ß", "ss")
    s = re.sub(r"[„“”\"'‚‘’«»]", "", s)
    s = re.sub(r"[^\w§]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def _text(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()


def load_de(law, cache):
    """{enbez: [absatz, …]} – Absätze nach „(n)“; ohne Absatzzählung ein Absatz."""
    cache.mkdir(parents=True, exist_ok=True)
    z = cache / f"{SLUG[law]}.zip"
    if not z.exists():
        z.write_bytes(urllib.request.urlopen(f"https://www.gesetze-im-internet.de/{SLUG[law]}/xml.zip", timeout=60).read())
    with zipfile.ZipFile(z) as zf:
        xml = zf.read(next(n for n in zf.namelist() if n.endswith(".xml")))
    out = {}
    for n in ET.parse(io.BytesIO(xml)).getroot().iter("norm"):
        bez = n.findtext("metadaten/enbez") or ""
        m = re.match(r"(?:§|Art(?:ikel)?\.?)\s*(\d+[a-z]?)", bez)
        if not m:
            continue
        gl = (n.findtext("metadaten/gliederungseinheit/gliederungsbez") or "").strip()
        key = m.group(1)
        if law == "IntPatÜG":  # gegliedert nach Artikeln: Art. II § 5 -> „II§5“
            ga = re.match(r"Art\s+([IVX]+)", gl)
            if not ga:
                continue
            key = f"{ga.group(1)}§{m.group(1)}"
        ps = [_text(p) for p in n.iter("P")]
        if not ps:
            continue
        out[key] = [((re.match(r"\((\d+[a-z]?)\)", p) or [None, None])[1], p) for p in ps]
    return out


def load_json(name):
    d = json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))
    return {a["nr"]: [(x["nr"], x["text"]) for x in a["absaetze"]] for a in d["artikel"]}


def absatz(ps, nr):
    return next((t for n, t in ps if n == nr), None)


CIT = re.compile(r"(§§?|Art\.)\s*(\d+[a-z]?|[IVX]+§\d+[a-z]?)((?:\s*(?:Abs\.|S\.|Nr\.|lit\.|Satz)\s*[\dIVX]+[a-z]?(?:\s*[–-]\s*\d+)?(?:,\s*\d+(?!\s*(?:Abs|ff)))*)*)"
                 r"(?:\s*(?:ff?\.|i\.\s?V\.\s?m\.))?\s*(" + LAWRE + r")?")


def zitate(quelle, teil):
    """[(law, nr, abs)] aus der Quellenangabe; ohne Gesetz gilt das zuletzt genannte, sonst das Hauptgesetz des Teils."""
    out, last = [], None
    q = re.sub(r"\*\*|\[[A-Z]+\]", " ", quelle)
    q = re.sub(r"Art\.\s*([IVX]+)\s*§\s*(\d+[a-z]?)", r"§ \1§\2", q)
    for seg in re.split(r";|(?<!ff)(?<!\bf)(?<!\.m)(?<!\bvgl)\.\s(?=[A-ZÄÖÜ])", q):  # „§§ 741 ff. BGB“ ist kein Satzende
        found = list(CIT.finditer(seg))
        laws = [m.group(4) for m in found]
        for k, m in enumerate(found):
            nach = re.search(r"\b(" + LAWRE + r")\b", seg[m.end():])
            law = m.group(4) or (nach.group(1) if nach else None) or last or (
                "GGV" if m.group(1) == "Art." and teil == "RP1" else "EPÜ" if m.group(1) == "Art." else DEFAULT[teil])
            if m.group(1) == "Art." and law in SLUG and law not in ("GG",):
                law = "GGV" if teil == "RP1" else "EPÜ"
            last = law
            a = re.search(r"Abs\.\s*(\d+)", m.group(3) or "")
            out.append((law, m.group(2), a.group(1) if a else None))
        if re.search(r"\b(a\.\s?F\.)", seg):
            out = [(l, n, a) + () for l, n, a in out]
    return list(dict.fromkeys(out))


STOP = set("""aber alle allen auch auf aus bei beim bzw dass dem den der des die dies diese diesem diesen dieser dieses durch ein eine einem
einen einer eines für gegen ist kann keine mit nach nicht noch nur oder ohne sein sich sind soll sowie über und unter vom von vor wenn werden
wird wie zum zur als auf ihre ihrer seine seiner""".split())


def woerter(s):
    return [w for w in fold(s).split() if len(w) >= 5 and w not in STOP]


def zitate_def(definition):
    return [q for q in re.findall(r"„([^“]{20,})“", definition)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=str(Path.home() / ".cache" / "ipelico-gii"))
    ap.add_argument("--json")
    args = ap.parse_args()
    data = json.loads((ROOT / "src/knowledge/kurse/lernuebersicht.json").read_text(encoding="utf-8"))
    texte = {law: load_de(law, Path(args.cache)) for law in SLUG}
    texte["GGV"] = load_json("ggv.json")
    texte["EPÜ"] = load_json("epc.json")
    rows = []
    for teil, d in data["teile"].items():
        for g in d["definitionen"]:
            for i in g["items"]:
                if i.get("tag") != "G":
                    continue
                cits = zitate(i["quelle"], teil)
                quotes = [fold(q) for q in zitate_def(i["definition"])]
                ws = set(woerter(re.sub(r"\(.*?\)", " ", i["definition"])))
                best = None
                for law, nr, ab in cits:
                    r = dict(teil=teil, begriff=i["begriff"], quelle=i["quelle"], law=law, nr=nr, abs=ab)
                    if law not in texte:
                        r.update(status="nicht prüfbar")
                    elif nr not in texte[law]:
                        r.update(status="fehlt", hinweis=f"{law}: Vorschrift {nr} nicht gefunden")
                    else:
                        ps = texte[law][nr]
                        ap_ = absatz(ps, ab) if ab else None
                        if ab and ap_ is None and len(ps) > 1:
                            r.update(status="fehlt", hinweis=f"{law} {nr}: Absatz {ab} nicht gefunden ({len(ps)} Absätze)")
                        else:
                            ziel = fold(ap_ or " ".join(t for _, t in ps))
                            ganz = fold(" ".join(t for _, t in ps))
                            cover = len([w for w in ws if w[:7] in ganz]) / len(ws) if ws else 0
                            r.update(cover=round(cover, 2), wortlaut=ap_ or " ".join(t for _, t in ps))
                            if quotes and all(q[:60] in ziel for q in quotes):
                                r["status"] = "wörtlich"
                            elif quotes and all(q[:60] in ganz for q in quotes):
                                r["status"] = "anderer Abs."
                                r["hinweis"] = next((f"steht in Abs. {n_}" for n_, p in ps
                                                     if n_ and quotes[0][:60] in fold(p)), "")
                            elif cover >= 0.6 and not quotes or cover >= 0.8:
                                r["status"] = "inhaltlich"
                            else:
                                r["status"] = "prüfen"
                                if quotes:
                                    hit = [(lw, n) for lw, t in texte.items() for n, pp in t.items() if quotes[0][:50] in fold(" ".join(x for _, x in pp))]
                                    if hit:
                                        r["hinweis"] = "Zitat steht in: " + ", ".join(f"{'Art.' if lw in ('GGV', 'EPÜ', 'GG') else '§'} {n} {lw}" for lw, n in hit[:4])
                    order = ["wörtlich", "anderer Abs.", "inhaltlich", "prüfen", "fehlt", "nicht prüfbar"]
                    if best is None or order.index(r["status"]) < order.index(best["status"]):
                        best = r
                    r["_alle"] = True
                    rows.append(r)
                if best:
                    best["best"] = True
                if not cits:
                    rows.append(dict(teil=teil, begriff=i["begriff"], quelle=i["quelle"], status="keine Norm erkannt"))
    for r in rows:
        print(f"{r['teil']:4} {r['status']:14} {r['begriff'][:42]:42} {r.get('law', '')} {r.get('nr', '')}"
              f"{' Abs. ' + r['abs'] if r.get('abs') else ''}  cover={r.get('cover', '')}  {r.get('hinweis', '')}")
    from collections import Counter
    print(Counter(r["status"] for r in rows), file=sys.stderr)
    if args.json:
        Path(args.json).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
