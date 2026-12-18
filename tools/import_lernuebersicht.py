#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Liest die Lernübersicht „Prüfungsschemata und Definitionen“ der DE-Patentanwaltsprüfung (Markdown, außerhalb des Repos) und
schreibt sie als Daten nach src/knowledge/kurse/lernuebersicht.json. Daraus bauen die Kurse k16 (NS), p08 (TS), p09 (RP2) und d04 (RP1)
ihre Einheiten (src/knowledge/kurse/_lu.py).

Aufbau der Vorlage: je Prüfungsteil ein Abschnitt „## Analyse <Teil> …“ mit
  ### Häufigkeit (Tabelle)                       -> Überblick
  #### Schema n: … / #### Kurzschema … / Mini-Schemata -> Schema, zerlegt an fett gesetzten Gliederungspunkten (**I. …**, **A. …**, **1. …**)
  ### Definitionen, darin #### Gruppen            -> Definitionen (Tabelle „Begriff | Definition | Quelle“ oder Liste „1. **Begriff – [G] Norm**“)
  übrige ####-Abschnitte                          -> Hinweise

Aufruf:  python3 tools/import_lernuebersicht.py [PFAD_ZUR_LERNUEBERSICHT.md]
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT = Path.home() / "Documents/Amtsjahr/Study_repo/DE-Prüfung/Lernübersicht_Prüfungsschemata_und_Definitionen.md"
OUT = ROOT / "src" / "knowledge" / "kurse" / "lernuebersicht.json"
TEILE = {"TS": "TS", "NS": "NS", "RP1": "RP1", "RP2": "RP2"}

BLOCK = re.compile(r"^\*\*(?:[IVX]+|[A-H]|\d+)\.\s")          # **I. …**, **A. …**, **0. …**
FALLEN = re.compile(r"^\*\*Typische Fallen")


def clean(s):
    """Markdown der Vorlage -> Text, wie ihn die App darstellt (nur **fett** und Zeilenumbrüche)."""
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)                     # Links
    s = re.sub(r"(?<![*\w])\*(?!\*)([^*\n]+?)\*(?!\*)", r"\1", s)        # *kursiv*
    s = s.replace("`", "")
    out = []
    for ln in s.split("\n"):
        if re.match(r"^\s*\|?\s*-{3,}", ln) or ln.strip() == "---":
            continue
        m = re.match(r"^(\s*)[-*]\s+(.*)$", ln)
        if m:
            ln = ("   – " if len(m.group(1)) >= 2 else "• ") + m.group(2)
        elif ln.strip().startswith("|"):
            ln = " · ".join(c.strip() for c in ln.strip().strip("|").split("|"))
        else:
            ln = ln.rstrip()
            if re.match(r"^\s{2,}\S", ln) and not re.match(r"^\s*\d+\.", ln):
                ln = "   " + ln.strip()
        out.append(ln)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def strip_bold(s):
    return re.sub(r"\*\*(.+?)\*\*", r"\1", s).strip()


def tag_of(quelle):
    m = re.search(r"\[(G|R|RL)\]", quelle)
    return m.group(1) if m else ""


def sections(lines, level):
    """[(titel, [zeilen])] an Überschriften der Ebene `level` (Anzahl #)."""
    out, cur = [], None
    pre = "#" * level + " "
    for ln in lines:
        if ln.startswith(pre):
            cur = (ln[len(pre):].strip(), [])
            out.append(cur)
        elif cur is not None:
            cur[1].append(ln)
        else:
            out.append(("", [ln])) if not out else out[0][1].append(ln)
    return out


def split_schema(body):
    """Schema-Abschnitt -> Blöcke [{titel, text, punkt}] (punkt=True für Gliederungspunkte I./A./1.)."""
    blocks, cur = [], dict(titel="Überblick und Obersatz", zeilen=[], punkt=False)
    for ln in body:
        if BLOCK.match(ln) or FALLEN.match(ln):
            if any(x.strip() for x in cur["zeilen"]):
                blocks.append(cur)
            m = re.match(r"^\*\*(.+?)\*\*:?\s*(.*)$", ln)
            titel = m.group(1).rstrip(":").strip() if m else strip_bold(ln)
            rest = m.group(2).strip() if m else ""
            cur = dict(titel=titel, zeilen=[rest] if rest else [], punkt=bool(BLOCK.match(ln)))
        else:
            cur["zeilen"].append(ln)
    if any(x.strip() for x in cur["zeilen"]) or cur["punkt"]:
        blocks.append(cur)
    return [dict(titel=b["titel"], text=clean("\n".join(b["zeilen"])), punkt=b["punkt"]) for b in blocks]


