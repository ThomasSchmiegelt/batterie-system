# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017: Abstaende der Wandler-Teile im gebauten Pack S13 (nur Messung, keine Auslegung) und HV40-Pruefung (Huelse gegen Wanne).
# Aufruf: FCSTD=<pack.FCStd> AUS=<json> $FREECAD_APPIMAGE freecadcmd cad/teilmontage/platz_s13.py
import os, json, FreeCAD
doc = FreeCAD.openDocument(os.environ["FCSTD"]); ALL = []
ZIEL = ("Schaltbox_Wanne", "HV_Plus", "HV_Minus")      # Rechenzeit: Abstand nur zu Schaltbox-Wanne und HV-Leitungen BT-430 (Kuehlkreis: Schlauchfreigang im P1)
for o in doc.Objects:
    if hasattr(o, "Shape") and not o.Shape.isNull() and o.Shape.Solids and (o.Label in ZIEL or o.Label.startswith(("DCDC_", "OBC_", "Konsole_", "Stutzen_", "Schlauchfreigang_", "Steckfreigang_", "Stecker_", "Gegenstueck_", "Freiraum_"))): ALL.append((o.Label, o.Shape))
W = lambda l: l.startswith(("DCDC_", "OBC_", "Konsole_", "Stutzen_", "Schlauchfreigang_", "Steckfreigang_", "Stecker_", "Gegenstueck_", "Freiraum_")) or "_M6_BT-79" in l
HVN = ("HV_Plus", "HV_Minus", "Kabelschuh_Plus_Box", "Kabelschuh_Minus_Box", "Schiene_HV_ein", "Wanddurchfuehrung")
res = {"geraete": {}, "hv40": {}}
for kurz, namen in (("DCDC", ("DCDC_Geraet", "Konsole_DCDC")), ("OBC", ("OBC_Geraet", "Konsole_OBC"))):
    sh = [s for l, s in ALL if l in namen]
    bb = [s.BoundBox for l, s in ALL if l == f"{kurz}_Geraet"][0]
    d = {"huellquader_mm": [round(v, 2) for v in (bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax)]}
    for key, filt in (("min_abstand_hv_bt430_mm", lambda l: l in ("HV_Plus", "HV_Minus")), ("abstand_schaltbox_wanne_mm", lambda l: l == "Schaltbox_Wanne")):
        best = (1e9, None)
        for l, s in ALL:
            if W(l) or not filt(l): continue
            gb = s.BoundBox
            gap = max(bb.XMin - gb.XMax, gb.XMin - bb.XMax, bb.YMin - gb.YMax, gb.YMin - bb.YMax, bb.ZMin - gb.ZMax, gb.ZMin - bb.ZMax)
            if gap > min(best[0], 150.0): continue      # nur Teile in 150 mm Umgebung (Rechenzeit)
            dd = min(g.distToShape(s)[0] for g in sh)
            if dd < best[0]: best = (dd, l)
        d[key] = [round(best[0], 2), best[1]]
    res["geraete"][kurz] = d
# HV40: Huelsen (Kabelschuh B am HV40) gegen Wanneninnenflaeche x = Innenmass aus p1i
innen = json.load(open(os.path.join(os.path.dirname(os.environ["FCSTD"]), "p1i_LFP.json")))["innen_mm"]
res["hv40"]["wanne_innen_x0_mm"] = innen[0]
for l, s in ALL:
    if l.startswith("Kabelschuh_HV_Zweig_") and l.endswith("_B_HV40") or ("HV40" in l and l.startswith("Kabelschuh_HV_Zweig") and "_HV40_" in l and l.endswith("HV40")):
        res["hv40"][l] = {"xmin_mm": round(s.BoundBox.XMin, 2), "abstand_zur_innenflaeche_mm": round(s.BoundBox.XMin - innen[0], 2)}
for l, s in ALL:
    if l in ("HV40", "NV", "HV250"): res["hv40"]["stecker_" + l] = [round(v, 2) for v in (s.BoundBox.XMin, s.BoundBox.YMin, s.BoundBox.ZMin, s.BoundBox.XMax, s.BoundBox.YMax, s.BoundBox.ZMax)]
json.dump(res, open(os.environ["AUS"], "w"), indent=1, ensure_ascii=False); print("PLATZ geschrieben", os.environ["AUS"])
