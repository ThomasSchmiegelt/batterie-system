# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017: Vergleich S12g3 (Neuaufbau ausgabe_s12g3_neu, gleiche Zahlen wie ausgabe_s12g3) gegen S13. Liest nur Ergebnisdateien.
import json
A = "cad/teilmontage/ausgabe_s12g3_neu/"; B = "cad/teilmontage/ausgabe_s13/"; out = {}
for k, d in (("S12g3", A), ("S13", B)):
    e = json.load(open(d + "ergebnis_LFP.json")); p = json.load(open(d + "p1i_LFP.json"))["p1i"]
    pos = [x for x in e["kollisionen"] if x[2] > 0]
    out[k] = {"quelle": d, "p1_paare_gesamt": len(e["kollisionen"]), "p1_paare_positiv": len(pos), "p1_paare_beruehrung_minus1": len(e["kollisionen"]) - len(pos), "p1i": len(p), "p1i_mm3": [[x["name"], x["mm3"]] for x in p],
              "fehler_gesamt": len(e["fehler"]), "p6": sum(1 for f in e["fehler"] if f.startswith("P6")), "p7": sum(1 for f in e["fehler"] if f.startswith("P7")),
              "masse_kg": e["masse_kg"], "laenge_mm": e["laenge_mm"], "breite_mm": e["breite_mm"], "hoehe_max_mm": e["hoehe_max_mm"], "teile": e["teile"]}
json.dump(out, open(B + "vergleich_s12g3_s13.json", "w"), indent=1, ensure_ascii=False)
for k in out: print(k, {a: b for a, b in out[k].items() if a not in ("p1i_mm3", "quelle")}, out[k]["p1i_mm3"])

# VER-017 Nachtrag S13b: S13 gegen S13b (mit Dopplerblech unter dem Deckel = Auftrag, und ohne Dopplerblech nur zum Vergleich)
import re
v = {}
for k, d in (("S13", "cad/teilmontage/ausgabe_s13/"), ("S13b_mit_Doppler", "cad/teilmontage/ausgabe_s13b/"), ("S13b_ohne_Doppler", "cad/teilmontage/ausgabe_s13b_ohne_doppler/")):
    e = json.load(open(d + "ergebnis_LFP.json")); p = json.load(open(d + "p1i_LFP.json"))["p1i"]; pos = [x for x in e["kollisionen"] if x[2] > 0]
    luft = re.search(r"LUFT TEIL \w+ (\d+) Verletzungen", open(d + "lauf.log", encoding="utf-8", errors="replace").read())
    geraet = [x for x in e["kollisionen"] if re.search(r"DCDC|OBC|Doppler|Konsole|Einpress|Trasse|Stecker_|Gegenstueck|Stutzen|Schlauchfreigang|Steckfreigang|M6_BT-79|Sechskant_1(5[6-9]|6[0-3])", x[0] + x[1])]
    v[k] = {"quelle": d, "p1_paare_gesamt": len(e["kollisionen"]), "p1_paare_positiv": len(pos), "paare_an_geraeten": len(geraet), "paare_an_geraeten_liste": [[x[0], x[1], x[2]] for x in geraet], "p1i": len(p), "fehler_gesamt": len(e["fehler"]), "p2_verletzungen": int(luft.group(1)) if luft else None, "masse_kg": e["masse_kg"], "hoehe_max_mm": e["hoehe_max_mm"], "teile": e["teile"]}
json.dump(v, open("cad/teilmontage/ausgabe_s13b/vergleich_s13_s13b.json", "w"), indent=1, ensure_ascii=False)
for k in v: print(k, {a: b for a, b in v[k].items() if a not in ("quelle", "paare_an_geraeten_liste")})
