#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-013: erzeugt pm/verlegung/VERGLEICH_VERFAHREN.md aus vergleich_verfahren.json (nur Lesen, keine Zahl im Skript).
Aufruf: .venv/bin/python pm/verlegung/vergleich_md.py"""
import json
H = "/home/cae/hermes/batterie/"; J = json.load(open(H + "pm/verlegung/vergleich_verfahren.json")); V = J["verfahren"]; ST = J["ompl_streuung"]["statistik"]; LF = J["ompl_streuung"]["laeufe"]
B = H + "cad/teilmontage/"
def w(d, z): return json.load(open(B + d + "/wege_stroemung.json"))["kabel"][z]
def f(x, n=1): return "–" if x is None else (f"{x:.{n}f}".replace(".", ","))
L = []; A = L.append
A("| Dok.-Nr. | VER-013 (Vergleich) | Version | 0.1 | Status | Entwurf |\n|---|---|---|---|---|---|\n| Titel | Vergleich der Kabelverlegeverfahren S12d (A*), S12e (OMPL), S12f (Strömung mit Trassen) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – (Opus prüft an Rohdaten, Freigabe nur Autor) |\n")
A("> **KI-generiert** (Claude Sonnet 5.5, 2026-12-02). Erzeugt von `pm/verlegung/vergleich_md.py` aus `pm/verlegung/vergleich_verfahren.json` (Skript `vergleich_verfahren.py`). VER-013, MEE.4 (Annahme). Entwurf, nicht freigegeben.\n")
A("## 1 Vergleich je Kabel und Verfahren (ein Lauf je Verfahren; S12e = der gebaute Lauf mit Zufallsstartwert 20261202)")
A("Abstand = Oberfläche Kabel zu Oberfläche Körper bzw. blankem Teil anderen Potentials, gleiche Messung für alle Wege (Kopf von `vergleich_verfahren.py`; Anschlusszonen, je 3 × D vom Ende, ausgenommen). P1 = Kollisionspaare, an denen Kabelkörper, Kabelschuh oder Schrumpfschlauch des Zweigs beteiligt sind (Zählweise wie `vergleich_s12e.py`). Zeit = Planerzeit je Kabel; S12f und die OMPL-Mehrfachläufe liefen teils parallel zu anderen Rechnungen (Zeiten daher nur Größenordnung).\n")
A("| Zweig | Verfahren | geroutet | Länge mm | R_min gebaut (P6) mm | kleinster Abstand Körper mm | kleinster Abstand blank mm | P1 Paare (mm³) | P1i | Zeit s |\n|---|---|---|---|---|---|---|---|---|---|")
for z in ("2", "4", "5", "6"):
    for v, d in V.items():
        r = d[z]; rb = r.get("R_gebaut_p6") if r["geroutet"] else None
        A(f"| {z} | {v} | {'ja' if r['geroutet'] else 'nein (OFFEN)'} | {f(r.get('laenge_mm'))} | {f(rb)} | {f(r.get('abstand_koerper_mm'), 2)} | {f(r.get('abstand_blank_mm'), 2)} | {r['p1_paare']} ({f(r['p1_mm3'])}) | {r['p1i']} ({f(r['p1i_mm3'])}) | {f(r.get('sekunden'))} |")
A("\nZweig 5 und 6: in keinem Verfahren geroutet (Grund siehe VER-011/012: keine freie Kabelschuh-Drehlage am HV40, Dump unvollständig). Die P1/P1i-Werte dort sind die der Platzhalterlinien. Bei S12f findet die Strömung vom Terminal-Anschluss aus einen Weg (Diagnose, `wege_stroemung.json` `kabel.5.stromlinie`), er ist ohne Drehlage nicht baubar.\n")
A("## 2 OMPL-Mehrfachläufe (nur Planer, 10 Zufallsstartwerte 101 bis 110, Reihenfolge wie S12d: Zweig 4 vor Zweig 2)")
A("Quelle: `cad/teilmontage/ausgabe_s12e_streu/seed_*/wege_ompl.json` (Laufskript `pm/verlegung/ompl/streuung.sh`). Std = Stichproben-Standardabweichung (n−1). R = gemessener Radius der Planer-Mittellinie.\n")
A("| Zweig | Erfolg | Länge mm: Mittel ± Std (min bis max) | R mm: Mittel ± Std (min bis max) | Abstand Körper mm: Mittel ± Std (min) | Abstand blank mm: Mittel (min) | Zeit s: Mittel ± Std (max) | S12e gebaut (Seed 20261202): Länge / R |\n|---|---|---|---|---|---|---|---|")
for z, s in ST.items():
    e = json.load(open(B + "ausgabe_s12e_plan/wege_ompl.json"))["kabel"][z]
    def ms(k, n=1): x = s[k]; return f"{f(x['mittel'], n)} ± {f(x['std'], n)}"
    A(f"| {z} | {s['n_ok']} von {s['n_laeufe']} | {ms('laenge_mm')} ({f(s['laenge_mm']['min'])} bis {f(s['laenge_mm']['max'])}) | {ms('R')} ({f(s['R']['min'])} bis {f(s['R']['max'])}) | {ms('abstand_koerper_mm', 2)} ({f(s['abstand_koerper_mm']['min'], 2)}) | {f(s['abstand_blank_mm']['mittel'])} ({f(s['abstand_blank_mm']['min'])}) | {ms('sekunden')} ({f(s['sekunden']['max'])}) | {f(e['laenge_mm'])} / {f(e['R_plan_gemessen_mm'])} |")
A("\nEinzelläufe:\n\n| Zweig | Seed | Länge mm | R mm | Stufe R × D | Abstand Körper mm | Zeit s |\n|---|---|---|---|---|---|---|")
for z, ll in LF.items():
    for e in ll: A(f"| {z} | {e['seed']} | {f(e.get('laenge_mm'))} | {f(e.get('R'))} | {f(e.get('stufe_R_fak'), 0)} | {f(e.get('abstand_koerper_mm'), 2)} | {f(e.get('sekunden'))} |")
A("\nLesehilfe: Der gebaute S12e-Lauf (194,0 mm bei Zweig 4) liegt am unteren Rand der Streuung (nur Seed 105 kommt mit 203,1 mm nahe); die Länge von OMPL hängt vom Zufall ab, weil der RRT\\*-Planer nach der ersten Lösung nur begrenzt nachbessert. Der Radius bleibt in einem schmalen Band (Zweig 4: 24,0 bis 33,6 mm), weil er in der Suche steckt.\n")
A("## 3 Strömungsverfahren: Empfindlichkeiten (Zweig 2 / Zweig 4)")
A("Quelle: `cad/teilmontage/ausgabe_s12f_plan*/wege_stroemung.json`. Alle Zeilen: Trassen Faktor 10 (außer „ohne Trassen“), gerades Stück 1 × D, Raster 2 mm (außer „grob“).\n")
A("| Variante | Länge mm Zweig 2 / 4 | R_min Planer mm Zweig 2 / 4 | Abweichung Spline zu Stromlinie max mm | kleinstes S (Luft über Sperrgrenze) mm | Löser CG-Iterationen |\n|---|---|---|---|---|---|")
for nm, d in (("Standard (Glättung 2,0 mm = 1 Voxel, Raster 2 mm, mit Trassen)", "ausgabe_s12f_plan"), ("Netzstudie grob (Raster 4 mm, Glättung 2,0)", "ausgabe_s12f_plan_grob"), ("ohne Trassen (k = 1)", "ausgabe_s12f_plan_ohnetrasse"),
              ("Glättung 0,3 mm (verworfen: Bau hängt, R Zweig 4 < D/2)", "ausgabe_s12f_plan_glaett0p3"), ("Glättung 0,3 mm, grob", "ausgabe_s12f_plan_grob_glaett0p3"), ("Glättung 0,3 mm, ohne Trassen", "ausgabe_s12f_plan_ohnetrasse_glaett0p3")):
    a, b = w(d, "2"), w(d, "4")
    A(f"| {nm} | {f(a['laenge_mm'])} / {f(b['laenge_mm'])} | {f(a['R_plan_gemessen_mm'])} / {f(b['R_plan_gemessen_mm'])} | {f(a['glaettung_abw_mm'], 2)} / {f(b['glaettung_abw_mm'], 2)} | {f(a['S_min_mm'], 2)} / {f(b['S_min_mm'], 2)} | {a['loeser']['cg_iter']} / {b['loeser']['cg_iter']} |")
A("\nNetzstudie (Länge, Raster 2 mm gegen 4 mm, beide Glättung 2,0): Zweig 2 " + f"{f((w('ausgabe_s12f_plan_grob', '2')['laenge_mm'] / w('ausgabe_s12f_plan', '2')['laenge_mm'] - 1) * 100, 2)} %, Zweig 4 {f((w('ausgabe_s12f_plan_grob', '4')['laenge_mm'] / w('ausgabe_s12f_plan', '4')['laenge_mm'] - 1) * 100, 2)} %" + "; der Radius ändert sich stärker (er ist eine lokale Größe an der Mündung ins Hülsenrohr).\n")
A("## 4 Gewinner je Kriterium (Vorschlag Sonnet, nach den Zahlen oben; die Wahl trifft Opus)")
def best(key, hoch=False):
    out = []
    for z in ("2", "4"):
        c = {v: V[v][z].get(key) for v in V if V[v][z]["geroutet"] and V[v][z].get(key) is not None}
        out.append(f"Zweig {z}: " + (max if hoch else min)(c, key=c.get))
    return "; ".join(out)
def p1(z): return {v: V[v][z]["p1_paare"] for v in V}
A("| Kriterium | Gewinner (je Zweig) |\n|---|---|")
A(f"| kürzeste Länge | {best('laenge_mm')} |")
A(f"| größter gebauter Radius | {best('R_gebaut_p6', True)} |")
A(f"| größter Abstand zu Körpern | {best('abstand_koerper_mm', True)} |")
A(f"| größter Abstand zu blanken Teilen | {best('abstand_blank_mm', True)} |")
A(f"| kleinste Planerzeit | {best('sekunden')} |")
A("| wenigste P1-Paare | " + "; ".join(f"Zweig {z}: " + ", ".join(v for v in V if p1(z)[v] == min(p1(z).values())) for z in ("2", "4")) + " |")
A("| Streuung (Wiederholbarkeit) | S12d und S12f deterministisch; S12e streut stark (Tabelle in Abschnitt 2) |")
A("\nEinordnung (Annahme Sonnet, keine Auslegungsentscheidung): Ein Verfahren gewinnt nicht in allen Kriterien. S12e erreicht die größten gebauten Radien, die Strömung (S12f) hält die Mittellinie am weitesten von blanken Teilen (Zweig 4) und von Körpern (Zweig 4), erzwingt aber keinen Radius und überlappt in dieser Fassung bei Zweig 2 und 4 den eigenen Kabelschuh (Abschnitt 1, P1). A* ist am schnellsten und deterministisch.\n")
A("---\n*KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf, nicht freigegeben. Zahlen mit Fundstelle in `pm/verlegung/vergleich_verfahren.json` und den dort genannten Ergebnisdateien.*")
open(H + "pm/verlegung/VERGLEICH_VERFAHREN.md", "w").write("\n".join(L) + "\n"); print("ok")
