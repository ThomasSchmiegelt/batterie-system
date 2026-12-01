#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. Fortschreibung pm/regeln/BT-710_fehler.json für S12b: erledigte S12-Einträge `status: behoben S12b`, bleibende `status: offen`, neue `status: neu S12b`.
Erzeugt zuerst die S12b-Liste mit cad/baukasten/ausgabe_mess/s12/fehlerliste.py (FL_DIR=s12b) und gleicht per Schlüssel (Tor, Teile ohne _OFFEN) ab."""
import json, os, re, subprocess, sys
R = "/home/cae/hermes/batterie/"; B = R + "cad/baukasten/ausgabe_mess/s12b/"; tmp = B + "fehler_s12b_roh.json"
env = dict(os.environ, FL_DIR="s12b", FL_PREFIX="F-S12b-", FL_OUT=tmp, FL_LUFT="S12b", FL_LASCHEN="1,3")
subprocess.run([sys.executable, R + "cad/baukasten/ausgabe_mess/s12/fehlerliste.py"], env=env, check=True)
neu = json.load(open(tmp, encoding="utf-8"))["fehler"]
def san(t): return re.sub(r"[^0-9A-Za-z]", "_", re.sub(r"_OFFEN", "", t))
def key(f):
    tor = f["tor"].split("/")[0]
    if tor == "P2": return (tor, f["grund"].split(":")[0])
    if tor == "P1" and len(f["teile"]) == 2: return (tor, tuple(sorted(san(x) for x in f["teile"])))
    return (tor, tuple(sorted(san(x) for x in f["teile"][:1])), f["grund"][:40])
alt = json.load(open(R + "pm/regeln/BT-710_fehler.json", encoding="utf-8"))
alt_f = alt["fehler"] if "S12B" not in alt.get("stand", "") else alt["fehler_alt_S12"]
nk = {key(f): f for f in neu}; ak = {key(f) for f in alt_f}
out = []
for f in alt_f:
    g = dict(f); k = key(f)
    if k in nk: g["status"] = "offen"; g["stand_S12b"] = nk[k]["grund"]
    else: g["status"] = "behoben S12b"
    out.append(g)
for f in neu:
    if key(f) not in ak: out.append(dict(f, status="neu S12b"))
# S12b-spezifische Einträge
def add(tor, ort, teile, grund, schwere, vorschlag, quelle): out.append(dict(id=f"F-S12b-L{len([o for o in out if o['id'].startswith('F-S12b-L')]) + 1:02d}", tor=tor, ort_mm=ort, teile=teile, grund=grund, schwere=schwere, vorschlag=vorschlag, quelle=quelle, status="neu S12b"))
LS = json.load(open(B + "lasche_koll.json", encoding="utf-8"))
for t in LS["treffer"]:
    if "mm3" in t: add("P1/Lasche", t["ort_mm"], [t["lasche"], t["mit"]], f"Lasche durchdringt {t['mit']}: {t['mm3']} mm³ (Prüflücke: Lasche und Schiene liegen in derselben Position, montage.py prüft nur zwischen Positionen; geprüft mit lasche_koll.py)", "B", "Laschenführung/Pad ändern (Pad-Kantenlänge, Ebene, Richtung) oder Abgangsrichtung vom Autor", "ausgabe_mess/s12b/lasche_koll.json")
    else: add("P2/Lasche", None, [t["lasche"], t["mit"]], f"Lasche {t['abstand_mm']} mm von blanker Schiene anderen Potentials (Regel >= 10 mm)", "A", "Lasche umlegen", "ausgabe_mess/s12b/lasche_koll.json")
LU = json.load(open(R + "pm/zerlegung/BT-710/entwicklung/luftstrecke3d_S12b.json", encoding="utf-8"))
for k_ in LU["potential_konflikte"]: add("P2/Lasche", None, k_["paar"], f"Teile verschiedener Potentiale berühren sich im Modell (Kurzschluss): {k_['potentiale']}; Lasche Zweig 1 (plus) am Vorladeschütz liegt am Kabelschuh Zweig 2 (zwischen)", "A", "Abstand zwischen Pad und Kabelschuh herstellen (Pad 24 x 24 mm zu groß neben dem Nachbarbolzen) oder Padkante klären; Entscheidung Autor", "entwicklung/luftstrecke3d_S12b.json")
add("P4/Lasche", None, ["Lasche_Zweig_1", "Lasche_Zweig_3"], "Biegeradien der Laschen (ENT-212: 4,5 mm, sonst 3 mm) und Schrumpfschlauch nicht modelliert: scharfe Knicke, Pad als Quadrat 24 x 24 mm breiter als der Streifen (Annahme)", "C", "Schienengenerator um Streifenbreite/-dicke je Schiene erweitern oder Laschen mit Verrundung nachrüsten; Pad-Maß beim Autor klären", "verbinder._laschen, A_g7_lasche_*")
add("P4/Lasche", None, ["pm/zerlegung/fertigbarkeit.py"], "Fertigbarkeit P4 misst die Laschen nicht: fertigbarkeit.py bewertet nur ctx.verb['schienen'] (Teile '440.2/Schiene_'); Laschen stehen in ctx.verb['laschen']. Zählung A7/B7/C12 unverändert gegen S12", "B", "fertigbarkeit.py um Laschen erweitern (Biegeradius, Dicke, Lochrand)", "pm/zerlegung/BT-710/fertigbarkeit.json")
add("P1/Lasche", None, ["HV_Zweig_5"], "Zweig 5 (HV40.plus > Schmelzsicherung.b, 378 mm Bolzenabstand, Routenplaner: 3 Paarungen ohne Weg) erfüllt Kriterium (a), wurde aber nicht zur Lasche: nicht kurz, Zug über das ganze Gehäuse", "B", "Rückfrage Opus: auch Lasche? (Code kann waagerechten HV40-Bolzen)", "TORE_S12b.md")
json.dump(dict(hinweis="KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. Fehlerliste BT-710 Stand S12b (BAT-DOC-30 §6). status: offen / behoben S12b / neu S12b. Erzeugt von cad/baukasten/ausgabe_mess/s12b/fehlerliste_b.py.", stand="S12b", fehler=out, fehler_alt_S12=alt_f), open(R + "pm/regeln/BT-710_fehler.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
from collections import Counter
print("FEHLER S12b", len(out), dict(Counter(f["status"] for f in out)), dict(Counter(f["schwere"] for f in out if f["status"] != "behoben S12b")))
