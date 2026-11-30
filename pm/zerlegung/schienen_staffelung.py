# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag auftraege/2026-11-30_sonnet_nachbesserung_BT-710.md (Nachtrag Opus), B-BAT-063.
"""Ebenenanalyse der Stromschienen der Schaltbox (Grundlage für das Umrouten). Aufruf:
   source umgebung.sh; PACK_VARIANTE=LFP $FREECAD_APPIMAGE freecadcmd pm/zerlegung/schienen_staffelung.py
Lauf 1 = Stand des CAD (4 Ebenen verfügbar, Rückfall alle auf Ebene 0). Lauf 2 = Analyse mit 7 Ebenen (G5_STAFFELUNG_NMAX=6): welche Ebenen wären nötig.
Ausgabe: pm/zerlegung/BT-710/schienen_staffelung.json. Alles aus den Generatoren (cad/baukasten/teile/verbinder.py), keine neuen Maße."""
import os, sys, json, time
sys.path.insert(0, "/home/cae/hermes/batterie/cad/baukasten")
os.environ.setdefault("PACK_VARIANTE", "LFP")
import kern as K, importlib
for m in ["zelle", "schaltbox", "verbinder"]: importlib.import_module(f"teile.{m}")
from teile import verbinder as vb
SL = json.load(open(f"/home/cae/hermes/batterie/pm/bauteile/stueckliste_{K.VAR}.json", encoding="utf-8"))
def lauf(nmax=None):
    if nmax is None: os.environ.pop("G5_STAFFELUNG_NMAX", None)
    else: os.environ["G5_STAFFELUNG_NMAX"] = str(nmax)
    ctx = K.Ctx()
    for q in SL["positionen"]:
        g = (q.get("geometrie") or {}).get("generator")
        if g and g.split(".")[0] == "zelle": K.REGISTRY[g](ctx, q)
    return ctx, vb._schienen(ctx)
c1, R1 = lauf(); c2, R2 = lauf(6)
st1, st2 = vb._verb(c1)["staffelung"], vb._verb(c2)["staffelung"]
nm = [s["name"] for s in R1]
def paarliste(L): return [[nm[i - 1], nm[j - 1]] for i, j in L]
ueber = []; mind = []
for i in range(len(R1)):
    for j in range(i + 1, len(R1)):
        v = R1[i]["shape"].common(R1[j]["shape"]).Volume
        if v > 1: ueber.append(dict(paar=[nm[i], nm[j]], schnittvolumen_mm3=round(v, 1), verbunden=R1[i]["biegungen"]["verbunden"] == R1[j]["biegungen"]["verbunden"]))
        if R1[i]["biegungen"]["verbunden"] != R1[j]["biegungen"]["verbunden"]:
            mind.append(dict(paar=[nm[i], nm[j]], abstand_mm=round(R1[i]["shape"].distToShape(R1[j]["shape"])[0], 2)))
mind.sort(key=lambda x: x["abstand_mm"])
rest = [dict(schiene=s["name"], radius_innen_mm=s["biegungen"]["R_innen"], grundrisszug_ok=s["biegungen"]["ebene_ok"], nicht_verrundet=s["biegungen"]["ausgelassen"]) for s in R1 if s["biegungen"]["ausgelassen"] or not s["biegungen"]["ebene_ok"]]
out = dict(hinweis="KI-generiert (Claude Sonnet 5.5, schienen_staffelung.py), Entwurf. Grundlage für das Umrouten (B-BAT-063). ENT-215: Annahme Luftstrecke 10 mm, nicht recherchiert.",
           datum=time.strftime("%Y-%m-%d %H:%M"), variante=K.VAR, schienen=nm,
           parameter=dict(luftstrecke_mm=st1["luft_mm"], ebenenabstand_mm=st1["abstand_ebenen_mm"], oberkante_zulaessig_mm=st1["zlim"], quelle="ENT-215, cad/baukasten/annahmen_g5.json A_g6_schienen_luftstrecke_mm"),
           lauf_cad_stand=dict(ebenen_verfuegbar=st1["ebenen"], loesung_gefunden=st1["gefunden"], rueckfall="alle Schienen auf Ebene 0", ebene_je_schiene={nm[k - 1]: v for k, v in st1["level"].items()},
                               paare_mit_konflikt_bei_gleicher_ebene=paarliste(st1["konflikte_ebene0"]), unvermeidbare_paare=[list(p) for p in st1["unvermeidbar"]]),
           lauf_analyse_7_ebenen=dict(ebenen_angesetzt=st2["ebenen"], loesung_gefunden=st2["gefunden"], ebene_je_schiene={nm[k - 1]: v for k, v in st2["level"].items()},
                                      ebenen_noetig=(max(st2["level"].values()) + 1) if st2["gefunden"] else None, unvermeidbare_paare=[list(p) for p in st2["unvermeidbar"]],
                                      hoechste_oberkante_mm=round(max(s["shape"].BoundBox.ZMax for s in R2), 1)),
           ueberlappungen_schiene_schiene=ueber, anzahl_ueberlappungen=len(ueber), kleinster_abstand_unverbundene_schienen=mind[:10],
           schienen_mit_restkanten=rest)
json.dump(out, open("/home/cae/hermes/batterie/pm/zerlegung/BT-710/schienen_staffelung.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("fertig", len(ueber), "Überlappungen,", len(rest), "Schienen mit Restkanten, nötig", out["lauf_analyse_7_ebenen"]["ebenen_noetig"], "Ebenen")
