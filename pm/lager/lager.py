#!/usr/bin/env python3
"""Lager für Ergebnisse, die Opus später prüft (Autor 2026-11-30).
Ablauf: weiterreichen → eine Weile auf Rückmeldung warten (Datei <ID>.angenommen) → sonst ins Lager legen, weitermachen.
Reiner Python-Code ohne KI: Größe, Pixelmaß, Prüfsumme, bei JSON die obersten Kennzahlen.
Optional --beschreibe: ollama (Vision) beschreibt das Bild sachlich, ohne zu bewerten.
Aufruf: python3 pm/lager/lager.py <datei> <auftrag> "<hinweis>" [--warte 120] [--beschreibe]
Opus: python3 pm/lager/lager.py --offen  (Liste ungeprüft); Status in EINGANG.md auf „geprüft (Opus)“ setzen."""
import sys, os, time, json, shutil, hashlib, struct, argparse, base64, urllib.request, subprocess
D = os.path.dirname(os.path.abspath(__file__)); EIN = os.path.join(D, "EINGANG.md")
KOPF = "# Lager: Eingang zur späteren Prüfung durch Opus\nKI-generiert (Skript pm/lager/lager.py). Status „ungeprüft“ bis Opus prüft.\n\n| ID | Zeit | Auftrag | Datei | Hinweis | Inhalt (Skript) | Beschreibung (ollama, optional) | Status |\n|---|---|---|---|---|---|---|---|\n"

def inhalt(f):
    s = f"{os.path.getsize(f)/1024:.0f} kB, sha256 {hashlib.sha256(open(f,'rb').read()).hexdigest()[:12]}"
    if f.endswith(".png"):
        w, h = struct.unpack(">II", open(f, "rb").read()[16:24]); s += f", {w}×{h} px"
    elif f.endswith(".json"):
        try:
            j = json.load(open(f)); kv = [f"{k}={v}" for k, v in j.items() if isinstance(v, (int, float, str)) and len(str(v)) < 30][:6]
            s += ", " + "; ".join(kv)
        except Exception as e: s += f", JSON nicht lesbar ({e.__class__.__name__})"
    return s.replace("|", "/")

def beschreibe(f, modell):
    if not f.endswith((".png", ".jpg", ".jpeg")): return "–"
    if subprocess.call(["bash", os.path.join(D, "../../rechnen/gpu_warten.sh")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600): return "(GPU belegt)"
    q = {"model": modell, "stream": False, "think": False, "options": {"num_predict": 200}, "messages": [{"role": "user",
         "content": "Beschreibe sachlich in höchstens 3 Sätzen auf Deutsch, was auf diesem technischen Bild zu sehen ist (Titel, Achsen, Zahlen, Beschriftungen). Keine Bewertung, keine Empfehlung.",
         "images": [base64.b64encode(open(f, "rb").read()).decode()]}]}
    try:
        r = urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat", json.dumps(q).encode(), {"Content-Type": "application/json"}), timeout=300)
        return json.load(r)["message"]["content"].strip().replace("\n", " ").replace("|", "/")
    except Exception as e: return f"(ollama: {e.__class__.__name__})"

a = argparse.ArgumentParser(); a.add_argument("datei", nargs="?"); a.add_argument("auftrag", nargs="?"); a.add_argument("hinweis", nargs="?", default="")
a.add_argument("--warte", type=int, default=120); a.add_argument("--beschreibe", action="store_true"); a.add_argument("--modell", default="qwen3.5:4b"); a.add_argument("--offen", action="store_true")
x = a.parse_args()
if x.offen:
    print("".join(l for l in open(EIN) if l.rstrip().endswith("ungeprüft |")) if os.path.exists(EIN) else "Lager leer"); sys.exit()
ID = time.strftime("L-%Y%m%d-%H%M%S-") + "".join(c if c.isalnum() or c in "._-" else "_" for c in os.path.basename(x.datei))
warte = os.path.join(D, ID + ".warte"); open(warte, "w").close()
for _ in range(0, x.warte, 5):                      # weiterreichen und kurz warten
    if os.path.exists(os.path.join(D, ID + ".angenommen")): os.remove(warte); print(ID, "angenommen"); sys.exit()
    time.sleep(5)
os.remove(warte); os.makedirs(os.path.join(D, "eingang"), exist_ok=True)
shutil.copy2(x.datei, os.path.join(D, "eingang", ID))
if not os.path.exists(EIN): open(EIN, "w").write(KOPF)
open(EIN, "a").write(f"| {ID} | {time.strftime('%F %T')} | {x.auftrag} | {x.datei} | {x.hinweis} | {inhalt(x.datei)} | {beschreibe(x.datei, x.modell) if x.beschreibe else '–'} | ungeprüft |\n")
print(ID, "ins Lager gelegt")
