#!/usr/bin/env python3
"""Erzeugt Vergleichsgrafik VER-019 (qwen4:ctx100k vs qwen3.8:27b-mtp-q4_K_M-ctx100k) aus ergebnis.json mit Zielband und Lesehilfe.
KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf."""
import json
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
D = json.load(open(OUT / "ergebnis.json", encoding="utf-8"))
MODS = list(D["modelle"].keys())
LABELS = ["qwen4:ctx100k\n(56.4B MoE, 36 GB)", "qwen3.8:27b-ctx100k\n(27.3B dense, 17 GB)"]
TASKS = ["T1_rechnen", "T2_grounding", "T3_code_bugs", "T4_sup1_pruefung", "T5_ctx100k_needle"]
TNAMES = ["T1\nRechnen", "T2\nGrounding", "T3\nCode-Bugs", "T4\nSUP.1", "T5\n100k-Needle"]

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16.5, 5.6))
x = np.arange(len(TASKS)); w = 0.36
cols = ["#2e8b57", "#3b6ea5"]

# 1. Geschwindigkeit Generierung [tok/s]
max_tps = 0
for i, m in enumerate(MODS):
    vals = [D["modelle"][m]["tasks"].get(t, {}).get("gen_tps", 0) for t in TASKS]
    max_tps = max(max_tps, max(vals + [0]))
    bars = ax1.bar(x + (i - 0.5) * w, vals, w, label=LABELS[i], color=cols[i], edgecolor="k", zorder=3)
    for b, v in zip(bars, vals):
        ax1.text(b.get_x() + b.get_width() / 2, v + max(1.0, max_tps * 0.015), f"{v:.1f}", ha="center", va="bottom", fontsize=8.0, weight="bold")
ylim_tps = max(60, max_tps * 1.42)
ax1.axhspan(15, ylim_tps, color="#d9f2d9", alpha=0.4, zorder=0)
ax1.axhline(15, color="darkgreen", ls="--", lw=1.2, zorder=2, label="Zielband flüssig ≥ 15 tok/s")
ax1.set_ylim(0, ylim_tps)
ax1.set_xticks(x); ax1.set_xticklabels(TNAMES, fontsize=8.5)
ax1.set_ylabel("Generierung [tok/s]"); ax1.set_title("Ausgabegeschwindigkeit [tok/s]")
ax1.grid(axis="y", alpha=0.3); ax1.legend(fontsize=7.6, loc="upper right", framealpha=0.92)

# 2. Wanduhrzeit je Aufgabe [s]
max_wall = max([D["modelle"][m]["tasks"].get(t, {}).get("wall_s", 0) for m in MODS for t in TASKS] + [1])
for i, m in enumerate(MODS):
    vals = [D["modelle"][m]["tasks"].get(t, {}).get("wall_s", 0) for t in TASKS]
    bars = ax2.bar(x + (i - 0.5) * w, vals, w, label=LABELS[i], color=cols[i], edgecolor="k", zorder=3)
    for b, v in zip(bars, vals):
        ax2.text(b.get_x() + b.get_width() / 2, v + max_wall * 0.015, f"{v:.0f}s", ha="center", va="bottom", fontsize=8.0, weight="bold")
ax2.set_ylim(0, max_wall * 1.18)
ax2.set_xticks(x); ax2.set_xticklabels(TNAMES, fontsize=8.5)
ax2.set_ylabel("Gesamtdauer (inkl. Prefill/Thinking) [s]"); ax2.set_title("Wanduhrzeit je Aufgabe [s]")
ax2.grid(axis="y", alpha=0.3); ax2.legend(fontsize=7.6, loc="upper left")

# 3. Können (Score in %)
for i, m in enumerate(MODS):
    pcts = []
    raws = []
    for t in TASKS:
        td = D["modelle"][m]["tasks"].get(t, {})
        s, sm = td.get("score", 0), td.get("score_max", 1)
        pcts.append(100.0 * s / sm if sm else 0)
        raws.append(f"{s}/{sm}")
    bars = ax3.bar(x + (i - 0.5) * w, pcts, w, label=LABELS[i], color=cols[i], edgecolor="k", zorder=3)
    for b, v, r in zip(bars, pcts, raws):
        ax3.text(b.get_x() + b.get_width() / 2, v + 2.5, r, ha="center", va="bottom", fontsize=8.2, weight="bold")
ax3.axhspan(80, 105, color="#d9f2d9", alpha=0.45, zorder=0)
ax3.axhline(80, color="darkgreen", ls="--", lw=1.2, zorder=2, label="Zielband ≥ 80 %")
ax3.set_ylim(0, 118); ax3.set_xticks(x); ax3.set_xticklabels(TNAMES, fontsize=8.5)
ax3.set_ylabel("Erfüllung [%]"); ax3.set_title("Können (Prüfpunkte bestanden)")
ax3.grid(axis="y", alpha=0.3); ax3.legend(fontsize=7.8, loc="lower right")

# Titel dynamisch aus Rohdaten
s0 = sum(D["modelle"][MODS[0]]["tasks"].get(t, {}).get("score", 0) for t in TASKS)
m0 = sum(D["modelle"][MODS[0]]["tasks"].get(t, {}).get("score_max", 0) for t in TASKS)
s1 = sum(D["modelle"][MODS[1]]["tasks"].get(t, {}).get("score", 0) for t in TASKS)
m1 = sum(D["modelle"][MODS[1]]["tasks"].get(t, {}).get("score_max", 0) for t in TASKS)
fig.suptitle(f"VER-019 Benchmark lokal (100k Kontext, thinking=low): qwen4:ctx100k ({s0}/{m0}) vs. qwen3.8:27b-ctx100k ({s1}/{m1})", fontsize=12, weight="bold")
fig.text(0.01, 0.008, "KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf. Lesehilfe: Links Ausgabegeschwindigkeit (grünes Band ≥ 15 tok/s), Mitte Gesamtdauer inkl. Prefill, rechts bestandene Prüfpunkte (grünes Band ≥ 80 %). Quelle: ver019_qwen4_benchmark/ergebnis.json.", fontsize=8.2, color="#444")
fig.tight_layout(rect=(0, 0.03, 1, 0.93))
fig.savefig(OUT / "benchmark_qwen4_vs_qwen38.png", dpi=115)
print("benchmark_qwen4_vs_qwen38.png geschrieben")
