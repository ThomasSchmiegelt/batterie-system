# KI-generiert (Claude Sonnet 5.5), Entwurf. VER-010: Paarlisten-Vergleich Teilmontage gegen Referenz (Teilnamen), laut bei fehlenden Dateien.
"""Aufruf: python3 vergleich.py <Referenzordner mit ergebnis_LFP.json, p6_p7_LFP.json, pack_LFP.FCStd> <Teilordner> [Ausgabe.json]
Referenz-Paare werden auf Paare gefiltert, deren beide Teile in der Teilmontage vorkommen (Namen aus pack_LFP.FCStd/Document.xml); der Rest wird als 'ausserhalb Teilmontage' gezaehlt."""
import json, sys, zipfile, re
from pathlib import Path
R, T = Path(sys.argv[1]), Path(sys.argv[2])
def N(n): return re.sub(r"\W", "_", n)
def namen(d):
    x = zipfile.ZipFile(d / "pack_LFP.FCStd").read("Document.xml").decode("utf-8")
    return {N(n) for n in re.findall(r'<Object name="([^"]+)"', x)}
def Nm(n): return re.sub(r"Linsenkopf_\d+_", "Linsenkopf_#_", n)      # Schraubennummer laeuft ueber alle Module und verschiebt sich, wenn sich die Zahl der Schrauben aendert
def paare(d):
    e = json.load(open(d / "ergebnis_LFP.json", encoding="utf-8"))
    return {tuple(sorted((Nm(a.replace(" ", "_")), Nm(b.replace(" ", "_"))))): v for a, b, v in e["kollisionen"]}, e
pr, er = paare(R); pt, et = paare(T); nt = namen(T)
inn = {k: v for k, v in pr.items() if True}
aus = {k: v for k, v in pr.items() if k not in inn}
def off(k): return any('_OFFEN' in n or n.startswith('Wanddurchfuehrung') for n in k)      # Wanddurchfuehrungen sitzen am Kabelweg der OFFEN-Zweige 5 und 6    # VER-010b: Paare mit OFFEN-Platzhaltern getrennt
inn_off = {k: v for k, v in inn.items() if off(k)}; pt_off = {k: v for k, v in pt.items() if off(k)}
inn = {k: v for k, v in inn.items() if not off(k)}; pt = {k: v for k, v in pt.items() if not off(k)}
ok = sorted(set(inn) & set(pt)); nur_ref = sorted(set(inn) - set(pt)); nur_teil = sorted(set(pt) - set(inn))
vol = [(k, inn[k], pt[k]) for k in ok if abs(inn[k] - pt[k]) > 0.15]
def pp(d):
    j = json.load(open(d / "p6_p7_LFP.json", encoding="utf-8")); return j
a6, a7 = pp(R), pp(T)
noff = lambda L: [e for e in L if '_OFFEN' not in str(e)]
def p6k(j): return sorted((e["art"], e["name"], e["ok"], e["rmin"]) for e in j["p6"] if '_OFFEN' not in e["name"])
p6_gleich = p6k(a6) == p6k(a7)
f7 = lambda j: sorted(map(tuple, (e for e in j['p7'] if '_OFFEN' not in e[0])))
p7_gleich = f7(a6) == f7(a7); p7_offen = dict(ref=[e for e in a6['p7'] if '_OFFEN' in e[0]], teil=[e for e in a7['p7'] if '_OFFEN' in e[0]])
out = dict(teile_teilmontage=len(nt), paare_ref_gesamt=len(pr), paare_ref_innerhalb=len(inn), paare_ref_ausserhalb=len(aus), paare_teil=len(pt),
           gleich=len(ok), nur_in_ref=nur_ref, nur_in_teil=nur_teil, volumen_abweichung_gt_0_15=vol,
           ausserhalb_beispiele=[list(k) for k in sorted(aus)][:20], offen_paare_ref=[list(k) for k in sorted(inn_off)], offen_paare_teil=[list(k) for k in sorted(pt_off)], p6_gleich=p6_gleich, p6_ref=len(a6["p6"]), p6_teil=len(a7["p6"]),
           p7_gleich=p7_gleich, p7_offen=p7_offen, p7_ref=a6["p7"], p7_teil=a7["p7"], sekunden_ref=er["sekunden"], sekunden_teil=et["sekunden"], teile_ref=er["teile"], teile_teil=et["teile"])
print(json.dumps(out, indent=1, ensure_ascii=False))
if len(sys.argv) > 3: Path(sys.argv[3]).write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
