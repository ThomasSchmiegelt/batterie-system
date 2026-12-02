"""Szene 7b: Datentabelle Teil -> Position -> BT -> ENT -> REQ -> Nachweisstatus, ohne Hand-Zuordnung. KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf.
Quellen: teile_index.json (FreeCAD-Gruppe = BT), pm/bauteile/stueckliste.json (teil == BT), pm/entscheidungen/ENT-*.md (YAML bauteile/anforderungen/status),
docs/06_verifikationsplan.md (Bewertung je REQ; Grundlage der Kennzahlen in docs/27a). Aufruf: python3 video/daten_7b.py  -> video/szene_7b_daten.json"""
import json, re, glob, collections, sys
R = "/home/cae/hermes/batterie"; IDX = "/home/cae/cae_projekte/batterie_video/szene7b/teile_index.json"
idx = json.load(open(IDX)); sl = json.load(open(f"{R}/pm/bauteile/stueckliste.json"))["positionen"]
st_bt = {b["id"] for b in json.load(open(f"{R}/pm/bauteile/struktur.json"))["bauteile"]}
pos_von = collections.defaultdict(list)
for p in sl: pos_von[p["teil"]].append(p["pos"])
# ENT
ent = collections.defaultdict(list)
for f in sorted(glob.glob(f"{R}/pm/entscheidungen/ENT-*.md")):
    kopf = open(f).read().split("---")[1]
    g = lambda k: (re.search(rf"^{k}:\s*(.*)$", kopf, re.M) or [None, None])[1]
    if not (g("status") or "").startswith("entschieden"): continue
    bts = re.findall(r"BT-\d+", g("bauteile") or ""); req = re.findall(r"REQ-[A-Z]\d+", (g("anforderungen") or "").split("#")[0])
    for b in bts: ent[b].append(dict(ent=f.split("/")[-1][:-3], req=req))
# REQ-Status aus docs/06
BEW = {}
for z in open(f"{R}/docs/06_verifikationsplan.md"):
    c = [x.strip() for x in z.split("|")]
    if len(c) > 7 and re.fullmatch(r"REQ-[A-Z]\d+", c[1]): BEW[c[1]] = c[6]
def farbe_bew(b):
    if b is None: return "gelb"      # REQ nicht im Verifikationsplan: nicht nachgewiesen
    if b.startswith("nachgewiesen"): return "gruen"
    if b.startswith("verfehlt"): return "rot"
    return "gelb"                    # offen, blockiert, rechnerisch erfuellt (nicht validiert)
ROT = re.compile(r"OFFEN|HV_Zweig_[56]_")   # Zweig 5 und 6: offen, VER-011 Lauf 2 FAIL (Auftrag)
RANG = {"gruen": 0, "gelb": 1, "rot": 2}
teile = []
for t in idx:
    bt = t["gruppe"].replace("_", "-"); pos = pos_von.get(bt, []); e = ent.get(bt, [])
    reqs = sorted({r for x in e for r in x["req"]}); grund = []
    if not pos: grund.append("keine Stuecklistenposition fuer " + bt)
    if bt not in st_bt: grund.append(bt + " nicht in struktur.json")
    if not e: grund.append("keine entschiedene ENT-Akte fuer " + bt)
    if grund: f = "grau"
    else:
        f = max((farbe_bew(BEW.get(r)) for r in reqs), key=RANG.get) if reqs else "gelb"
        if ROT.search(t["label"]): f = "rot"
    teile.append(dict(t, bt=bt, pos=pos, ent=sorted({x["ent"] for x in e}), req=reqs, req_bewertung={r: BEW.get(r, "kein Eintrag in docs/06") for r in reqs}, status=f, grund_grau=grund,
                      rot_grund=("Zweig 5/6 (Label OFFEN bzw. HV_Zweig_5/6), VER-011 Lauf 2 FAIL" if ROT.search(t["label"]) else None)))
# Gruppen je Position (Reihenfolge Stueckliste), Teile ohne Position am Ende je BT
ordn = {p["pos"]: i for i, p in enumerate(sl)}
def key(t): return (min((ordn[p] for p in t["pos"]), default=999), t["bt"], t["label"])
teile.sort(key=key)
gruppen = collections.OrderedDict()
for t in teile: gruppen.setdefault(t["pos"][0] if t["pos"] else "ohne:" + t["bt"], []).append(t)
pos_status = {}
for g, ts in gruppen.items():
    s = [t["status"] for t in ts]; pos_status[g] = "grau" if all(x == "grau" for x in s) else max((x for x in s if x != "grau"), key=RANG.get)
reqs_alle = sorted({r for t in teile for r in t["req"]})
req_status = {r: farbe_bew(BEW.get(r)) for r in reqs_alle}
z = lambda d: dict(collections.Counter(d.values()))
out = dict(hinweis="KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. Erzeugt von video/daten_7b.py ohne Hand-Zuordnung.",
    quellen=dict(teile=IDX + " (cad/teilmontage/ausgabe_s12d/pack_LFP.FCStd, Gruppe = BT)", stueckliste="pm/bauteile/stueckliste.json", akten="pm/entscheidungen/ENT-*.md (nur status entschieden*, ersetzte/vorgeschlagene zaehlen nicht)", bewertung="docs/06_verifikationsplan.md Spalte Bewertung (Grundlage docs/27a)"),
    farbregel="gruen: alle REQ des Teils nachgewiesen; gelb: mindestens eine REQ offen/blockiert/rechnerisch erfuellt/ohne Eintrag; rot: REQ verfehlt oder Label OFFEN (Zweig 5/6, VER-011 Lauf 2 FAIL); grau: ohne Position oder ohne entschiedene Akte",
    zaehlung=dict(teile=len(teile), teile_je_status=dict(collections.Counter(t["status"] for t in teile)), positionen_im_bild=len([g for g in gruppen if not g.startswith("ohne:")]), positionen_je_status=z({g: s for g, s in pos_status.items() if not g.startswith("ohne:")}),
        bt_ohne_position=sorted({t["bt"] for t in teile if not t["pos"]}), teile_ohne_position=len([t for t in teile if not t["pos"]]), teile_ohne_akte=len([t for t in teile if not t["ent"]]),
        req_verknuepft=len(reqs_alle), req_je_status=z(req_status), req_bewertung_docs06=dict(collections.Counter(BEW.values())), req_in_docs06=len(BEW)),
    req_status=req_status, req_bewertung=BEW, positionen={g: dict(status=pos_status[g], teile=[t["nr"] for t in ts]) for g, ts in gruppen.items()}, teile=teile)
json.dump(out, open(f"{R}/video/szene_7b_daten.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(out["zaehlung"], ensure_ascii=False, indent=1))
