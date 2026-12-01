"""STL-Export nach Potential und Kollisionen für die Vergleichsbilder (Opus 2026-12-01).
Env: FCSTD, ERG (ergebnis_LFP.json mit 'kollisionen'), ZIEL. Gruppen: wanne, geraete, plus, minus, zwischen, koll (Schnittkörper der Kollisionspaare).
KI-generiert (Claude Sonnet 5.5, 2026-12-01). Entwurf."""
import os, re, json, FreeCAD, Mesh, MeshPart
doc = FreeCAD.openDocument(os.environ["FCSTD"]); ziel = os.environ["ZIEL"]; os.makedirs(ziel, exist_ok=True)
pz = {k["nr"]: k["potential"] for k in json.load(open("pm/zerlegung/BT-710/umordnung/anordnung_S10.json"))["kabel"]}
erg = json.load(open(os.environ["ERG"]))
muster = re.compile(r"Wanne|Schaltbox|Schuetz|Pyro|Shunt|Schmelz|Vorlade|BMS|HV250|HV40|Schiene|Kabel|Abgriff|durchfuehrung|Durchfuehrung|Schrumpf|Linsenkopf|Mutter|Scheibe|Bolzen|HV_|NV|Isolation|Gassensor")
def pot(n):
    m = re.search(r"Zweig_(\d)", n)
    if m: return pz.get(int(m.group(1)), "zwischen")
    if re.match(r"(Schiene_|HV_Plus|HV_Minus|Abgriffbolzen_|Scheibe_|Kabelschuh_HV)", n):
        return "minus" if "minus" in n.lower() else ("plus" if "plus" in n.lower() else "zwischen")
    return None
G = {}; shp = {}
for o in doc.Objects:
    if not hasattr(o, "Shape") or o.Shape.isNull() or not o.Shape.Solids or not muster.search(o.Label) or o.Label.startswith("Wannenboden"): continue
    shp[re.sub(r'[^0-9A-Za-z_]', '_', o.Label)] = o.Shape
    g = "wanne" if o.Label.startswith("Schaltbox_Wanne") else (pot(o.Label) or "geraete")
    G.setdefault(g, []).append(o.Shape)
koll = []
san = lambda x: re.sub(r'[^0-9A-Za-z_]', '_', x)
for a, b, v in erg["kollisionen"]:
    a, b = san(a), san(b)
    if a in shp and b in shp:
        try: c = shp[a].common(shp[b])
        except Exception: continue
        if c.Volume > 0.5: koll.append(c)
G["koll"] = koll
for g, ss in G.items():
    m = Mesh.Mesh()
    for s in ss: m.addMesh(MeshPart.meshFromShape(Shape=s, LinearDeflection=0.3, AngularDeflection=0.35))
    m.write(os.path.join(ziel, g + ".stl")); print("EXP", g, len(ss), m.CountFacets)
