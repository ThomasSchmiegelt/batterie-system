#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Entwurf. Startet Freerouting; hängt der erste Durchlauf (>150 s, Befund: Freerouting 2.5.0
hängt je nach Reihenfolge der Keepouts in der DSN), wird per PID beendet und mit gemischter Keepout-Reihenfolge neu gestartet (max. 6 Versuche).
Aufruf: router.py <lauf> <max_passes>"""
import sys, os, re, random, subprocess, time, signal
H = os.path.dirname(os.path.abspath(__file__)); L, MP = sys.argv[1], sys.argv[2]
dsn = f"{H}/schaltbox_{L}.dsn"; log = f"{H}/router_{L}.log"; ses = f"{H}/schaltbox_{L}.ses"
orig = open(dsn).read()
kos = re.findall(r"    \(keepout [^\n]*\n[^\n]*\n", orig)
cmd = [os.path.expanduser("~/.local/opt/freerouting/freerouting.sh"), "--gui.enabled=false", "--router.fanout.enabled=false", "-mt", os.environ.get("FR_MT", "1")] + os.environ.get("FR_EXTRA", "").split()
versuche = []; T0 = time.time()
for v in range(1, int(os.environ.get("VERSUCHE", "6")) + 1):
    s = orig
    if v > 1:
        k2 = kos[:]; random.Random(v).shuffle(k2)
        for a, b in zip(kos, k2): s = s.replace(a, "@@" + str(kos.index(b)) + "@@", 1) if False else s
        blk = "".join(kos); s = s.replace(blk, "".join(k2), 1) if blk in s else s
    d = f"{H}/_dsn_versuch.dsn"; open(d, "w").write(s)
    t1 = time.time(); lf = open(log, "a"); lf.write(f"--- Versuch {v} Start {time.strftime('%F %H:%M:%S')}\n"); lf.flush()
    p = subprocess.Popen(cmd + ["-de", d, "-do", ses, "-mp", MP], stdout=lf, stderr=subprocess.STDOUT, start_new_session=True)
    ok = False
    while time.time() - t1 < float(os.environ.get("FIRST", "150")) or ok:
        time.sleep(3)
        txt = open(log).read().split(f"--- Versuch {v}")[-1]
        if "pass #" in txt or p.poll() is not None: ok = True; break
    if not ok:
        os.kill(p.pid, signal.SIGKILL); lf.write(f"--- Versuch {v} ohne ersten Durchlauf nach FIRST s beendet\n"); lf.close(); versuche.append("haengt"); continue
    try:
        p.wait(timeout=int(os.environ.get("LIMIT", "1200")))
    except subprocess.TimeoutExpired:
        os.kill(p.pid, signal.SIGKILL); lf.write(f"--- Versuch {v} nach {os.environ.get('LIMIT')} s Gesamtzeit beendet (haengt in späterem Durchlauf)\n"); lf.close(); versuche.append("haengt_spaeter"); continue
    versuche.append("ok")
    lf.write(f"ende {time.strftime('%F %H:%M:%S')} rc={p.returncode} sekunden={int(time.time()-t1)} versuch={v} gesamt_s={int(time.time()-T0)} versuche={','.join(versuche)}\n"); lf.close()
    break
else:
    open(log, "a").write("ende ohne Erfolg versuche=" + ",".join(versuche) + "\n")
if os.path.exists(f"{H}/_dsn_versuch.dsn"): os.remove(f"{H}/_dsn_versuch.dsn")
