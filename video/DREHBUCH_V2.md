| Dok.-Nr. | BAT-DOC-13d | Version | 0.2 | Status | Freigegeben zur Umsetzung (Autor 2026-12-05: 1080p, mit PiP, Aufbau+Explosion ohne 7b, mit Teaser) |
|---|---|---|---|---|---|
| Titel | Drehbuch Abschlussvideo v2.0 – Durchgängig auf Endstand S14 Rev. 2 (`BT-000`, SL3.2) | Ersteller | Gemini 4 Neon (KI) | Prüfer | Autor (Vorgabe 2026-12-05) |

> **KI-generiert** (Gemini 4 Neon, 2026-12-05). Status Entwurf. Orientiert an `video/STORYBOARD.md` (BAT-DOC-13) und `video/szenen.py`, aber komplett neu aufgebaut auf **einem einzigen durchgängigen CAD-Modell** (`S14 Rev. 2`, Baseline `BL-2026-12-05-s14-rev2`, 1 466 Teile, 63 SL3.2-Positionen, 0 ohne Zuordnung).

---

## 1. Leitidee & Unterschied zu v1.4
In `abschluss.mp4` v1.4 stammten die Szenen 1–7 und 8 noch vom älteren Stand G5.9 (ohne DC/DC `BT-790`, ohne OBC `BT-791`, ohne Querhaube `BT-792`, ohne Grundrahmen `BT-793`, ohne modellierte HV-/NV-Leitungen `BT-794`); die neuen Stände waren als separate Workbench-Clips dazwischengeschnitten.

**Ziel von v2.0:**
- **100 % einheitliches Modell:** Von Sekunde 0 bis zum Schlussbild wird ausschließlich **S14 Rev. 2** (`pm/vorentwurf/BT-710/batterie_gesamt_S14/`, 46 `BT-*`-Äste + reale KiCad-Platine `bms.step`) gezeigt – keine Altstände (`G5.9`, `S5`, `S10`, `S11`, `S12`), kein Stilbruch.
- **Ein einheitlicher Look:** Durchgehend Blender EEVEE mit Materialfarben aus `cad/baukasten/farben.json`, weichen Schatten, ruhigem hellem Studio-Hintergrund und gezielt **halbtransparentem Deckel (`BT-520`) bzw. Querhaube (`BT-792`)** dort, wo der Blick ins Innere wichtig ist.
- **Bildregeln (Autor, streng eingehalten):**
  - Unten mittig steht dauerhaft nur **„Thomas Schmiegelt“**.
  - Im Bild erscheinen **keine Sätze** – erlaubt sind ausschließlich kurze IDs/Kürzel (`BT-…`, `REQ-…`, `ENT-…`, `VER-…`, SL3.2-Positionsnummern, Freigabe-Statuspunkte).
  - Alle Erklärungen stehen im synchronen **Sprecher-/Begleittext** (erzeugt aus `pm.py kontext <BT>` und den freigegebenen Akten).

---

## 2. Technische Rahmendaten (festgelegt Autor 2026-12-05)
| Parameter | Festlegung v2.0 |
|---|---|
| **Gesamtlänge** | **126 s** (`3 150` Bilder bei `25 fps`) – reines Aufbau- & Explosionsvideo mit Teaser, ohne 7b-Statusblock |
| **Auflösung** | **1920 × 1080 (Full-HD)**, 25 fps, H.264 CRF 18 |
| **Renderer** | **Blender EEVEE** (GPU, RTX 3090, 16 Samples, weiche Schatten + GTAO) |
| **CAD-Quelle** | Direkt `cad/teilmontage/ergebnis_s14/pack_LFP.FCStd` (S14 Rev. 2, 1 466 Teile, Werkstoff-Export `video/export_s14_v2.py` nach `/home/cae/cae_projekte/batterie_video/netz_S14_v2/`) + reale KiCad-BMS-Platine `sim/elektrik/e3c_bms_platine/bms.step` + KiCad-3D-Detail `elektronik3d/steuer` |
| **Simulations-PiP (oben rechts)** | Szene 5: Crash X3 (`sim/mechanik/x3_crash_g5/verformung_LFP_a2.png`); Szene 6: Kühlung Elmer V4p (`sim/kuehlung/k3_gesamt/k4_temperatur_LFP_P0_V4p.png`) |
| **Geschätzte Renderzeit** | ca. **20–30 min** (Full-HD EEVEE auf RTX 3090, pausierbar über Einzelbilder & `neustart_v2.sh`, Scope `hermes-batterie-video-v2`) |
| **Ausgabedateien** | `video/abschluss_v2.mp4`, `video/begleittext_v2.md` (Vorgänger `video/abschluss.mp4` v1.4 bleibt bis zur Freigabe unberührt) |

