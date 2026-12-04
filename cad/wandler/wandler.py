# KI-generiert (PI/qwen, 2026-12-03), Entwurf. Hüllmodelle DC/DC (BT-790) + OBC (BT-791).
"""Parametrische HÜLLMODELLE für DC/DC und OBC in FreeCAD (headless).
WICHTIG: Alle Maße sind ANNAHMEN (Kaufteile, kein Typ gewählt, keine Datenblatt-Maße).
Sobald ein Typ gewählt ist, ersetzen die Datenblatt-Maße diese Annahmen.
Aufruf:  $FREECAD_APPIMAGE freecadcmd cad/wandler/wandler.py
Ausgabe: FCStd, STEP, netz_*.json (Mesh), ergebnis_*.json in cad/wandler/entwurf/"""
import os, json
import FreeCAD, Part
from FreeCAD import Vector as V

R = os.environ.get("BATTERIE", "/home/cae/hermes/batterie")
OUT = f"{R}/cad/wandler/entwurf"; os.makedirs(OUT, exist_ok=True)

# ---- ANNAHMEN (Kaufteile, kein Typ; durch Datenblatt ersetzen) ----
DCDC = dict(name="dc_dc", L=160.0, B=130.0, H=55.0, flansch=6.0,
            hv_n=3, hv_d=32.0, nv_n=2, nv_d=20.0, sig_n=1, sig_d=12.0,
            beschreibung="DC/DC (BT-790) 800 V -> 12/48 V, 5 kW, LLC isoliert (ENT-217)")
OBC  = dict(name="obc",   L=250.0, B=200.0, H=80.0, flansch=8.0,
            ac_n=1, ac_d=40.0, hv_n=3, hv_d=32.0, sig_n=1, sig_d=12.0,
            cool_n=2, cool_d=50.0,
            beschreibung="OBC (BT-791) AC 230 V -> 800 V, einphasig, PFC + LLC (ENT-218)")

def sockel(L, B, fl, d=8.0):
    """Montage-Flansch unten + 4 Bohrungen (Ecken)."""
    s = Part.makeBox(L + 20, B + 20, fl, V(-10, -10, -fl))
    for x, y in [(fl + 4, fl + 4), (L - fl - 4, fl + 4), (fl + 4, B - fl - 4), (L - fl - 4, B - fl - 4)]:
        s = s.cut(Part.makeCylinder(d / 2, fl + 2, V(x, y, -1)))
    return s

def konektoren(ax, pos_base, n, d, hoehe, abstand=24.0):
    """n Stecker (Zylinder) nebeneinander auf einer Fläche, Achse entlang ax."""
    aus = []
    for i in range(n):
        p = list(pos_base); p[ax] = i * abstand
        if ax == 0: c = Part.makeCylinder(d / 2, hoehe, V(p[0], p[1], p[2]), V(1, 0, 0))
        elif ax == 1: c = Part.makeCylinder(d / 2, hoehe, V(p[0], p[1], p[2]), V(0, 1, 0))
        else: c = Part.makeCylinder(d / 2, hoehe, V(p[0], p[1], p[2]), V(0, 0, 1))
        aus.append(c)
    return aus

def baue(p):
    L, B, H = p["L"], p["B"], p["H"]
    gehaeuse = Part.makeBox(L, B, H)
    teile = {"Gehaeuse": gehaeuse.fuse(sockel(L, B, p["flansch"]))}
    z_mid = H * 0.5
    # Stecker-Gruppen (alle in +Richtung, z in Reihe)
    def gruppe(key_n, key_d, flaeche):
        n, d = p.get(key_n, 0), p.get(key_d, 20.0)
        if not n: return
        if flaeche == "vorne":    # +x
            base = [L, B / 2 - (n - 1) * 12, z_mid]
            teile[f"{key_n[:2]}_Stecker"] = Part.makeCompound(konektoren(0, base, n, d, 15, 24))
        elif flaeche == "seite":  # +y
            base = [L / 2 - (n - 1) * 12, B, z_mid]
            teile[f"{key_n[:2]}_Stecker"] = Part.makeCompound(konektoren(1, base, n, d, 15, 24))
        elif flaeche == "hinten": # -x (nach innen, dann als Block)
            base = [0, B / 2 - (n - 1) * 12, z_mid]
            teile[f"{key_n[:2]}_Stecker"] = Part.makeCompound(konektoren(0, base, n, d, 12, 24))
        elif flaeche == "oben":   # +z
            base = [L * 0.3 + (n - 1) * 30, B / 2, H]
            teile[f"{key_n[:2]}_Stecker"] = Part.makeCompound(konektoren(2, base, n, d, 12, 60))
    # DC/DC: HV vorne, NV + Signal seite
    if p["name"] == "dc_dc":
        gruppe("hv_n", "hv_d", "vorne"); gruppe("nv_n", "nv_d", "seite"); gruppe("sig_n", "sig_d", "hinten")
    else:  # OBC: AC vorne, HV + Signal seite, Kühlung oben
        gruppe("ac_n", "ac_d", "vorne"); gruppe("hv_n", "hv_d", "seite"); gruppe("sig_n", "sig_d", "hinten"); gruppe("cool_n", "cool_d", "oben")
    return teile

def speichere(p, teile):
    doc = FreeCAD.newDocument(p["name"])
    for n, s in teile.items():
        doc.addObject("Part::Feature", n).Shape = s
    doc.recompute()
    alle = Part.makeCompound(list(teile.values())); bb = alle.BoundBox
    ergebnis = {
        "hinweis": "KI-generiert, ENTWURF, nicht freigegeben. HÜLLMODELL (Maße = ANNAHME, Kaufteil, kein Typ). "
                   "Ersatz durch Datenblatt-Maße bei Typwahl. Erzeugt von cad/wandler/wandler.py",
        "beschreibung": p["beschreibung"], "quelle": "ENT-217/ENT-218, W56; Maße = Annahme",
        "masse_annahme_mm": {"L": p["L"], "B": p["B"], "H": p["H"], "flansch": p["flansch"]},
        "bbox_mm": [round(bb.XLength, 1), round(bb.YLength, 1), round(bb.ZLength, 1)],
        "volumen_L": round(alle.Volume / 1e6, 3),
        "stueck": p.get("hv_n", 0) + p.get("nv_n", 0) + p.get("ac_n", 0) + p.get("sig_n", 0) + p.get("cool_n", 0),
        "gueltig": all(s.isValid() for s in teile.values()),
    }
    json.dump(ergebnis, open(f"{OUT}/ergebnis_{p['name']}.json", "w"), indent=1, ensure_ascii=False)
    doc.saveAs(f"{OUT}/{p['name']}.FCStd")
    Part.export(list(doc.Objects), f"{OUT}/{p['name']}.step")
    netz = {}
    for n, s in teile.items():
        pts, tri = s.tessellate(0.8); netz[n] = {"punkte": [[q.x, q.y, q.z] for q in pts], "dreiecke": [list(t) for t in tri]}
    json.dump(netz, open(f"{OUT}/netz_{p['name']}.json", "w"))
    print("FERTIG", p["name"], "bbox_mm=", ergebnis["bbox_mm"], "V_L=", ergebnis["volumen_L"], "gueltig=", ergebnis["gueltig"])

for p in (DCDC, OBC):
    speichere(p, baue(p))
print("ALLE FERTIG ->", OUT)
