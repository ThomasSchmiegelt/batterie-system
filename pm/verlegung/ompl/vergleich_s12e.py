#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-012: Vergleich S12d gegen S12e je Zweig aus den Ergebnisdateien (nur Lesen).
Aufruf: .venv/bin/python vergleich_s12e.py > vergleich_s12e.txt"""
import json, re
B = "/home/cae/hermes/batterie/cad/teilmontage/"
orte = dict(S12d=("ausgabe_s12d", "ausgabe_s12d_plan/wege_stufen.json"), S12e=("ausgabe_s12e", "ausgabe_s12e_plan/wege_ompl.json"))
KAB = ("HV_Zweig_", "Kabelschuh_HV_Zweig_", "Schrumpfschlauch_HV_Zweig_")
for v, (o, wf) in orte.items():
    e = json.load(open(f"{B}{o}/ergebnis_LFP.json")); kol = e["kollisionen"]; p1i = json.load(open(f"{B}{o}/p1i_LFP.json"))["p1i"]
    w = json.load(open(B + wf))["kabel"]; p6 = {x["name"].split("_")[2]: x for x in json.load(open(f"{B}{o}/p6_p7_LFP.json"))["p6"] if x["name"].startswith("HV_Zweig_")}
    kb = [k for k in kol if k[0].startswith("HV_Zweig_") or k[1].startswith("HV_Zweig_")]; kk = [k for k in kol if any(k[0].startswith(t) or k[1].startswith(t) for t in KAB)]
    print(f"## {v} ({o}): Paare gesamt {len(kol)}, mit Kabelkoerper {len(kb)}, mit Kabelkoerper/Kabelschuh/Schlauch {len(kk)}, P1i {len(p1i)}, Fehler {len(e['fehler'])}")
    for z in ("2", "4", "5", "6"):
        ww = w.get(z, {}); pz = [x for x in p1i if f"Zweig_{z}_" in x["name"]]; zk = [k for k in kol if f"HV_Zweig_{z}_" in k[0] + k[1]]
        print(f"  Zweig {z}: geroutet {ww.get('ok')}, Stufe R {ww.get('stufe_R_fak')} x D, Laenge_Planer {ww.get('laenge_mm')}, R_Planer {ww.get('R_plan_gemessen_mm')}, R_gebaut(P6) {p6.get(z, {}).get('rmin')}, P6 ok {p6.get(z, {}).get('ok')}, Paare {len(zk)} ({round(sum(k[2] for k in zk), 1)} mm3), P1i {len(pz)} ({[x['mm3'] for x in pz]}), Planerzeit {ww.get('sekunden')} s")
