# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag 2026-11-30_sonnet_zerlegung_BT-710_abschluss (ASPICE MEE.2/HWE.2 VER-004).
"""Explosionsvektor je Teil der Schaltbox BT-710 (Skript, keine KI). Darstellungsabstände sind KEINE Rechengrößen und keine Annahmen über Technik.
Aufruf: python3 pm/zerlegung/explosion_plan.py   (liest teile.json, baum.json, /home/cae/cae_projekte/batterie/zerlegung/netz_LFP.npz)
Ausgabe: pm/zerlegung/BT-710/bilder/explosion_rohdaten.json
Regeln: Ebene (z-Versatz) je Typ, Stecker nach -x, Schrauben/Muttern: Versatz des Elternteils + Auszug entlang der Schraubachse.
Auszug Schrauben = 2 x Hüllquaderlänge entlang der Achse (Kopf eingeschlossen), Richtung zum Kopf (Geometrie: größerer Querschnitt am Ende).
Muttern: Achse = kleinstes Hüllquadermaß, Auszug 30 mm (Bolzen sind keine eigenen Teile), Richtung: bei z-Achse nach oben, sonst vom Mittel der verbundenen Teile weg (Darstellungsregel).
Deckungsgleiche Teile (Schwerpunkt < 0,5 mm Abstand, B-BAT-061) werden zusätzlich je 15 mm entlang der Achse gestaffelt, damit jedes einzeln sichtbar ist."""
import json, numpy as np
from pathlib import Path
R = Path("/home/cae/hermes/batterie/pm/zerlegung/BT-710"); D = Path("/home/cae/cae_projekte/batterie/zerlegung")
T = json.load(open(R / "teile.json", encoding="utf-8"))["teile"]; Bm = json.load(open(R / "baum.json", encoding="utf-8"))["knoten"]
K = {k["id"]: k for k in Bm}; ids = json.load(open(D / "netz_ids.json")); NZ = np.load(D / "netz_LFP.npz")
Tid = {t["id"]: t for t in T}
# Ebenen (mm in +z): Darstellungsabstand
EB = dict(wanne=0, g3=45, g2geraet=115, schiene=215, schlauch=300, kabelschuh=350, dichtung=440, deckel=490)
# Sichtbarkeitszuschlag (Darstellung): Teile, die der Strahltest in explosion_render.py (Lauf 1) verdeckt fand, werden zusätzlich entlang ihrer Achse
# (Schrauben/Muttern) bzw. in z (Geräte, Schlauch) verschoben. Wert nach Sichtung; "auszug_mm" im Ergebnis enthält den Zuschlag nicht, "zuschlag_mm" getrennt.
ZUSCHLAG = {"Mutter_101": 40, "Mutter_113": 40, "Sechskant_126": 130, "Sechskant_127": 70, "Sechskant_128": 130, "Sechskant_129": 130, "Linsenkopf_134": 45, "Linsenkopf_135": 45}
# Nachbesserung 2026-11-30: Geräte einzeln gestaffelt (Ebene zwischen Wanne und Schienen); hintere Reihe höher, damit sie nicht von den vorderen verdeckt wird (Kamera von vorn)
GERAET_ZU_STUFE = {n: k for k, n in enumerate(["Pyrosicherung", "Schmelzsicherung", "Hauptschuetz_plus", "Vorladeschuetz", "Vorladewiderstand", "Hauptschuetz_minus", "Shunt", "BMS_Platine", "Isolationswaechter", "Gassensor"])}
GERAET_DZ0 = 40; GERAET_STUFE = 17
STECK_DX = -150; STECK_DZ = 25; MUTTER_AUSZUG = 30.0; STAFFEL = 15.0
def gruppe(i):
    k = K[i]
    while k["id"] not in ("G1", "G2", "G3", "G4"): k = K[k["eltern"]]
    return k["id"]
def bb(t): h = t["huellquader"]; return np.array(h["min"]), np.array(h["max"])
def ebene_basis(t):
    n, ws, bt = t["name"], t["werkstoff"], t["bt"]
    if n == "Schaltbox_Wanne": return dict(dz=EB["wanne"], regel="Wanne bleibt (Ebene 0)")
    if n == "Schaltbox_Deckel": return dict(dz=EB["deckel"], regel="Deckel nach +z")
    if n == "Schaltbox_Druckausgleich_Kappe": return dict(dz=EB["deckel"], regel="Kappe sitzt im Deckel, mit Deckel")
    if n == "Dichtung_Schaltbox": return dict(dz=EB["dichtung"], regel="Dichtung zwischen Wanne und Deckel")
    if n.startswith("Schiene_"): return dict(dz=EB["schiene"], regel="Stromschiene Ebene 3")
    if n.startswith("Schrumpfschlauch_"): return dict(dz=EB["schlauch"] + (30 if "HV40.minus" in n and "Hauptschuetz_minus" in n else 0), regel="Schrumpfschlauch über Schiene" + (" (+30 mm: deckungsgleich mit Schlauch HV250.minus, B-BAT-061)" if "HV40.minus" in n and "Hauptschuetz_minus" in n else ""))
    if n.startswith("Kabelschuh_"): return dict(dz=EB["kabelschuh"], regel="Kabelschuh über Schienen")
    if n in ("HV250", "HV40", "NV"): return dict(dx=STECK_DX, dz=STECK_DZ, regel="Stecker nach vorn (-x)")
    if n == "Entgasungsventil": return dict(dx=80, regel="Ventil nach außen (+x)")
    if n == "Typschild": return dict(regel="Typschild: Original weit entfernt (Pack), zur Darstellung an die Schaltbox gesetzt", versetzt=True)
    if n in GERAET_ZU_STUFE: return dict(dz=GERAET_DZ0 + GERAET_STUFE * GERAET_ZU_STUFE[n], regel=f"Gerät gestaffelt aus der Wanne nach oben (Stufe {GERAET_ZU_STUFE[n]}, hinten höher), Darstellung")
    return None
