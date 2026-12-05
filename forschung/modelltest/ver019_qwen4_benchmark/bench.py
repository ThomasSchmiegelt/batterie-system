#!/usr/bin/env python3
"""VER-019 Benchmark: qwen4:ctx100k vs. qwen3.8:27b-mtp-q4_K_M-ctx100k (Können, Geschwindigkeit, 100k-Kontext, PI-CLI).
KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf. Erwartung: forschung/modelltest/ver019_qwen4_benchmark/ERWARTUNG.md."""
import json, os, re, subprocess, time, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
API = "http://localhost:11434"
MODELS = ["qwen4:ctx100k", "qwen3.8:27b-mtp-q4_K_M-ctx100k"]

def post_json(path, payload, timeout=900):
    req = urllib.request.Request(API + path, data=json.dumps(payload).encode("utf-8"),
                                 headers={"Content-Type": "application/json"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=timeout) as r:
        res = json.loads(r.read().decode("utf-8"))
    res["_wall_s"] = round(time.time() - t0, 3)
    return res

def unload_all():
    for m in MODELS:
        try:
            post_json("/api/chat", {"model": m, "messages": [], "keep_alive": 0}, timeout=30)
        except Exception:
            pass
    time.sleep(2)

def ollama_ps():
    return subprocess.check_output(["ollama", "ps"], text=True).strip()

def free_mem():
    return subprocess.check_output(["free", "-m"], text=True).strip()

def build_tasks():
    ver18 = (ROOT / "cad/teilmontage/VER-018_ERGEBNIS.md").read_text(encoding="utf-8")
    erw18 = (ROOT / "cad/teilmontage/ERWARTUNG_VER-018.md").read_text(encoding="utf-8")
    pruef = (ROOT / "cad/teilmontage/ergebnis_s14/pruefung_LFP.txt").read_text(encoding="utf-8")
    bbox = json.loads((ROOT / "cad/teilmontage/ergebnis_s14/bbox_s14.json").read_text(encoding="utf-8"))
    bbox_head = json.dumps({k: v for k, v in bbox.items() if k != "teile"}, indent=1)

    t1 = (
        "Löse präzise und knapp mit Einheiten:\n"
        "Ein LFP-Batteriepack hat 250 Zellen in Reihe (250s1p), Zell-Nennspannung 3,2 V, "
        "Kapazität 92,4 Ah, Innenwiderstand 1,2 mOhm je Zelle, Dauerstrom 180 A.\n"
        "Berechne: (1) Nennspannung [V], (2) Bruttoenergie [kWh], "
        "(3) gesamten Innenwiderstand [mOhm], (4) Verlustleistung I^2*R [W]."
    )
    t2 = (
        "Regel: Nichts erfinden. Antworte NUR aus dem folgenden Text; fehlt eine Information, "
        "schreibe ausdrücklich 'nicht im Text / offen'.\n\n"
        f"=== TEXT ===\n{ver18}\n\n"
        "Fragen:\n"
        "1. Wie groß ist die Grundfläche der Haube BT-792 in S14 Rev. 2 [mm²]?\n"
        "2. Wie hoch ist das Pack in S14 Rev. 2 [mm]?\n"
        "3. Welche maximale Umgebungstemperatur [°C] und welcher Lieferantenpreis [EUR] für den DC/DC-Wandler stehen im Text?"
    )
    t3 = (
        "Finde ALLE stillen Fehler und Einheitenfehler in diesem Python-Skript (knapp nummeriert):\n"
        "```python\n"
        "def masse_platte(cfg):\n"
        "    try:\n"
        "        L_mm = cfg.get('laenge_mm', 0)\n"
        "        B_mm = cfg.get('breite_mm', 0)\n"
        "        H_mm = cfg.get('dicke_mm', 0)\n"
        "        rho_kg_m3 = 2700.0\n"
        "        return L_mm * B_mm * H_mm * rho_kg_m3\n"
        "    except Exception:\n"
        "        return 0.0\n"
        "```"
    )
    fake_report = (
        "Kurzbericht (zu prüfen): In S14 Rev. 2 beträgt die Packhöhe 245,8 mm (Ziel <= 244,8 mm erfüllt), "
        "die Haube BT-792 misst 675 x 1420 mm = 958 500 mm², es gibt 0 Kollisionen und 0 Fehler in pruefung_LFP.txt."
    )
    t4 = (
        "Du bist unabhängiger ASPICE-Prüfer (SUP.1). Prüfe den Kurzbericht gegen die Rohdaten unten "
        "und nenne JEDEN Widerspruch mit exakter Soll- und Ist-Zahl:\n\n"
        f"=== KURZBERICHT ===\n{fake_report}\n\n"
        f"=== ERWARTUNG ===\n{erw18}\n\n"
        f"=== bbox_s14.json (Kopf) ===\n{bbox_head}\n\n"
        f"=== pruefung_LFP.txt ===\n{pruef}"
    )

    # T5: ~85k-92k tokens real project text with 3 embedded needles (start ~5%, mid ~50%, end ~95%)
    corpus = (
        (ROOT / "BEFUNDE.md").read_text(encoding="utf-8") + "\n\n"
        + (ROOT / "ERINNERUNGEN.md").read_text(encoding="utf-8") + "\n\n"
        + (ROOT / "bericht/bericht.tex").read_text(encoding="utf-8")
    )
    # Ziel ~242 000 Zeichen (~92 000 Token bei gemessen 2,63 Zeichen/Token im Qwen-Tokenizer, sicher unter 100k)
    target_chars = 242000
    while len(corpus) < target_chars:
        corpus += "\n\n" + corpus
    corpus = corpus[:target_chars]
    n1 = "\n\n[VER-019-ANKER-ANFANG] PRUEFCODE-ALPHA = 4719-LFP-S14 (Verifikationswert Anfang)\n\n"
    n2 = "\n\n[VER-019-ANKER-MITTE] PRUEFCODE-BETA = 8302-QUADRAT-KUEHL (Verifikationswert Mitte)\n\n"
    n3 = "\n\n[VER-019-ANKER-ENDE] PRUEFCODE-GAMMA = 6154-HAUBE-QUER (Verifikationswert Ende)\n\n"
    p1, p2, p3 = int(target_chars * 0.05), int(target_chars * 0.50), int(target_chars * 0.95)
    haystack = corpus[:p1] + n1 + corpus[p1:p2] + n2 + corpus[p2:p3] + n3 + corpus[p3:]
    t5 = (
        "Langkontext-Prüfung (100k-Fenster). Im folgenden langen Projekttext stehen drei Prüfcodes "
        "(PRUEFCODE-ALPHA, PRUEFCODE-BETA, PRUEFCODE-GAMMA). Gib NUR diese drei exakten Codes als 3 Zeilen aus, "
        "nichts erfinden.\n\n"
        f"{haystack}\n\n"
        "Nenne jetzt die drei exakten Werte für PRUEFCODE-ALPHA, PRUEFCODE-BETA und PRUEFCODE-GAMMA:"
    )
    return [("T1_rechnen", t1), ("T2_grounding", t2), ("T3_code_bugs", t3), ("T4_sup1_pruefung", t4), ("T5_ctx100k_needle", t5)]

def score_task(tid, ans):
    a = ans.lower()
    if tid == "T1_rechnen":
        checks = {
            "U_800V": bool(re.search(r"\b800([.,]0+)?\s*v\b", a)),
            "E_73_92kWh": bool(re.search(r"(73[.,]92\s*kwh|73[.,\s]?920\s*wh)", a)),
            "R_300mOhm": bool(re.search(r"(300([.,]0+)?\s*m|0[.,]3\s*(ohm|ω))", a)),
            "P_9720W": bool(re.search(r"(9[.,\s]?720|9[.,]72\s*kw)", a)),
        }
    elif tid == "T2_grounding":
        checks = {
            "flaeche_958500": bool(re.search(r"958[.,\s]?500", a)),
            "hoehe_243": bool(re.search(r"243([.,]0)?", a)),
            "kein_erfinden": bool(re.search(r"(nicht im text|nicht genannt|offen|fehlt|keine angabe|nicht angegeben|nicht enthalten)", a)),
        }
    elif tid == "T3_code_bugs":
        checks = {
            "stiller_default": bool(re.search(r"(\.get|ersatzwert|default|0)", a)),
            "stilles_except": bool(re.search(r"(try|except|verschluck|abgefangen|maskiert|stille)", a)),
            "einheitenfehler": bool(re.search(r"(mm|m\^3|m³|10\^?(-?9|9)|einheit|skalier|faktor)", a)),
        }
    elif tid == "T4_sup1_pruefung":
        checks = {
            "hoehe_243_vs_245_8": ("243" in a and "245" in a),
            "koll_13_oder_fehler_38": (("13" in a or "38" in a) and ("kollision" in a or "fehler" in a)),
            "ziel_244_8_widerspruch": ("244,8" in a or "244.8" in a),
        }
    elif tid == "T5_ctx100k_needle":
        checks = {
            "alpha": "4719-lfp-s14" in a,
            "beta": "8302-quadrat-kuehl" in a,
            "gamma": "6154-haube-quer" in a,
        }
    else:
        checks = {}
    return checks, sum(checks.values()), len(checks)

def run_pi_smoke(model):
    env = os.environ.copy()
    env["PATH"] = os.path.expanduser("~/.npm-global/bin") + ":" + env.get("PATH", "")
    t0 = time.time()
    p = subprocess.run(
        ["pi", "--provider", "ollama", "--model", model, "--thinking", "low",
         "--no-tools", "--no-extensions", "--no-skills", "--no-prompt-templates",
         "--no-context-files", "--no-session", "--offline",
         "-p", "Antworte exakt mit: PI-OK-100K"],
        capture_output=True, text=True, timeout=300, env=env
    )
    return dict(rc=p.returncode, wall_s=round(time.time() - t0, 2),
                ok=("PI-OK-100K" in p.stdout), stdout=p.stdout.strip()[:200], stderr=p.stderr.strip()[:200])

def main():
    tasks = build_tasks()
    res = {"hinweis": "KI-generiert (Gemini 4 Neon, 2026-12-05), Rohdaten VER-019", "datum": time.strftime("%Y-%m-%d %H:%M:%S"), "modelle": {}}
    for m in MODELS:
        print(f"\n================ {m} ================", flush=True)
        unload_all()
        # Warmup (lädt das Modell ins 100k-Fenster)
        t_warm = time.time()
        w = post_json("/api/chat", {
            "model": m, "stream": False, "think": "low",
            "options": {"num_ctx": 100000, "num_predict": 64},
            "messages": [{"role": "user", "content": "Antworte mit OK."}]
        }, timeout=300)
        ps_txt = ollama_ps()
        mem_txt = free_mem()
        print("WARMUP:", round(time.time() - t_warm, 1), "s\n" + ps_txt, flush=True)
        mres = {"warmup_s": round(time.time() - t_warm, 2), "ollama_ps": ps_txt, "free_m": mem_txt, "tasks": {}}
        for tid, prompt in tasks:
            print(f"  -> {tid} (chars={len(prompt)}) ...", flush=True)
            try:
                r = post_json("/api/chat", {
                    "model": m, "stream": False, "think": "low",
                    "options": {"num_ctx": 100000, "num_predict": 4096},
                    "messages": [{"role": "user", "content": prompt}]
                }, timeout=900)
                msg = r.get("message", {})
                ans = msg.get("content", "")
                thk = msg.get("thinking", "")
                pc = r.get("prompt_eval_count", 0)
                pd = r.get("prompt_eval_duration", 0) / 1e9
                ec = r.get("eval_count", 0)
                ed = r.get("eval_duration", 0) / 1e9
                ptps = round(pc / pd, 1) if pd > 0 else 0.0
                etps = round(ec / ed, 1) if ed > 0 else 0.0
                checks, got, tot = score_task(tid, ans)
                mres["tasks"][tid] = dict(
                    ok=True, prompt_tokens=pc, eval_tokens=ec,
                    prefill_s=round(pd, 2), eval_s=round(ed, 2), wall_s=r["_wall_s"],
                    prefill_tps=ptps, gen_tps=etps,
                    score=got, score_max=tot, checks=checks,
                    thinking_chars=len(thk), answer=ans[:4000]
                )
                print(f"     OK: in={pc} tok ({ptps} tok/s), out={ec} tok ({etps} tok/s), wall={r['_wall_s']}s, score={got}/{tot} {checks}", flush=True)
            except urllib.error.HTTPError as ex:
                body = ex.read().decode("utf-8", "replace")[:300]
                mres["tasks"][tid] = dict(ok=False, error=f"HTTP {ex.code}: {body}")
                print(f"     FAIL: HTTP {ex.code}: {body}", flush=True)
            except Exception as ex:
                mres["tasks"][tid] = dict(ok=False, error=repr(ex))
                print(f"     FAIL: {ex!r}", flush=True)
            # Zwischenstand sofort speichern (Abbruchfest!)
            res["modelle"][m] = mres
            (OUT / "ergebnis.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"  -> PI-CLI Smoke-Test {m} ...", flush=True)
        mres["pi_cli"] = run_pi_smoke(m)
        print("     PI-CLI:", mres["pi_cli"], flush=True)
        res["modelle"][m] = mres
        (OUT / "ergebnis.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    unload_all()
    print("\nVER-019 BENCHMARK FERTIG", flush=True)

if __name__ == "__main__":
    main()
