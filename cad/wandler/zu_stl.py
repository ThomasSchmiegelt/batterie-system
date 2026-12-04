# KI-generiert (PI/qwen, 2026-12-03). Wandelt netz_*.json (FreeCAD-Mesh) in ASCII-STL um, je Teil eine Datei.
"""Für sketch-to-prompt: cad/wandler/sketch/{dc_dc,obc}/<teil>.stl. Reine Python-Standardbibliothek."""
import json, os, struct
R = os.path.dirname(os.path.abspath(__file__))
ENT = R + "/entwurf"; SK = R + "/sketch"
NORM = {"Gehaeuse": "gehaeuse", "hv_Stecker": "hv", "nv_Stecker": "nv",
        "ac_Stecker": "ac", "sig_Stecker": "signal", "cool_Stecker": "kuehlung"}

def ascii_stl(punkte, dreiecke):
    out = ["solid teil", "  facet normal 0 0 0", "    outer loop"]
    for a, b, c in dreiecke:
        for idx in (a, b, c):
            out.append("      vertex %.4f %.4f %.4f" % tuple(punkte[idx]))
        out += ["    endloop", "  endfacet"]
    out.append("endsolid teil")
    return "\n".join(out) + "\n"

for name in ("dc_dc", "obc"):
    netz = json.load(open(f"{ENT}/netz_{name}.json"))
    d = f"{SK}/{name}"; os.makedirs(d, exist_ok=True)
    for teil, m in netz.items():
        with open(f"{d}/{NORM.get(teil, teil)}.stl", "w") as f:
            f.write(ascii_stl(m["punkte"], m["dreiecke"]))
    print(name, "->", sorted(os.listdir(d)))
print("FERTIG ->", SK)
