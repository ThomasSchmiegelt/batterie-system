# KI-generiert (Claude Sonnet 5.5, 2026-12-04), Entwurf. VER-017: Huellquader der Teile fuer die Lesehilfe-Grafik und HV40-Huelsenabstand (Kabelschuh B am HV40 gegen Wanneninnenflaeche x). Nur Messung.
import os, json, FreeCAD
doc = FreeCAD.openDocument(os.environ["FCSTD"]); out = {"teile": {}, "hv40_huelse": {}}
innen = json.load(open(os.path.join(os.path.dirname(os.environ["FCSTD"]), "p1i_LFP.json")))["innen_mm"]; out["wanne_innen_mm"] = innen
for o in doc.Objects:
    if not hasattr(o, "Shape") or o.Shape.isNull() or not o.Shape.Solids: continue
    l = o.Label; b = o.Shape.BoundBox; r = [round(v, 2) for v in (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)]
    if l in ("Schaltbox_Wanne", "HV250", "HV40", "NV", "Deckel") or l.startswith(("DCDC_", "OBC_", "Konsole_", "Freiraum_", "Steckfreigang_", "Gegenstueck_", "Stecker_", "Stutzen_", "Schlauchfreigang_")):
        out["teile"][l] = r
    if l.startswith("Kabelschuh_HV_Zweig_") and l.endswith("_B_HV40"):
        out["hv40_huelse"][l] = {"bbox": r, "xmin_minus_innen_x_mm": round(b.XMin - innen[0], 2), "xmax_minus_innen_x_mm": round(b.XMax - innen[0], 2)}
json.dump(out, open(os.environ["AUS"], "w"), indent=1, ensure_ascii=False); print("BBOX geschrieben")
