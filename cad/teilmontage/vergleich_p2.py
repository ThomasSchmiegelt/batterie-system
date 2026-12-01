# KI-generiert (Claude Sonnet 5.5), Entwurf. VER-010b: P2-Vergleich zweier luftstrecke3d-Ergebnisse, Verletzungen nach Teilnamen, OFFEN-Platzhalter und Wanddurchfuehrungen getrennt.
import json, sys
a, b = (json.load(open(f, encoding="utf-8")) for f in sys.argv[1:3])
key = lambda v: tuple(sorted(str(x) for x in v["paar"]))
off = lambda k: any("_OFFEN" in n or "Wanddurchf" in n for n in k)
ka = {key(v): v for v in a["verletzungen"]}; kb = {key(v): v for v in b["verletzungen"]}
ia = {k for k in ka if not off(k)}; ib = {k for k in kb if not off(k)}
abw = [(list(k), ka[k]["abstand_mm"], kb[k]["abstand_mm"]) for k in ia & ib if abs(ka[k]["abstand_mm"] - kb[k]["abstand_mm"]) > 0.05]
res = dict(verletzungen=(len(ka), len(kb)), ohne_offen=(len(ia), len(ib)), gleich=ia == ib, nur_ref=sorted(map(list, ia - ib)), nur_teil=sorted(map(list, ib - ia)), abstand_abweichungen=abw,
           offen_ref=len(ka) - len(ia), offen_teil=len(kb) - len(ib), kleinster_abstand=(a["kleinster_abstand_mm"], b["kleinster_abstand_mm"]))
print(json.dumps(res, ensure_ascii=False))
if len(sys.argv) > 3: open(sys.argv[3], "w", encoding="utf-8").write(json.dumps(res, indent=1, ensure_ascii=False))