def defs_table(body):
    items = []
    rows = [ln for ln in body if ln.strip().startswith("|")]
    for ln in rows[2:]:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        begriff, definition, quelle = cells[0], " | ".join(cells[1:-1]), cells[-1]
        items.append(dict(begriff=strip_bold(begriff), definition=clean(definition), quelle=clean(quelle), tag=tag_of(quelle), klausur=""))
    return items


def defs_list(body):
    """NS-Format: „1. **Begriff – [G] § 3 Abs. 1 MarkenG**“, darunter Definition und „*Klausur:* …“."""
    items, cur = [], None
    for ln in body:
        m = re.match(r"^\d+\.\s+\*\*(.+?)\*\*\s*(.*)$", ln)
        if m:
            kopf = m.group(1)
            parts = re.split(r"\s+[–-]\s+(?=\[)", kopf, maxsplit=1)
            begriff = parts[0].strip()
            quelle = (parts[1] if len(parts) > 1 else "") + (" " + m.group(2) if m.group(2) else "")
            cur = dict(begriff=begriff, quelle=clean(quelle.strip()), zeilen=[], klausur=[])
            items.append(cur)
        elif cur is not None and ln.strip():
            t = ln.strip()
            if re.match(r"^\*Klausur:?\*", t) or t.startswith("*Klausur"):
                cur["klausur"].append(re.sub(r"^\*Klausur:?\*:?\s*", "", t))
            elif cur["klausur"]:
                cur["klausur"].append(t)
            else:
                cur["zeilen"].append(t)
    out = []
    for c in items:
        out.append(dict(begriff=strip_bold(c["begriff"]), definition=clean("\n".join(c["zeilen"])), quelle=c["quelle"],
                        tag=tag_of(c["quelle"]), klausur=clean(" ".join(c["klausur"]))))
    return [d for d in out if d["definition"]]


def parse(md):
    teile = {}
    for titel, body in sections(md.split("\n"), 2):
        m = re.match(r"Analyse\b.*?\b(TS|NS|RP1|RP2)\b", titel)
        if not m:
            continue
        teil = m.group(1)
        d = dict(titel=titel, ueberblick=[], schemata=[], definitionen=[], hinweise=[])
        h3 = sections(body, 3)
        if h3 and h3[0][0] == "" and any(x.strip() for x in h3[0][1]):
            d["ueberblick"].append(dict(titel="Material und Befund", text=clean("\n".join(h3[0][1]))))
        for t3, b3 in h3:
            if not t3:
                continue
            if t3.startswith("Definitionen"):
                for t4, b4 in sections(b3, 4):
                    if not t4:
                        continue
                    if t4.startswith(("Merkhilfe", "Hinweise")):
                        d["hinweise"].append(dict(titel=t4, text=clean("\n".join(b4))))
                        continue
                    items = defs_table(b4) if any(l.strip().startswith("|") for l in b4) else defs_list(b4)
                    if items:
                        d["definitionen"].append(dict(gruppe=t4, items=items))
                continue
            h4 = sections(b3, 4)
            if not any(t for t, _ in h4):
                d["ueberblick"].append(dict(titel=t3, text=clean("\n".join(b3))))
                continue
            for t4, b4 in h4:
                if not t4:
                    if any(x.strip() for x in b4):
                        d["ueberblick"].append(dict(titel=t3, text=clean("\n".join(b4))))
                    continue
                if t4.startswith(("Merkhilfe", "Hinweise")):
                    d["hinweise"].append(dict(titel=t4, text=clean("\n".join(b4))))
                elif re.match(r"(Schema|Kurzschema)\b", t4) or "Mini-Schemata" in t4:
                    d["schemata"].append(dict(titel=t4, bloecke=split_schema(b4)))
                else:
                    d["hinweise"].append(dict(titel=t4, text=clean("\n".join(b4))))
        teile[teil] = d
    return teile


def main():
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    teile = parse(src.read_text(encoding="utf-8"))
    if set(teile) != set(TEILE):
        raise SystemExit(f"Prüfungsteile gefunden: {sorted(teile)} (erwartet: TS, NS, RP1, RP2)")
    stand = re.search(r"Stand:\s*([\d.]+)", src.read_text(encoding="utf-8"))
    OUT.write_text(json.dumps(dict(quelle=src.name, stand=stand.group(1) if stand else "", teile=teile), ensure_ascii=False, indent=1) + "\n",
                   encoding="utf-8")
    for t, d in teile.items():
        n = sum(len(g["items"]) for g in d["definitionen"])
        print(f"{t}: {len(d['schemata'])} Schemata ({sum(len(s['bloecke']) for s in d['schemata'])} Blöcke), {n} Definitionen, "
              f"{len(d['hinweise'])} Hinweise, {len(d['ueberblick'])} Überblick")
    print("->", OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
