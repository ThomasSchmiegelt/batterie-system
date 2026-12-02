#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-011: Fortschreibung pm/regeln/BT-710_fehler.json von S12b auf S12d (Lauf 2).
Aufruf: python3 fehlerliste_c.py <Montage-Ordner S12d> [<Montage-Ordner S12b vorher>]
1. Neu gewichtet nach V-005: P1, P1/Lasche, P1i und P2 = Schwere A; P6 und P3/P5 = Schwere C. Die Fehler-IDs bleiben, die alte Schwere steht in `schwere_vorher`.
   Unverändert bleiben P1/VER-009 (Zweig OFFEN = Routenfehler, keine Kollision), P1/NMC, P1/V-003, P4, P7 (Auslegung/Entscheidung, nicht Teil der V-005-Gewichtung).
2. Status gegen S12d: P1-Paare und P6-Zweige aus ergebnis_LFP.json / p6_p7_LFP.json; weg = `behoben S12d`, noch da = `offen`, neu = `neu S12d`.
3. P1i-Treffer aus p1i_LFP.json als neue Einträge (Schwere A) mit Ursache (Deutung Sonnet, Opus prüft)."""
import json, re, sys, shutil, os
R = "/home/cae/hermes/batterie/"; D = R + sys.argv[1].rstrip("/") + "/"; F = R + "pm/regeln/BT-710_fehler.json"
san = lambda t: re.sub(r"[^0-9A-Za-z]", "_", re.sub(r"_OFFEN", "", t))
if not os.path.exists(R + "pm/regeln/BT-710_fehler_S12b.json"): shutil.copy(F, R + "pm/regeln/BT-710_fehler_S12b.json")   # Sicherung des Standes S12b
d = json.load(open(R + "pm/regeln/BT-710_fehler_S12b.json", encoding="utf-8")); fl = d["fehler"]      # immer vom gesicherten Stand S12b ausgehen (wiederholbar)
erg = json.load(open(D + "ergebnis_LFP.json", encoding="utf-8")); p67 = json.load(open(D + "p6_p7_LFP.json", encoding="utf-8")); p1i = json.load(open(D + "p1i_LFP.json", encoding="utf-8"))
koll = {tuple(sorted(san(x) for x in k[:2])): k[2] for k in erg["kollisionen"]}
p6 = {san(r["name"]): r for r in p67["p6"]}
log = open(D + "lauf.log", encoding="utf-8").read(); offen_z = {int(m.group(1)) for m in re.finditer(r"^OFFEN Zweig (\d) ", log, re.M)}
SCHWERE = {"P1": "A", "P1/Lasche": "A", "P1i": "A", "P2": "A", "P2/Lasche": "A", "P6": "C", "P3": "C", "P5": "C", "P3/P5": "C", "P3/P5/Lasche": "C"}
aend = 0
for f in fl:
    neu_s = SCHWERE.get(f["tor"])
    if neu_s and f["schwere"] != neu_s:
        f.setdefault("schwere_vorher", f["schwere"]); f["schwere"] = neu_s; aend += 1
    if f["status"] == "behoben S12b": continue
    if f["tor"] == "P1" and len(f["teile"]) == 2:
        k = tuple(sorted(san(x) for x in f["teile"]))
        if k in koll: f["status"] = "offen"; f["stand_S12d"] = f"{koll[k]} mm³"
        else: f["status"] = "behoben S12d"; f["stand_S12d"] = "nicht mehr in der Kollisionsliste"
    elif f["tor"] == "P6" and len(f["teile"]) == 1:
        r = p6.get(san(f["teile"][0]))
        if r is None: f["status"] = "behoben S12d"
        elif r["ok"]: f["status"] = "behoben S12d"; f["stand_S12d"] = f"R_min {r['rmin']} mm"
        else: f["status"] = "offen"; f["stand_S12d"] = f"R_min {r['rmin']} mm gegen {r['soll']} mm; " + "; ".join(o[0] for o in r["orte"])
    elif f["tor"] == "P1/VER-009":
        m = re.match(r"HV_Zweig_(\d)", f["teile"][0]); kz = int(m.group(1)) if m else None
        if kz is not None and kz not in offen_z: f["status"] = "behoben S12d"; f["stand_S12d"] = "geroutet (Routenplaner mit Stufen)"
        elif kz is not None: f["status"] = "offen"; f["stand_S12d"] = "weiter OFFEN (siehe lauf.log)"
bekannt = {tuple(sorted(san(x) for x in f["teile"])) for f in fl if f["tor"] == "P1" and len(f["teile"]) == 2}
n = 0
for k, v in koll.items():
    if k in bekannt: continue
    n += 1; fl.append(dict(id=f"F-S12d-K{n:02d}", tor="P1", ort_mm=None, teile=list(k), grund=f"Durchdringung {v} mm³ (neu in S12d)", schwere="A", vorschlag="Weg/Lage prüfen", quelle=D + "ergebnis_LFP.json", status="neu S12d"))
bek6 = {san(f["teile"][0]) for f in fl if f["tor"] == "P6" and len(f["teile"]) == 1}; n = 0
for k, r in p6.items():
    if r["ok"] or k in bek6: continue
    n += 1; fl.append(dict(id=f"F-S12d-B{n:02d}", tor="P6", ort_mm=r["orte"][0][1] if r["orte"] else None, teile=[r["name"]], grund="; ".join(o[0] for o in r["orte"]) + f" (R_min {r['rmin']} mm, soll {r['soll']} mm)", schwere="C", vorschlag="Radius/gerades Stück ist weich (V-005), Zielwert 5 x D bleibt", quelle=D + "p6_p7_LFP.json", status="neu S12d"))
def ursache(nm):
    if "HV40" in nm and nm.startswith("Kabelschuh"): return "Anschlusslage: Kabelschuh am HV40-Stecker sitzt an der Wand"
    if re.search(r"HV250", nm) and nm.startswith("Schiene"): return "Schiene läuft durch die Wand zum HV250-Stecker vor der Wanne (V-003); der Raum zwischen Durchführung und Stecker ist nicht als Ausnahme definiert, Frage an Opus"
    if nm.startswith("Schiene_HV_ein"): return "Schiene tritt oben durch den Deckel, Durchführung deckt nur einen Teil der Höhe"
    if nm.startswith("Lasche_Zweig"): return "Pad der Lasche reicht unter die Innenfläche des Wannenbodens"
    if nm.startswith("HV_Zweig_"): return "Kabel verläuft außerhalb des Innenraums"
    return "ungedeutet"
n = 0
for e in p1i["p1i"]:
    if e["name"] == "TEST_P1I_Leiter": continue
    n += 1; fl.append(dict(id=f"F-S12d-I{n:02d}", tor="P1i", ort_mm=e["ort_mm"], teile=[e["name"]], grund=f"{e['mm3']} mm³ außerhalb des Innenquaders der Wanne; Ursache (Deutung Sonnet): {ursache(e['name'])}", schwere="A", vorschlag="Opus/Autor: Ausnahme Stecker-Raum klären bzw. Teil in die Wanne legen", quelle=D + "p1i_LFP.json", status="neu S12d"))
d["stand"] = "S12d"; d["fehler"] = fl
d["hinweis"] = "KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. Fehlerliste BT-710 Stand S12d (VER-011, V-005: Schwere neu gewichtet, schwere_vorher). Erzeugt von cad/teilmontage/fehlerliste_c.py; Stand S12b gesichert in pm/regeln/BT-710_fehler_S12b.json."
json.dump(d, open(F, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
from collections import Counter
print("FEHLER S12d", len(fl), "Schwere geändert", aend, dict(Counter(f["status"] for f in fl)), dict(Counter(f["schwere"] for f in fl if not f["status"].startswith("behoben"))))
