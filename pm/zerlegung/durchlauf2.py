# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag auftraege/2026-11-30_sonnet_zerlegung_BT-710_d2.md.
"""Durchlauf 2: Verbindungsknoten aus beruehrungen.json, Normteile unter ihre Verbindung. Aufruf: python3 pm/zerlegung/durchlauf2.py pm/zerlegung/BT-710
Einmalig auf baum.json Stand Durchlauf 1. Kein Maß erfunden: Schraubengrößen bleiben "D3"."""
import sys, json
from pathlib import Path
d = Path(sys.argv[1])
Bm = json.load(open(d/"baum.json", encoding="utf-8")); B = json.load(open(d/"beruehrungen.json", encoding="utf-8"))
T = json.load(open(d/"teile.json", encoding="utf-8"))
kn = {k["id"]: k for k in Bm["knoten"]}
# 1 Entscheidungen R1/R2/R4
kn["580.1/Dichtung_Schaltbox/1"].update(art="einzelteil", fertigung="Annahme: Formdichtung EPDM (R1, Opus)", hinweis="R1 entschieden: einzelteil")
for i in kn:
    if i.startswith("590.2/Kabelschuh"):
        kn[i].update(art="normteil", norm="DIN 46235 (Annahme, Maß in D3 prüfen)", hinweis="R2 entschieden: normteil (Opus)")
        kn[i].pop("typ", None)
for i in ("300.4/Shunt/1", "300.5/Isolationswaechter/1"):
    kn[i]["typ"] = "Annahme"; kn[i]["hinweis"] = "R4 entschieden: kaufteil, Typ Annahme, Masse aus CAD"
def nm(i): return i.split("/")[1]
def istelem(i): return kn[i]["art"] == "normteil" and not nm(i).startswith("Kabelschuh")
P = B["paare"]
nach = {}
for n, p in enumerate(P):
    a, b = p["paar"]; nach.setdefault(a, []).append((n, b)); nach.setdefault(b, []).append((n, a))
# 2 Cluster der Verbindungselemente (Schrauben/Muttern); Element-Element-Paare (deckungsgleiche Muttern) verbinden
elems = [i for i in kn if istelem(i)]
par = {e: e for e in elems}
def f(x):
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
for p in P:
    a, b = p["paar"]
    if a in par and b in par: par[f(a)] = f(b)
cl = {}
for e in elems: cl.setdefault(f(e), []).append(e)
verb = []; used_pairs = set(); begr = []
def grund(a, b, g, typ="anlage"): begr.append(dict(paar=[a, b], grund=g, typ=typ))
def mk(vid, name, art, eltern, verbindet, kinder, pairs, fehler=False, bem=None):
    v = dict(id=vid, name=name, art="verbindung", eltern=eltern, menge=1, einheit="Stk", werkstoff=None, norm=None, groesse=None, masse_kg=None,
             beleg="cad:beruehrung:" + ",".join(str(x) for x in sorted(pairs)),
             verbindung=dict(art=art, loesbar=art not in ("aufschrumpfen", "loeten", "schweissen", "kleben"), verbindet=verbindet))
    if bem: v["hinweis"] = bem
    verb.append(v)
    for k in kinder: kn[k]["eltern"] = vid
    used_pairs.update(pairs)
nr = 0
for root, es in sorted(cl.items(), key=lambda x: x[1][0]):
    pairs = set(); partner = set()
    for e in es:
        for n, o in nach.get(e, []):
            pairs.add(n)
            if o not in es: partner.add(o)
    partner = sorted(partner)
    e0 = nm(es[0]); typ = e0.split("_")[0]
    wanne = "700.1/Schaltbox_Wanne/1"; deckel = "700.1b/Schaltbox_Deckel/1"
    if wanne in partner or deckel in partner: eltern = "G1"
    elif any("Schiene" in x for x in partner): eltern = "G2"
    else:
        gr = [kn[x]["eltern"] for x in partner if kn[x]["eltern"] != "G1" and "Schiene" not in x]
        eltern = gr[0] if gr else kn[partner[0]]["eltern"]
        if typ == "Linsenkopf": eltern = "G4"
    nr += 1
    bem = None
    if len(es) > 1: bem = f"{len(es)} Muttern deckungsgleich am selben Bolzen: Modellfehler B-BAT-061 (doppelt erzeugt)"
    if len(partner) == 1 and kn[partner[0]]["art"] == "kaufteil" and typ == "Linsenkopf":
        bem = "Schrauben berühren nur das Gerät, kein Gegenstück (Gehäusewand) im CAD: Rückfrage R6"
    mk(f"V{nr:02d}", f"Schraubverbindung {typ} {'/'.join(nm(x).split('_')[1] for x in es)}", "schrauben", eltern, partner, es, pairs, bem=bem)