---

## 3. Szenenplan / Drehbuch (126 s, 3 150 Bilder @ 25 fps)

| Nr | Zeit [s] | Bilder | Baugruppe (`BT`) | Bildinhalt & Kamerafahrt | Einblendungen (nur Kürzel!) |
|---|---:|---:|---|---|---|
| **0** | **0–6** | 0–149 | `BT-000` (Teaser) | Fertiges Pack **S14 Rev. 2** im 3/4-Blick mit halbtransparenter Querhaube `BT-792` (DC/DC, Schaltbox, OBC sichtbar) → sanfter Schnitt/Rückbau auf 1 Einzelzelle links vorn. | `BT-000` |
| **1** | **6–18** | 150–449 | `BT-100` Zelle | Nahaufnahme **1 LFP-Blade-Zelle** (`681 × 90 × 14 mm`), ab Sek. 11 Einfahren der übrigen **249 Zellen** in 2 Reihen (`250s1p`). | `BT-100` |
| **2** | **18–28** | 450–699 | `BT-200` Zellstack | Zwischenlagen (`BT-220`) und unteres Wärmeleitpad (`BT-230`), Schwenk Richtung Heck (2-Reihen-Schleife). | `BT-200` |
| **3** | **28–42** | 700–1049 | `BT-300` BMS & KiCad | 14 CMUs (`BT-320`), Sensoren, Messleitungen und reale **KiCad-BMS-Platine** (`bms.step`); bei Sek. 34–40 Detail-PiP/Einschub der echten KiCad-3D-Platinen (`elektronik3d/steuer`). | `BT-300`, `BT-310`, `BT-320` |
| **4** | **42–52** | 1050–1299 | `BT-400` Verkabelung | Reihenverbinder (`BT-420`), Stromschienen (`BT-440`), HV-Hauptleitungen (`BT-430`) bis ins Packheck. | `BT-400`, `BT-430` |
| **5** | **52–66** | 1300–1649 | `BT-500` Struktur | Unterfahrschutz (`BT-550`), Wanne (`BT-510`), Seitenrahmen (`BT-540`), Querträger (`BT-530`), Dichtung (`BT-580`), Deckel (`BT-520`, blendet ab Sek. 63 auf transparent auf). **PiP oben rechts (Sek. 57–64):** Crash X3 (`verformung_LFP_a2.png`). | `BT-500`, `X3` |
| **6** | **66–80** | 1650–1999 | `BT-600` Kühlung | Kühlplatte unten & oben (`BT-610`), Verteiler/Sammler (`BT-620..665`). **PiP oben rechts (Sek. 70–78):** Elmer V4p Temperaturfeld (`k4_temperatur_LFP_P0_V4p.png`). | `BT-600`, `V4p` |
| **7** | **80–98** | 2000–2449 | `BT-710..794` **Leistungseinheit S14 Rev. 2** | Nahfahrt ans Packheck: 1) Grundrahmen `BT-793` (3-seitig auf `BT-540`), 2) Schaltbox `BT-710` (Schütze, `F2`, alle 6 OMPL-HV-Zweige, KiCad-BMS), 3) DC/DC `BT-790` (Pos. 1) & OBC `BT-791` (Pos. 2), 4) modellierte Leitungen `BT-794` & alle 5 Fahrzeugstecker auf `-x`, 5) **halbtransparente Querhaube `BT-792`** (`675 × 1 420 mm`, `H = 243,0 mm`). | `BT-793`, `BT-710`, `BT-790`, `BT-791`, `BT-794`, `BT-792` |
| **8** | **98–126** | 2450–3149 | `BT-000` Rundflug & Explosion | 98–107 s: 360°-Rundflug ums fertige S14-Rev.-2-Pack; 107–118 s: **10-Ebenen-Explosion** (inkl. Leistungseinheit auf Ebene 9 & Querhaube auf Ebene 10) mit Haltephase; 118–123 s: Zusammenfahren; 123–126 s: ruhiges Schlussstandbild. | `BT-000` |

---

## 4. Explosions-Ebenen für Szene 8 (neu für S14 Rev. 2)
Gegenüber `video/szenen.py` (G5.9) kommen für S14 Rev. 2 zwei saubere oberste Ebenen hinzu, damit DC/DC, OBC, Grundrahmen, Leitungen und Querhaube sich nie mit dem Packdeckel überlagern:

