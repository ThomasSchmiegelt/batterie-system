# KI-generiert (Claude Sonnet 5.5), Entwurf. VER-010: Ergebnisgleichheit mit/ohne Cache (Paarlisten, P6, P7, Teile/Massen je Position, P2-Stellen).
import json, sys
from pathlib import Path
A, B = Path(sys.argv[1]), Path(sys.argv[2])
def L(d, f): return json.load(open(d / f, encoding="utf-8"))
ea, eb = L(A, "ergebnis_LFP.json"), L(B, "ergebnis_LFP.json")
pk = lambda e: sorted((tuple(sorted((a, b))), round(v, 1)) for a, b, v in e["kollisionen"])
pos = lambda e: sorted((p["pos"], p["ist"], p["masse_cad_kg"]) for p in e["positionen"])
a6, b6 = L(A, "p6_p7_LFP.json"), L(B, "p6_p7_LFP.json")
p6 = lambda j: sorted((e["art"], e["name"], e["ok"], e["rmin"]) for e in j["p6"])
la, lb = L(A, "luftstrecke3d_TEIL.json"), L(B, "luftstrecke3d_TEIL.json"); la.pop("fcstd"); lb.pop("fcstd")
res = dict(teile=(ea["teile"], eb["teile"]), kollisionen_gleich=pk(ea) == pk(eb), n_koll=(len(ea["kollisionen"]), len(eb["kollisionen"])),
           positionen_gleich=pos(ea) == pos(eb), fehler_gleich=sorted(ea["fehler"]) == sorted(eb["fehler"]), n_fehler=(len(ea["fehler"]), len(eb["fehler"])),
           p6_gleich=p6(a6) == p6(b6), p7_gleich=a6["p7"] == b6["p7"], p2_gleich=json.dumps(la, sort_keys=True) == json.dumps(lb, sort_keys=True))
print(json.dumps(res, ensure_ascii=False))
if len(sys.argv) > 3: Path(sys.argv[3]).write_text(json.dumps(res, indent=1), encoding="utf-8")