# Kabelschuhe: nur Anlage (kein Verbindungselement im CAD) -> Begründung; Dichtung zwischen Deckel/Wanne: klemmen
dicht = "580.1/Dichtung_Schaltbox/1"; wanne = "700.1/Schaltbox_Wanne/1"; deckel = "700.1b/Schaltbox_Deckel/1"
dp = {n for n, p in enumerate(P) if dicht in p["paar"]}
nr += 1; mk(f"V{nr:02d}", "Dichtung geklemmt (Deckel/Wanne)", "klemmen", "G1", [dicht, deckel, wanne], [], dp, bem="Anpressung durch die Deckelschrauben V01..; Dichtung ist selbst Einzelteil")
# Schrumpfschlauch: je Schlauch eine Verbindung aufschrumpfen
for sid in [i for i in kn if "Schrumpfschlauch" in i]:
    eig = "Schiene_" + nm(sid)[len("Schrumpfschlauch_"):]
    partner = sorted({o for n, o in nach[sid] if nm(o) == eig})
    pr = {n for n, o in nach[sid] if nm(o) == eig}
    for n, o in nach[sid]:
        if "Schiene" in o and nm(o) != eig: grund(sid, o, "Modellfehler B-BAT-061: Schlauch berührt fremde Schiene wegen Schienen-Durchdringung", "modellfehler")
    nr += 1; mk(f"V{nr:02d}", "Schrumpfschlauch auf " + nm(sid).replace("Schrumpfschlauch_", ""), "aufschrumpfen", "G2", partner, [sid], pr)
# 3 Begründungen: Modellfehler (alle Durchdringungen von Schiene/Schiene, Mutter/Mutter, Schrumpf/Schrumpf), Anlage
bem = {}
for n, p in enumerate(P):
    a, b = p["paar"]
    if p["art"] == "durchdringung":
        if "Schiene" in a and "Schiene" in b: g = "Modellfehler B-BAT-061: Schiene/Schiene durchdringen sich"
        elif istelem(a) and istelem(b): g = "Modellfehler B-BAT-061: deckungsgleiche Muttern"
        elif "Schrumpf" in a and "Schrumpf" in b: g = "Modellfehler B-BAT-061: Schrumpfschlauch/Schrumpfschlauch durchdringen sich"
        else: g = None
        if g: grund(a, b, g, "modellfehler")
        else: bem.setdefault("unerledigt", []).append(n)
covered = set()
for v in verb:
    s = set(v["verbindung"]["verbindet"]) | {k["id"] for k in kn.values() if k["eltern"] == v["id"]}
    for p in P:
        if set(p["paar"]) <= s: covered.add(frozenset(p["paar"]))
for b in begr: covered.add(frozenset(b["paar"]))
for p in P:
    if frozenset(p["paar"]) in covered: continue
    a, b = p["paar"]; ab = {nm(a), nm(b)}
    if "Schaltbox_Wanne" in ab and any("Schiene" in x for x in ab):
        grund(a, b, "Anlage: Schiene liegt an der Wanne an, kein Befestigungselement; Halt über Klemmstellen am Gerät. Isolation/Abstand zur Wanne offen: Rückfrage R7")
    elif "Schaltbox_Wanne" in ab:
        grund(a, b, "Anlage: Gerät/Platine liegt auf der Wanne auf, im CAD berührt keine Schraube beide Teile (Befestigung nicht modelliert): Rückfrage R5")
    elif any("Kabelschuh" in x for x in ab):
        grund(a, b, "Anlage: Kabelschuh liegt an der Schiene an; Klemmung (Bolzen/Mutter) und Kabel im CAD nicht modelliert: Rückfrage R8")
    elif "Schaltbox_Druckausgleich_Kappe" in ab:
        grund(a, b, "Anlage: Druckausgleichskappe liegt im Deckel an, Halterung (Einpressen/Gewinde) im CAD nicht modelliert: Rückfrage R5")
    elif "Schiene" in a and "Schiene" in b:
        grund(a, b, "Anlage: Schiene/Schiene berühren sich ohne Durchdringung auf gleicher Ebene; Höhenstaffelung offen, B-BAT-063 (Nachbesserung 2026-11-30)")
    elif any("Schiene" in x or "Schrumpfschlauch" in x for x in ab):
        grund(a, b, "Anlage: Schiene/Schlauch liegt auf dem Gerät auf (Leitungsebene = Oberkante des höchsten Geräts); Isolation/Abstand offen: Rückfrage R7")
    else: bem.setdefault("unerledigt", []).append((a, b))
    covered.add(frozenset(p["paar"]))
print("unerledigt:", bem.get("unerledigt"))
Bm["knoten"] = list(kn.values()) + verb
Bm["begruendungen_anlage"] = begr
Bm["hinweis"] = "KI-generiert (Claude Sonnet 5.5, durchlauf2.py), Entwurf. Durchlauf 2: Verbindungen"
Bm["knoten_zahl"] = len(Bm["knoten"]); Bm["knoten"] = Bm["knoten"]
Bm["knoten_zahl"] = len(Bm["knoten"])
json.dump(Bm, open(d/"baum.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# schwebende Teile
beruehrt = {x for p in P for x in p["paar"]}
schweb = [t["id"] for t in T["teile"] if t["id"] not in beruehrt]
Z = json.load(open(d/"zustand.json", encoding="utf-8"))
Z["ohne_beruehrung"] = schweb
Z["durchlauf"] = 2
nd3 = [k["id"] for k in Bm["knoten"] if k["art"] == "normteil" and (k.get("norm") == "D3" or "D3" in (k.get("norm") or ""))]
Z["offen"] = ["D3", "D4"]
Z["offen_detail"] = {"D3": f"{len(nd3)} Normteile: Größe/Länge/Norm aus CAD-Maßen prüfen", "D4": "BMS-Platine 300.1 (134 Bauelemente)"}
json.dump(Z, open(d/"zustand.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
import collections
print(collections.Counter((v["verbindung"]["art"], v["verbindung"]["loesbar"]) for v in verb), len(verb), "Begr.", collections.Counter(b["typ"] for b in begr), "schwebend", schweb)