| Ebene | Höhe `z`-Versatz [mm] | Bauteile (`BT-*`) |
|---:|---:|---|
| 0 | 0 | `BT-550` Unterfahrschutz |
| 1 | +70 | `BT-510` Gehäusewanne |
| 2 | +140 | `BT-540` Seitenrahmen, `BT-530` Querträger, `BT-560` Befestigung |
| 3 | +210 | `BT-610` Kühlplatte unten (+ `BT-620..665` seitlich `+300..500 mm` in `+x`) |
| 4 | +260 | `BT-230` Wärmeleitpad unten |
| 5 | +330 | `BT-100` 250 Zellen, `BT-220` Zwischenlagen |
| 6 | +400 | `BT-3xx` BMS/CMU/Messleitungen, `BT-4xx` Verbinder/Stromschienen/HV-Hauptleitungen |
| 7 | +460 | `BT-230` Pad oben + `BT-610` Kühlplatte oben |
| 8 | +530 | `BT-520` Deckel, `BT-580` Dichtung, `BT-570` Druckausgleich |
| 9 | +630 | `BT-793` Grundrahmen, `BT-710..780` Schaltbox/Innenleben, `BT-790` DC/DC, `BT-791` OBC, `BT-794` Leitungen/Stecker |
| 10 | +760 | `BT-792` Querhaube (halbtransparent, schwebt klar über der gesamten Leistungseinheit) |

---

## 5. Umsetzungsplan (nach Freigabe Drehbuch)
1. **Geometrie-Export S14 Rev. 2 mit Werkstoffen** (`video/export_s14_v2.py` aus `cad/baukasten/` bzw. direkt `batterie_gesamt_S14/` + `bms.step`): saubere Materialzuordnung aus `cad/baukasten/farben.json` (Kupfer orange, HV-Kabel orange, Alu silber, Zellen blau/alu, Elektronik grün, Haube getönt transparent) – **0 Alt-STLs**.
2. **Blender-EEVEE-Skript `video/szenen_v2.py`:** Alle Szenen 0–8 in **einer einzigen Blender-Szene** (3 500 Frames, Einzelbilder nach `/home/cae/cae_projekte/batterie_video/v2_frames/`, `use_overwrite=False` → abbrech- und fortsetzbar).
3. **2D-Overlays & Schnitt `video/erzeuge_video_v2.sh`:**
   - Einbinden des KiCad-Platinen-Details (Szene 3), optional Elmer/FluidX3D-Kühlbild (Szene 6) und Crashbild X3 (Szene 5),
   - Einblenden der 2D-Kürzel (`BT-…`, SL3.2-Pos., Kette `VER-018`, Statuspunkte) via Pillow/ffmpeg exakt synchron zu den Frames,
   - Fußzeile „Thomas Schmiegelt“ durchgehend, Encodierung `video/abschluss_v2.mp4` (H.264, CRF 18).
4. **Begleittext `video/begleittext_v2.md`:** Automatisch erzeugt aus `pm.py kontext <BT>` + `ENT-236..253` + `VER-018`.
5. **Prüfung vor Freigabe:** Mindestens 10 Standbilder über alle Szenen 0–8 (inkl. Szene 3 KiCad, 7a S14-Querhaube, 7b Status, 8 Explosion) sichten, bevor `abschluss_v2.mp4` freigegeben wird.

---

## 6. Offene Fragen an den Autor vor dem Start
1. **Auflösung:** **1920 × 1080 (Full-HD)** (~25–35 min Renderzeit auf RTX 3090) oder **1280 × 720** (~12–18 min)?
2. **Bild-im-Bild Simulationen:** Sollen die vorhandenen Ergebnisbilder (**Elmer/FluidX3D-Kühlung** in Szene 6 und **Crash X3** in Szene 5) dezent oben rechts eingeblendet werden, oder soll das Video zu 100 % reines 3D-CAD bleiben?
3. **Szene 7b (SL3.2-Positionen & ASPICE-Statuspunkte):** Im neuen Gesamtvideo direkt integriert lassen (wie oben geplant, 140 s), oder lieber als kürzeres reines Aufbau- & Explosionsvideo (~110 s) ohne 7b?
4. **Prolog-Teaser (Sek. 0–6):** Gefällt dir der kurze Einstieg mit dem fertigen S14-Pack am Anfang (ideal für LinkedIn/Vorträge), oder lieber direkt mit der einzelnen Zelle beginnen?

---
*KI-generiert (Gemini 4 Neon, 2026-12-05). Status Entwurf. Freigabe nur durch den Autor.*
