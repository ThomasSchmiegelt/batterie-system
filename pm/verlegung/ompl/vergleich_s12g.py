#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-015: Vergleich S12e gegen S12g je Zweig aus den Ergebnisdateien (nur Lesen).
Aufruf: .venv/bin/python vergleich_s12g.py > vergleich_s12g.txt"""
import json
B = "/home/cae/hermes/batterie/cad/teilmontage/"
orte = dict(S12e=("ausgabe_s12e", "ausgabe_s12e_plan/wege_ompl.json"), S12g=("ausgabe_s12g", "ausgabe_s12g_plan/wege_ompl.json"), S12g2=("ausgabe_s12g2", "ausgabe_s12g2_plan/wege_ompl.json"), S12g3=("ausgabe_s12g3", "ausgabe_s12g3_plan/wege_ompl.json"))
KAB = ("HV_Zweig_", "Kabelschuh_HV_Zweig_", "Schrumpfschlauch_HV_Zweig_", "Lasche_Zweig_")
for v, (o, wf) in orte.items():
    e = json.load(open(f"{B}{o}/ergebnis_LFP.json")); kol = e["kollisionen"]; p1i = json.load(open(f"{B}{o}/p1i_LFP.json"))["p1i"]
    w = json.load(open(B + wf))["kabel"]; p6 = {x["name"].split("_")[2]: x for x in json.load(open(f"{B}{o}/p6_p7_LFP.json"))["p6"] if x["name"].startswith("HV_Zweig_")}
    kb = [k for k in kol if k[0].startswith("HV_Zweig_") or k[1].startswith("HV_Zweig_")]; kk = [k for k in kol if any(k[0].startswith(t) or k[1].startswith(t) for t in KAB)]
    print(f"## {v} ({o}): Paare gesamt {len(kol)}, mit Kabelkoerper {len(kb)}, mit Kabelkoerper/Kabelschuh/Schlauch/Lasche {len(kk)}, P1i {len(p1i)} ({round(sum(x['mm3'] for x in p1i), 1)} mm3), Fehler {len(e['fehler'])}")
    for z in ("1", "2", "3", "4", "5", "6"):
        ww = w.get(z, {}); pz = [x for x in p1i if f"Zweig_{z}_" in x["name"]]; zk = [k for k in kol if f"Zweig_{z}_" in k[0] + k[1]]
        print(f"  Zweig {z}: geroutet {ww.get('ok')}, Stufe R {ww.get('stufe_R_fak')} x D, Laenge_Planer {ww.get('laenge_mm')}, R_Planer {ww.get('R_plan_gemessen_mm')}, R_gebaut(P6) {p6.get(z, {}).get('rmin')}, P6 ok {p6.get(z, {}).get('ok')}, Paare {len(zk)} ({round(sum(k[2] for k in zk), 1)} mm3), P1i {len(pz)} ({[x['mm3'] for x in pz]}), Planerzeit {ww.get('sekunden')} s, Seed {ww.get('seed')}")
    print("  P1i-Liste:", [(x["name"][:46], x["mm3"]) for x in p1i])
    print("  Kollisionspaare:", [(k[0][:40], k[1][:40], k[2]) for k in kol])
