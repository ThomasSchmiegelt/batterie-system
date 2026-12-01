import FreeCAD, os
doc = FreeCAD.openDocument(os.environ["LK_DIR"] + "/pack_LFP.FCStd")
print("LBL", [(o.Label, o.TypeId, round(o.Shape.Volume,1)) for o in doc.Objects if ("Zweig_1" in o.Label or "Zweig_3" in o.Label) and hasattr(o, "Shape") and not o.Shape.isNull()][:12])
