#!/usr/bin/env python3
# KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-011 Lauf 2: Vergleich S12b, S12c, S12d je Zweig aus den Ergebnisdateien (nur Lesen).
import json, sys, os
B = os.path.dirname(os.path.abspath(__file__)); orte = dict(S12b="ausgabe_s12b_vor", S12c="ausgabe_s12c", S12d=sys.argv[1] if len(sys.argv) > 1 else "ausgabe_s12d")
plan = dict(S12b=None, S12c="ausgabe_s12c_plan", S12d=sys.argv[2] if len(sys.argv) > 2 else "ausgabe_s12d_plan")
KAB = ("HV_Zweig_", "Kabelschuh_HV_Zweig_", "Schrumpfschlauch_HV_Zweig_")
for v, o in orte.items():
    e = json.load(open(f"{B}/{o}/ergebnis_LFP.json")); kol = e["kollisionen"]; pf = f"{B}/{o}/p1i_LFP.json"; p1i = json.load(open(pf))["p1i"] if os.path.exists(pf) else None
    w = json.load(open(f"{B}/{plan[v]}/wege_stufen.json"))["kabel"] if plan[v] else {}
    p6 = {x["name"].split("_")[2]: x for x in json.load(open(f"{B}/{o}/p6_p7_LFP.json"))["p6"] if x["name"].startswith("HV_Zweig_")}
    kk = [k for k in kol if any(k[0].startswith(t) or k[1].startswith(t) for t in KAB)]; kb = [k for k in kol if k[0].startswith("HV_Zweig_") or k[1].startswith("HV_Zweig_")]
    print(f"## {v} ({o}): Paare gesamt {len(kol)}, Paare mit Kabelkoerper {len(kb)}, mit Kabelkoerper/Kabelschuh/Schlauch {len(kk)}, Fehler {len(e['fehler'])}, P1i {None if p1i is None else len(p1i)}")
    for z in ("2", "4", "5", "6"):
        ww = w.get(z, {}); pz = [x for x in (p1i or []) if f"Zweig_{z}_" in x["name"]]
        zk = [k for k in kol if f"HV_Zweig_{z}_" in k[0] + k[1]]
        print(f"  Zweig {z}: geroutet {ww.get('ok', 'n/a')}, Stufe R {ww.get('stufe_R_fak')} x D / gerade {ww.get('stufe_gerade_fak')} x D, z_Ebene {ww.get('kabelebene_z_mm')}, R_min(P6) {p6.get(z, {}).get('rmin')}, Paare {len(zk)} ({round(sum(k[2] for k in zk),1)} mm3), P1i {len(pz)} ({[x['mm3'] for x in pz]})")
