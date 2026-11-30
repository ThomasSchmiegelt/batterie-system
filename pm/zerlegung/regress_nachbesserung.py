# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag auftraege/2026-11-30_sonnet_nachbesserung_BT-710.md, Schritt 4 (Regression Zerlegung nach Änderung der Schaltbox-CAD).
"""Überträgt den fertigen Baum (Stand vor der Nachbesserung, Kopie in <vor>/baum.json) auf die neu erzeugten teile.json/beruehrungen.json (stufe0.py).
Aufruf: python3 pm/zerlegung/regress_nachbesserung.py pm/zerlegung/BT-710 <vor-Ordner>
Schritte: 1 Zuordnung alter → neuer Körper (gleiche id; sonst Name ohne Zählnummer + Schwerpunkt < 2 mm, 1:1). 2 Baum im Stand D1 (Verbindungsknoten entfernt, Kinder zurück an die Gruppe)
mit neuen Ids und Maßen schreiben. 3 durchlauf2.py (Verbindungen und Begründungen aus den neuen Berührungen) laufen lassen. 4 zustand/rueckfragen aus dem Vorstand übernehmen. Danach pruefe.py.
Nicht zugeordnete alte Körper (entfallen) und neue Körper werden in regress_bericht.json genannt."""
import sys, json, re, math, subprocess
from pathlib import Path
d = Path(sys.argv[1]); vor = Path(sys.argv[2])
old = json.load(open(vor/"baum.json", encoding="utf-8")); oT = json.load(open(vor/"teile.json", encoding="utf-8"))
nT = json.load(open(d/"teile.json", encoding="utf-8")); nB = json.load(open(d/"baum.json", encoding="utf-8"))
ot = {t["id"]: t for t in oT["teile"]}; nt = {t["id"]: t for t in nT["teile"]}
def basis(t): return (t["pos"], re.sub(r"_\d+_", "_", t["name"]), t["bt"])
def dist(a, b): return math.dist(a["schwerpunkt"], b["schwerpunkt"])
abb = {}; frei_n = set(nt)
for i in ot:
    if i in nt and not re.search(r"_\d+_", ot[i]["name"]): abb[i] = i; frei_n.discard(i)
cand = sorted(((dist(ot[i], nt[j]), i, j) for i in ot if i not in abb for j in frei_n if basis(ot[i]) == basis(nt[j])), key=lambda x: x[0])
usedn = set()
for dd, i, j in cand:
    if dd > 2.0 or i in abb or j in usedn: continue
    abb[i] = j; usedn.add(j)
entfallen = [i for i in ot if i not in abb]; neu = [j for j in nt if j not in set(abb.values())]
# Baum Stand D1
kn = {k["id"]: k for k in old["knoten"]}
verbs = {i: k for i, k in kn.items() if k["art"] == "verbindung"}
flat = {k["id"]: k for k in nB["knoten"]}
neuk = []
for i, k in kn.items():
    if i in verbs: continue
    k = dict(k)
    if i in abb:
        j = abb[i]; f = flat[j]; k.update(id=j, name=f["name"], beleg=f"cad:{j}", masse_kg=f["masse_kg"])
        if k.get("groesse", "").endswith("(Hüllquader)"): k["groesse"] = f["groesse"]
    elif i in ot: continue                       # entfallener Körper
    neuk.append(k)
ids = {k["id"] for k in neuk}
for k in neuk:
    e = k.get("eltern")
    while e in verbs: e = verbs[e]["eltern"]
    k["eltern"] = e
    if e in abb: k["eltern"] = abb[e]
for j in neu:
    f = dict(flat[j]); f["eltern"] = "G1"; f["hinweis"] = "neu nach Nachbesserung, noch nicht klassifiziert"; neuk.append(f)
old["knoten"] = neuk; old["begruendungen_anlage"] = []
json.dump(old, open(d/"baum.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
zv = json.load(open(vor/"zustand.json", encoding="utf-8"))
json.dump(dict(durchlauf=1, offen=["D2"], blaetter=0, pruefung={}, abbruch=None), open(d/"zustand.json", "w", encoding="utf-8"), indent=1)
subprocess.run([sys.executable, str(Path(__file__).parent/"durchlauf2.py"), str(d)], check=True)
Z = json.load(open(d/"zustand.json", encoding="utf-8"))
for k in ("offen", "offen_detail", "normteil_summenliste", "funktionsgruppen_platine", "hinweis_opus_d2"):
    if k in zv: Z[k] = zv[k]
Z["durchlauf"] = 3; Z["abbruch"] = "Regression nach Nachbesserung (Sonnet 2026-11-30): Baum aus Stand D3 auf neues CAD übertragen; Freigabe Opus offen"
json.dump(Z, open(d/"zustand.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
B = json.load(open(d/"baum.json", encoding="utf-8"))
nm_ = sum(1 for b in B["begruendungen_anlage"] if b["typ"] == "modellfehler"); nm_alt = sum(1 for b in old_b["begruendungen_anlage"] if b["typ"] == "modellfehler") if (old_b := json.load(open(vor/"baum.json", encoding="utf-8"))) else 0
bericht = dict(abbildung=len(abb), entfallen=entfallen, neu=neu, modellfehler_vorher=nm_alt, modellfehler_nachher=nm_,
               modellfehler_je_art_nachher={g: sum(1 for b in B["begruendungen_anlage"] if b["typ"] == "modellfehler" and b["grund"] == g) for g in {b["grund"] for b in B["begruendungen_anlage"] if b["typ"] == "modellfehler"}},
               modellfehler_je_art_vorher={g: sum(1 for b in old_b["begruendungen_anlage"] if b["typ"] == "modellfehler" and b["grund"] == g) for g in {b["grund"] for b in old_b["begruendungen_anlage"] if b["typ"] == "modellfehler"}})
json.dump(bericht, open(d/"regress_bericht.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(bericht, ensure_ascii=False, indent=1)[:1500])
