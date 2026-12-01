#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-008 Schritt 1: Freerouting mit dünner Bahn (1 mm), Clearance 10 + (D-1)/2 je Klasse,
Optimizer aus, Lage S10, nur Zweignetze K1-K5. 5 Läufe, Rechenzeit und Hänger je Lauf -> laeufe_duenn.json. Letzter erfolgreicher Lauf -> schaltbox_D.ses/bahnen_D.json.
Aufruf: python3 lauf_dünn.py [anzahl]   (Dauer erwartet < 2 min)"""
import os, sys, re, json, subprocess, time, shutil
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
ENV = dict(os.environ, VER_ANORDNUNG="anordnung_S10.json", FR_EXTRA="--router.optimizer.enabled=false", FIRST="60", LIMIT="120", VERSUCHE="3")
KP = ["flatpak", "run", "--command=python", "org.kicad.KiCad", "erzeuge_board.py"]
def sh(c, **k): return subprocess.run(c, env=ENV, check=True, **k)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
sh(KP + ["build", "D"]); sh(KP + ["dsn", "D"])
f = "schaltbox_D.dsn"; s = open(f).read()
s = s.replace("(clearance 2500 (type smd_smd))", "(clearance 10000 (type smd_smd))")
def lage(m):
    lg = "F.Cu" if m.group(1) == "HAUPT" else ("B.Cu" if m.group(1) in ("ZWEIG40", "VORLADE") else None)
    return m.group(0) if lg is None else m.group(0).replace("(circuit\n", f"(circuit\n        (use_layer {lg})\n", 1)
s = re.sub(r"\(class (\w+)[^\n]*\n\s+\(circuit\n", lage, s); open(f, "w").write(s)
res = []
for i in range(1, N + 1):
    for x in ("router_D.log", "schaltbox_D.ses"):
        if os.path.exists(x): os.remove(x)
    t0 = time.time(); subprocess.run(["python3", "router.py", "D", "3"], env=ENV)
    dt = time.time() - t0; log = open("router_D.log").read()
    m = re.search(r"versuche=(\S+)", log); versuche = m.group(1).split(",") if m else ["kein_ende"]
    ok = os.path.exists("schaltbox_D.ses") and versuche[-1] == "ok"
    res.append({"lauf": i, "sekunden": round(dt, 1), "versuche": versuche, "haenger": sum(v != "ok" for v in versuche), "ses": ok})
    if ok: shutil.copy("schaltbox_D.ses", f"schaltbox_D_{i}.ses"); shutil.copy("router_D.log", f"router_D_{i}.log")
    print(res[-1], flush=True)
json.dump(res, open("laeufe_duenn.json", "w"), indent=1)
ok = [r for r in res if r["ses"]]
if ok:
    shutil.copy(f"schaltbox_D_{ok[-1]['lauf']}.ses", "schaltbox_D.ses"); sh(KP + ["ses", "D"])
