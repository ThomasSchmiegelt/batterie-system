# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag auftraege/2026-11-30_sonnet_zerlegung_stufe0.md.
"""Prüfungen P1–P5 nach pm/zerlegung/BT-710/ERWARTUNG.md §4, maschinell, ohne KI.
Aufruf:  python3 pm/zerlegung/pruefe.py pm/zerlegung/BT-710
Liest teile.json, beruehrungen.json, baum.json; schreibt das Ergebnis in zustand.json (Feld pruefung) und druckt je Prüfung eine Zeile.
Blatt = Knoten ohne Kinder (Kinder ergeben sich aus eltern). Massensoll = Σ masse_kg der CAD-Körper in teile.json (Bauelemente: Masse offen, zählen nicht).
Massenblatt: Blatt oder Knoten mit Masse, unter dem kein Nachfahre eine Masse trägt (Platine 300.1 mit Bauelementen).
Pflichtfelder je art (ERWARTUNG §1; typ und fertigung sind dafür eingeführte Zusatzfelder): normteil norm, groesse, werkstoff · kaufteil typ ·
einzelteil werkstoff, fertigung · bauelement beleg kicad:<Ref> · werkstoff menge, einheit. Ein Feld mit Text, der mit "Annahme" beginnt, gilt als gefüllt.
"""
import sys, json, re
from pathlib import Path
d = Path(sys.argv[1])
T = json.load(open(d / "teile.json", encoding="utf-8"))
B = json.load(open(d / "beruehrungen.json", encoding="utf-8"))
Bm = json.load(open(d / "baum.json", encoding="utf-8"))
Z = json.load(open(d / "zustand.json", encoding="utf-8"))
kn = Bm["knoten"]
byid = {k["id"]: k for k in kn}
kinder = {}
for k in kn:
    if k.get("eltern"): kinder.setdefault(k["eltern"], []).append(k["id"])
blaetter = [k for k in kn if k["id"] not in kinder and k["art"] != "baugruppe"]
res = {}

# P1: jeder Körper (CAD und KiCad) genau einmal als Knoten (beleg cad:<id> bzw. kicad:<Ref>)
soll = [x["id"] for x in T["teile"]] + [x["id"] for x in T["bauelemente"]]
beleg_zaehl = {}
for k in kn:
    m = re.match(r"(cad|kicad):(.+)", k.get("beleg") or "")
    if m and not (k.get("beleg") or "").startswith("cad:beruehrung:"):   # D2: Verbindungsknoten belegen sich mit Berührungsindizes, nicht mit einem Körper
        key = m.group(2) if m.group(1) == "cad" else f"300.1/{m.group(2)}"
        beleg_zaehl[key] = beleg_zaehl.get(key, 0) + 1
fehlt = [i for i in soll if beleg_zaehl.get(i, 0) == 0]
doppelt = [i for i in soll if beleg_zaehl.get(i, 0) > 1]
fremd = [i for i in beleg_zaehl if i not in set(soll)]
res["P1"] = dict(ok=not fehlt and not doppelt and not fremd, soll=len(soll), fehlend=len(fehlt), doppelt=len(doppelt), unbekannt=len(fremd))

# P2: jedes Blatt hat CAD-, KiCad-, Akten- oder Annahmeverweis
gueltig = re.compile(r"^(cad:|kicad:|ENT-|annahme:)")
ohne = [k["id"] for k in blaetter if k["art"] != "verbindung" and (not gueltig.match(k.get("beleg") or "") or (k["beleg"].startswith("cad:") and k["beleg"][4:] not in soll))]
res["P2"] = dict(ok=not ohne, blaetter=len(blaetter), ohne_beleg=len(ohne))

# P3: Massenbilanz
m_soll = sum(x["masse_kg"] or 0 for x in T["teile"])
def nachfahren(i):
    for c in kinder.get(i, []):
        yield c
        yield from nachfahren(c)
# Blatt im Sinn der Masse: Blatt oder Knoten mit eigener Masse, unter dem kein Nachfahre eine Masse trägt (z. B. Platine mit Bauelementen, Masse offen)
massenblaetter = [k for k in kn if k.get("masse_kg") is not None
                  and not any(byid[c].get("masse_kg") is not None for c in nachfahren(k["id"]))]
m_ist = sum(k["masse_kg"] for k in massenblaetter)
abw = abs(m_ist - m_soll) / m_soll * 100 if m_soll else float("inf")
res["P3"] = dict(ok=abw <= 2.0, soll_kg=round(m_soll, 4), ist_kg=round(m_ist, 4), abweichung_prozent=round(abw, 3))

# P4: Verbindungen
verb = [k for k in kn if k["art"] == "verbindung"]
abgedeckt = set(); 
for k in verb:
    # D2: abgedeckt sind Paare innerhalb von verbindet plus Verbindungselementen (Kinder der Verbindung); sonst blieben die Paare Schraube/Teil offen
    v = list((k.get("verbindung") or {}).get("verbindet") or []) + kinder.get(k["id"], [])
    for i in range(len(v)):
        for j in range(i + 1, len(v)): abgedeckt.add(frozenset((v[i], v[j])))
for b in Bm.get("begruendungen_anlage", []): abgedeckt.add(frozenset(b["paar"]))
offen = [p for p in B["paare"] if frozenset(p["paar"]) not in abgedeckt]
res["P4"] = dict(ok=not offen, paare=len(B["paare"]), ohne_verbindung=len(offen), verbindungsknoten=len(verb))

# P5: Blatt-Regel
PFLICHT = dict(normteil=["norm", "groesse", "werkstoff"], kaufteil=["typ"], einzelteil=["werkstoff", "fertigung"], werkstoff=["menge", "einheit"], bauelement=["beleg"])
def gefuellt(k, f):
    v = k.get(f)
    if f == "beleg": return isinstance(v, str) and v.startswith("kicad:")
    return v not in (None, "", [])
schlecht = []
for k in blaetter:
    a = k["art"]
    if a == "verbindung": continue          # Verbindung ist eigener Knoten, Elemente sind ihre Kinder
    if a not in PFLICHT: schlecht.append(f"{k['id']} art={a}"); continue
    miss = [f for f in PFLICHT[a] if not gefuellt(k, f)]
    if miss: schlecht.append(f"{k['id']} fehlt {miss}")
res["P5"] = dict(ok=not schlecht, blaetter=len(blaetter), ungueltig=len(schlecht), beispiel=schlecht[:3])

Z["pruefung"] = res
Z["blaetter"] = len(blaetter)
json.dump(Z, open(d / "zustand.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
txt = {
 "P1": "Vollständigkeit CAD→Baum: soll {soll}, fehlend {fehlend}, doppelt {doppelt}, unbekannt {unbekannt}",
 "P2": "Vollständigkeit Baum→Beleg: {blaetter} Blätter, ohne Beleg {ohne_beleg}",
 "P3": "Massenbilanz: Soll {soll_kg} kg, Ist {ist_kg} kg, Abweichung {abweichung_prozent} %",
 "P4": "Verbindungen: {paare} Berührungspaare, ohne Verbindung/Begründung {ohne_verbindung}, Verbindungsknoten {verbindungsknoten}",
 "P5": "Blatt-Regel: {blaetter} Blätter, ungültig {ungueltig}",
}
for p in ["P1", "P2", "P3", "P4", "P5"]:
    print(f"{p} {'PASS' if res[p]['ok'] else 'FAIL'}  " + txt[p].format(**res[p]))
