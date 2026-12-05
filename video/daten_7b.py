"""Szene 7b: Datentabelle Teil -> Position -> BT -> ENT -> REQ -> Nachweisstatus (Stand S14 Rev. 2 + SL3.2).
KI-generiert (Claude Sonnet 5.5, 2026-12-02; aktualisiert Gemini 4 Neon, 2026-12-05).
Aufruf: python3 video/daten_7b.py  -> video/szene_7b_daten.json"""
import json, re, glob, collections, os
from pathlib import Path

R = str(Path(__file__).resolve().parents[1])
D = os.environ.get("VIDEO_7B_DIR", "/home/cae/cae_projekte/batterie_video/szene7b_v14")
IDX = f"{D}/teile_index.json"
idx = json.load(open(IDX))
sl = json.load(open(f"{R}/pm/bauteile/stueckliste_LFP.json"))["positionen"]
st_bt = {b["id"] for b in json.load(open(f"{R}/pm/bauteile/struktur.json"))["bauteile"]}
pos_von = collections.defaultdict(list)
for p in sl:
    pos_von[p["bt"]].append(p["pos"])

ent = collections.defaultdict(list)
for f in sorted(glob.glob(f"{R}/pm/entscheidungen/ENT-*.md")):
    kopf = open(f).read().split("---")[1]
    g = lambda k: (re.search(rf"^{k}:\s*(.*)$", kopf, re.M) or [None, None])[1]
    if not (g("status") or "").startswith("entschieden"): continue
    bts = re.findall(r"BT-\d+", g("bauteile") or "")
    req = re.findall(r"REQ-[A-Z]\d+", (g("anforderungen") or "").split("#")[0])
    for b in bts: ent[b].append(dict(ent=f.split("/")[-1][:-3], req=req))

BEW = {}
for z in open(f"{R}/docs/06_verifikationsplan.md"):
    c = [x.strip() for x in z.split("|")]
    if len(c) > 7 and re.fullmatch(r"REQ-[A-Z]\d+", c[1]): BEW[c[1]] = c[6]

def farbe_bew(b):
    if b is None: return "gelb"
    if b.startswith("nachgewiesen"): return "gruen"
    if b.startswith("verfehlt"): return "rot"
    return "gelb"

ROT = re.compile(r"OFFEN")   # in S14 Rev. 2 sind Zweige 5/6 verlegt, nur noch echte OFFEN-Markierungen rot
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
    teile.append(dict(t, bt=bt, pos=pos, ent=sorted({x["ent"] for x in e}), req=reqs,
                      req_bewertung={r: BEW.get(r, "kein Eintrag in docs/06") for r in reqs},
                      status=f, grund_grau=grund, rot_grund=None))

ordn = {p["pos"]: i for i, p in enumerate(sl)}
def key(t): return (min((ordn[p] for p in t["pos"]), default=999), t["bt"], t["label"])
teile.sort(key=key)
gruppen = collections.OrderedDict()
for t in teile: gruppen.setdefault(t["pos"][0] if t["pos"] else "ohne:" + t["bt"], []).append(t)
pos_status = {}
for g, ts in gruppen.items():
    s = [t["status"] for t in ts]
    pos_status[g] = "grau" if all(x == "grau" for x in s) else max((x for x in s if x != "grau"), key=RANG.get)
reqs_alle = sorted({r for t in teile for r in t["req"]})
req_status = {r: farbe_bew(BEW.get(r)) for r in reqs_alle}
z = lambda d: dict(collections.Counter(d.values()))
out = dict(
    hinweis="KI-generiert (2026-12-05), Stand S14 Rev. 2 + SL3.2. Erzeugt von video/daten_7b.py ohne Hand-Zuordnung.",
    quellen=dict(teile=IDX + " (cad/teilmontage/ergebnis_s14/pack_LFP.FCStd, Gruppe = BT, BMS = bms.step)",
                 stueckliste="pm/bauteile/stueckliste_LFP.json (SL3.2)", akten="pm/entscheidungen/ENT-*.md (nur status entschieden*)",
                 bewertung="docs/06_verifikationsplan.md Spalte Bewertung"),
    farbregel="gruen: alle REQ nachgewiesen; gelb: REQ offen/rechnerisch; rot: REQ verfehlt; grau: ohne Position/Akte",
    zaehlung=dict(teile=len(teile), teile_je_status=dict(collections.Counter(t["status"] for t in teile)),
                  positionen_im_bild=len([g for g in gruppen if not g.startswith("ohne:")]),
                  positionen_je_status=z({g: s for g, s in pos_status.items() if not g.startswith("ohne:")}),
                  bt_ohne_position=sorted({t["bt"] for t in teile if not t["pos"]}),
                  teile_ohne_position=len([t for t in teile if not t["pos"]]),
                  teile_ohne_akte=len([t for t in teile if not t["ent"]]),
                  req_verknuepft=len(reqs_alle), req_je_status=z(req_status), req_in_docs06=len(BEW)),
    req_status=req_status, req_bewertung=BEW,
    positionen={g: dict(status=pos_status[g], teile=[t["nr"] for t in ts]) for g, ts in gruppen.items()},
    teile=teile,
)
json.dump(out, open(f"{R}/video/szene_7b_daten.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out["zaehlung"], ensure_ascii=False, indent=1))
