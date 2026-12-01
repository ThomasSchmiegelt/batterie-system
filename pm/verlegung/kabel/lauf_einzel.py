#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. VER-008 Schritt 1b (Rückfall): jedes Zweigkabel einzeln routen, weil der Gesamtlauf nicht vollständig geht
(siehe laeufe_duenn.json und VER-008_ERGEBNIS.md). Ausgangsdatei schaltbox_D8.dsn (dünne Bahn 1 mm, Clearance 10+(D-1)/2 je Klasse, Pad Ø 8 mm, Lage S10).
Je Kabel eine DSN mit nur diesem Netz (die übrigen Pads bleiben als Hindernisse), Freerouting ohne Optimizer. Kabel: K1, K2, K3a, K3b (Abgriff_plus als Zwischenpad), K4, K5.
Ergebnis: einzel/ses_<kabel>.ses und wege_duenn.json (Polylinien aus der SES, nach Pads orientiert). Dauer ca. 1 min."""
import os, re, json, subprocess, time, math
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
ENV = dict(os.environ, FR_EXTRA="--router.optimizer.enabled=false", FIRST="40", LIMIT="90", VERSUCHE="1")
s = open("schaltbox_D8.dsn").read()
head, rest = s.split("  (network\n", 1)
tail = rest[rest.index("    (class kicad_default"):]
cls_re = re.compile(r"    \(class (ZWEIG40|VORLADE)[^\n]*\n")
KABEL = {"K1": ("VORLADE", "Vorladeschuetz-a_K1", "Pyrosicherung-b_K1"), "K2": ("VORLADE", "Vorladewiderstand-a_K2", "Vorladeschuetz-b_K2"),
         "K3a": ("ZWEIG40", "Vorladewiderstand-b_K3", "Abgriff_plus-Abgriff_plus_K3"), "K3b": ("ZWEIG40", "Abgriff_plus-Abgriff_plus_K3", "Schmelzsicherung-a_K3"),
         "K4": ("ZWEIG40", "HV40-plus_K4", "Schmelzsicherung-b_K4"), "K5": ("ZWEIG40", "HV40-minus_K5", "Abgriff_minus-Abgriff_minus_K5")}
res = {}
for k, (kl, a, b) in KABEL.items():
    t = cls_re.sub(lambda m: f"    (class {m.group(1)} {k}\n" if m.group(1) == kl else f"    (class {m.group(1)}\n", tail)
    d = head + f"  (network\n    (net {k}\n      (pins {a} {b})\n    )\n" + t
    open(f"einzel/schaltbox_{k}.dsn", "w").write(d)
    for x in (f"einzel/router_{k}.log", f"einzel/schaltbox_{k}.ses"):
        if os.path.exists(x): os.remove(x)
    t0 = time.time(); subprocess.run(["python3", "router.py", k, "3"], env=ENV, cwd=H + "/einzel")
    log = open(f"einzel/router_{k}.log").read(); m = re.search(r"versuche=(\S+)", log)
    res[k] = {"sekunden": round(time.time() - t0, 1), "versuche": m.group(1) if m else "kein_ende", "ses": os.path.exists(f"einzel/schaltbox_{k}.ses")}
    print(k, res[k], flush=True)
json.dump(res, open("laeufe_einzel.json", "w"), indent=1)
