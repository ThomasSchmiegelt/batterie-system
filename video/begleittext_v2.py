#!/usr/bin/env python3
"""Erzeugt video/begleittext_v2.md (DE) aus `pm.py kontext <BT>` + VER-018 / S14 Rev. 2 (nicht frei geschrieben).
KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf. Drehbuch: video/DREHBUCH_V2.md (BAT-DOC-13d v0.2)."""
import datetime, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SZ = [
    (0, "BT-000", "Prolog-Teaser (Gesamtsystem S14 Rev. 2)", "0 bis 6 s"),
    (1, "BT-100", "Zelle (LFP-Blade, 250s1p)", "6 bis 18 s"),
    (2, "BT-200", "Zellstack (2-Reihen-Schleife)", "18 bis 28 s"),
    (3, "BT-300", "Regelung (BMS & KiCad-Steuergeräte)", "28 bis 42 s"),
    (4, "BT-400", "Hochvolt-Verkabelung & Stromschienen", "42 bis 52 s"),
    (5, "BT-500", "Struktur, Gehäuse & Crash-Nachweis X3", "52 bis 66 s"),
    (6, "BT-600", "Kühlung oben/unten & Nachweis Elmer V4p", "66 bis 80 s"),
    (7, "BT-700", "Leistungseinheit S14 Rev. 2 (BT-710..794)", "80 bis 98 s"),
    (8, "BT-000", "Gesamtsystem: Rundflug & 10-Ebenen-Explosion", "98 bis 126 s"),
]

out = [
    "| Dok.-Nr. | BAT-DOC-13d-T | Version | 0.1 | Status | Entwurf |",
    "|---|---|---|---|---|---|",
    "| Titel | Abschlussvideo v2.0: Begleittext (DE, Stand S14 Rev. 2) | Ersteller | Gemini 4 Neon (KI) | Prüfer | – (Autor) |",
    "",
    f"> **KI-generiert** (Gemini 4 Neon, {datetime.date.today().isoformat()}). Automatisch erzeugt von `video/begleittext_v2.py` aus `python3 pm/pm.py kontext <BT>` und den freigegebenen S14-Rev.-2-Akten (`BL-2026-12-05-s14-rev2`). Im Video stehen nur „Thomas Schmiegelt“ und Bauteil-/Nachweiskürzel; dieser Text begleitet es.",
    "",
]

def get_kontext(bt):
    p = subprocess.run(["python3", str(ROOT / "pm/pm.py"), "kontext", bt], capture_output=True, text=True, cwd=ROOT)
    kf = ROOT / f"pm/gespraeche/kontext_{bt}.md"
    return kf.read_text(encoding="utf-8") if kf.exists() else p.stdout

for nr, bt, titel, zeit in SZ:
    k = get_kontext(bt)
    out += [f"## Szene {nr}: {bt} – {titel} ({zeit})", ""]
    m = re.search(r"## Ich bin\n(.*?)\n\n", k, re.S)
    if m:
        out += [m.group(1).strip(), ""]
    ents = [x for x in re.findall(r"### (ENT-\d+) (.*?)\n(Merkmal: .*?)\n", k) if not re.search(r"Variante: NMC\)", x[1])]
    if nr == 7:
        # Ergänze S14 Rev. 2 Leistungseinheit-Bauteile BT-710, BT-790..794
        for sub_bt in ("BT-710", "BT-790", "BT-791", "BT-792", "BT-793", "BT-794"):
            sk = get_kontext(sub_bt)
            for x in re.findall(r"### (ENT-\d+) (.*?)\n(Merkmal: .*?)\n", sk):
                if not re.search(r"Variante: NMC\)", x[1]) and x not in ents:
                    ents.append(x)
    if ents:
        out += ["Entscheidungen, die die Form bestimmen (Quelle: `pm/entscheidungen/`):", ""]
        for eid, etitle, mk in ents[:18]:
            out.append(f"- **{eid}** {etitle.split(' (')[0]}. {mk}")
        if len(ents) > 18:
            out.append(f"- *(+ {len(ents) - 18} weitere Akten im Register `docs/04_entscheidungen.md`)*")
    if nr == 3:
        out += ["", "Bild-im-Bild (Sek. 34–40): Reale 3D-KiCad-Platinen (CMU `e3` & BMS `e3c`/`bms.step`, `ENT-188/189`, `REQ-P15`)."]
    elif nr == 5:
        out += ["", "Bild-im-Bild (Sek. 57–64): OpenCourant-Seitencrash `X3` (`sim/mechanik/x3_crash_g5/verformung_LFP_a2.png`, `REQ-P14`, `ENT-151`)."]
    elif nr == 6:
        out += ["", "Bild-im-Bild (Sek. 70–78): Elmer-Temperaturfeld `V4p` beim Schnellladen 10 → 80 % in 20 min (`sim/kuehlung/k3_gesamt/k4_temperatur_LFP_P0_V4p.png`, `T_max = 35,6 °C ≤ 45 °C`, `REQ-P05/P09`)."]
    elif nr == 7:
        out += ["", "Nachweis S14 Rev. 2 (`cad/teilmontage/VER-018_ERGEBNIS.md`, freigegeben Autor 2026-12-05): Querhaube `BT-792` (`675 × 1 420 mm`), Packbreite exakt `1 430 mm`, Höhe `243,0 mm ≤ 244,8 mm`, 1 466 Teile, 63 SL3.2-Positionen, 0 neue reale Kollisionen, KiCad-Anschlussplan ERC 0 Fehler."]
    ra = re.search(r"## Anforderungen an mich \(Lastenheft\)\n(.*?)\n\n", k, re.S)
    if ra:
        out += ["", "Anforderungen:", "", ra.group(1).strip()]
    out.append("")

out += [
    "## Gestaltungsentscheidungen der KI (Darstellung, keine Auslegung)",
    "",
    "- Durchgehend ein einziges CAD-Modell (`cad/teilmontage/ergebnis_s14/pack_LFP.FCStd`, S14 Rev. 2, `1 449` gerenderte Körper + `17` virtuelle Freiraumkörper ausgeblendet).",
    "- `BMS_Platine` ersetzt durch die reale KiCad-STEP `sim/elektrik/e3c_bms_platine/bms.step`.",
    "- Querhaube `BT-792` halbtransparent (`Alpha 0,20`) und Packdeckel `BT-520` in Szene 6 vorübergehend transparent (`Alpha 0,16`) für freien Blick auf Kühlung und Leistungseinheit.",
    "- Stahl-Normschrauben (`BT-590__Stahl`, 145k Dreiecke) ausgeblendet, damit Innenteile klar bleiben.",
    "- Renderer: Blender Cycles CUDA (RTX 3090), `1920 × 1080`, `25 fps`, 126 s (`3 150` Bilder).",
    "",
    "---",
    f"*KI-generiert (Gemini 4 Neon, {datetime.date.today().isoformat()}). Status Entwurf. Freigabe nur durch den Autor.*",
]

dest = ROOT / "video/begleittext_v2.md"
dest.write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"begleittext_v2.md geschrieben ({len(out)} Zeilen)")