def geom(i):
    return NZ[f"v{ids.index(i):03d}"].reshape(-1, 3).astype(float)
def kopfrichtung(i, achse):
    P = geom(i); a = P[:, achse]; lo, hi = a.min(), a.max(); q = [j for j in range(3) if j != achse]
    def r(m): S = P[m][:, q]; return np.ptp(S[:, 0]) + np.ptp(S[:, 1])
    r_lo = r(a < lo + 0.15 * (hi - lo)); r_hi = r(a > hi - 0.15 * (hi - lo))
    return (1 if r_hi >= r_lo else -1), round(float(r_lo), 2), round(float(r_hi), 2)
out = {}
# Pass 1: Nicht-Normteile
for t in T:
    if K[t["id"]]["art"] == "normteil" and t["name"].split("_")[0] in ("Linsenkopf", "Mutter", "Sechskant"): continue
    b = ebene_basis(t)
    if b is None: b = dict(regel="UNBEHANDELT")
    out[t["id"]] = dict(b)
# Typschild: auf +y-Seite neben die Box, auf z der Wanne
ts = Tid["700.11/Typschild/1"]; lo, hi = bb(ts); c0 = (lo + hi) / 2
out[ts["id"]].update(dx=float(1786 - c0[0]), dy=float(1010 - c0[1]), dz=float(150 - c0[2]), original_schwerpunkt_mm=ts["schwerpunkt"])
# Pass 2: Schrauben, Muttern
sch = [t for t in T if t["id"] not in out]
gesehen = []
for t in sch:
    k = K[t["id"]]; v = K[k["eltern"]]
    lo, hi = bb(t); ext = hi - lo; c = (lo + hi) / 2
    partner = [Tid[p] for p in v["verbindung"]["verbindet"] if p in Tid]
    if t["name"].startswith("Mutter"):
        achse = int(np.argmin(ext)); pc = np.mean([(bb(p)[0] + bb(p)[1]) / 2 for p in partner], axis=0)
        vz = 1 if (achse == 2 or c[achse] >= pc[achse]) else -1; auszug = MUTTER_AUSZUG; wie = "Mutter, Achse kleinstes Maß, Richtung weg vom Mittel der Partner"
        basis = EB["schiene"]; kopf = None
    else:
        achse = 2; vz, rl, rh = kopfrichtung(t["id"], achse); auszug = 2 * float(ext[achse]); kopf = [rl, rh]; wie = "Schraube, Achse z, Richtung zum Kopf (größerer Querschnitt)"
        g = gruppe(t["id"]); n = t["name"]
        if "BT-710" in n: basis = EB["deckel"]
        elif any(Tid[p_]["name"] in GERAET_ZU_STUFE for p_ in v["verbindung"]["verbindet"] if p_ in Tid): basis = next(GERAET_DZ0 + GERAET_STUFE * GERAET_ZU_STUFE[Tid[p_]["name"]] for p_ in v["verbindung"]["verbindet"] if p_ in Tid and Tid[p_]["name"] in GERAET_ZU_STUFE)
        else: basis = STECK_DZ
    d = dict(dx=0.0, dy=0.0, dz=float(basis))
    if "BT-730" in t["name"] or "BT-740" in t["name"]: d["dx"] = float(STECK_DX)
    # Staffelung deckungsgleicher Teile
    sp = np.array(t["schwerpunkt"]); n_vor = sum(1 for (_, s2, a2) in gesehen if a2 == achse and np.linalg.norm(sp - s2) < 0.5)
    gesehen.append((t["id"], sp, achse)); auszug_ges = auszug + n_vor * STAFFEL
    zus = next((v_ for k_, v_ in ZUSCHLAG.items() if k_ in t["id"]), 0); vec = [d["dx"], d["dy"], d["dz"]]; vec[achse] += vz * (auszug_ges + zus)
    out[t["id"]] = dict(dx=vec[0], dy=vec[1], dz=vec[2], achse="xyz"[achse], richtung=vz, auszug_mm=round(auszug_ges, 2), zuschlag_mm=zus, staffel_nr=n_vor,
                        regel=wie, verbindung=v["id"], kopf_breite_unten_oben=kopf)
fehl = [i for i, o in out.items() if o["regel"] == "UNBEHANDELT"]
assert not fehl, fehl
res = []
for t in T:
    o = out[t["id"]]; v = [o.get("dx", 0.0), o.get("dy", 0.0), o.get("dz", 0.0)]
    res.append(dict(id=t["id"], name=t["name"], gruppe=gruppe(t["id"]), art=K[t["id"]]["art"], werkstoff=t["werkstoff"], vektor_mm=[round(x, 2) for x in v], **{k: o[k] for k in o if k not in ("dx", "dy", "dz")}))
assert len(res) == len(T) and len({r["id"] for r in res}) == len(T)
json.dump(dict(hinweis="KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Darstellungsabstände (Explosion), keine Rechengrößen. Erzeugt von pm/zerlegung/explosion_plan.py.",
               ebenen_mm=EB, stecker_dx_mm=STECK_DX, mutter_auszug_mm=MUTTER_AUSZUG, staffel_mm=STAFFEL, teile_zahl=len(res), teile=res),
          open(R / "bilder/explosion_rohdaten.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("OK", len(res), "Teile"); import collections; print(collections.Counter(r["regel"] for r in res))
for r in res:
    if r.get("staffel_nr"): print("gestaffelt", r["id"], r["auszug_mm"])
print([ (r['id'][-25:], r['richtung'], r['achse']) for r in res if 'richtung' in r][:60])
