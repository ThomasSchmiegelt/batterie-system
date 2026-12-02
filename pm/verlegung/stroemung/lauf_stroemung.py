#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-013: alle Zweigkabel als Stromlinien eines Potentialfelds mit Trassen (potential.py).
Aufruf: .venv/bin/python lauf_stroemung.py <aus_ordner>   (Umgebung STR_NUR=2,4  STR_GROB=2 (Netzstudie)  STR_TRASSE=0 (Referenz ohne Trassen)  STR_BILD=1 (phi je Kabel speichern))
Eingang: Raster/Terminals des S12d-Laufs (wie VER-012), Huelsenpaare (Position, Richtung) aus S12e (wege_ompl.json: gleiche Paarung wie OMPL, fuer gleiche Vergleichsgrundlage),
Reihenfolge wie S12d (laengste Luftlinie zuerst). Zweig 5/6: Dump unvollstaendig -> Diagnose vom Terminal-Anschluss, Kabel bleibt OFFEN. Radius wird nicht erzwungen, nur gemessen."""
import sys, os, json, time, math
import numpy as np
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
import potential as Q
P = Q.P
aus = sys.argv[1]; os.makedirs(aus, exist_ok=True)
B = "/home/cae/hermes/batterie/cad/teilmontage/"
RASTER = B + "ausgabe_s12d_plan/rp"; EWEGE = B + "ausgabe_s12e_plan/wege_ompl.json"; INNEN = B + "ausgabe_s12d_vor/p1i_LFP.json"
NUR = [int(x) for x in os.environ["STR_NUR"].split(",")] if os.environ.get("STR_NUR") else None
GROB = int(os.environ.get("STR_GROB", "1")); BILD = os.environ.get("STR_BILD", "0") == "1"
term = json.load(open(f"{RASTER}/terminals.json")); R = P.Raum(f"{RASTER}/raster.npz", term)
innen = json.load(open(INNEN))["innen_mm"]; ew = json.load(open(EWEGE))["kabel"]; STUFEN = P.stufen(); G0 = STUFEN[0][0]
# Geraeteoberkante: hoechste belegte Zelle im Innenraum (10 mm Rand zu Waenden und Deckel/Boden ausgenommen) - Annahme Opus: Kabelebene darueber
lo = np.ceil((np.array(innen[:3]) + 10 - R.o) / R.vox).astype(int); hi = np.floor((np.array(innen[3:]) - 10 - R.o) / R.vox).astype(int)
sub = R.occ[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2] + 1]; zi = np.where(sub.any((0, 1)))[0]; z_top = float(R.o[2] + R.vox * (lo[2] + zi.max()))
zdeckel = float(innen[5])
L = {k: float(np.linalg.norm(np.array(v["von"]["punkt"]) - np.array(v["nach"]["punkt"]))) for k, v in R.term.items()}
folge = sorted(R.term, key=lambda k: -L[k])
print("EINGANG raster", RASTER, "voxel", R.vox, "grob", GROB, "innen", innen, "z_geraet_top", z_top, "z_deckel", zdeckel, "k_trasse", Q.K_TRASSE, "kanal", Q.KANAL_BREITE_MM, "trasse_an", Q.TRASSE_AN,
      "glaettung", Q.GLAETTUNG_MM, "cg_rtol", Q.CG_RTOL, "g0", G0, "reihenfolge", folge, "huelsen aus", EWEGE, flush=True)
res = {}; T0 = time.time(); kt = {}
for k in folge:
    if NUR and k not in NUR: continue
    t = R.term[k]; D = t["D"]; t0 = time.time()
    ktz, tinfo = Q.trassen_k(R, innen, z_top, D, zdeckel)
    if str(k) in ew and ew[str(k)].get("ok"):
        w = ew[str(k)]; p0 = np.array(w["poly"][0]); p1 = np.array(w["poly"][-1]); d0 = Q.einheit(w["d0"]); d1 = Q.einheit(w["d1"]); diag = False
    else:                                                                    # Diagnose wie VER-012: Terminal-Anschluss, keine Drehlage -> nicht baubar
        p0, p1 = np.array(t["von"]["punkt"]), np.array(t["nach"]["punkt"]); d0, d1 = Q.einheit(t["von"]["richtung_innen"]), Q.einheit(t["nach"]["richtung_innen"]); diag = True
    def sphi(phi, S, dA, dB, k=k):
        if BILD: np.savez_compressed(f"{aus}/phi_{k}.npz", phi=np.nan_to_num(phi, nan=-1).astype(np.float16), S=S.astype(np.float16), origin=R.o, vox=R.vox, kz=ktz.astype(np.float16))
    info, voll, S = Q.weg_kabel(R, k, D, p0, d0, p1, d1, G0, ktz, schreibe_phi=sphi if not diag else None, f=GROB)
    info["trassen"] = tinfo; info["diagnose_terminal"] = diag
    if info["ok"] and not diag:
        res[str(k)] = dict(ok=True, ompl=True, stroemung=True, poly=[[round(float(x), 6) for x in q] for q in voll], D=D, R=float(P.FAK * D), stufe_R_fak=None, stufe_gerade_fak=G0,
                           d0=list(map(float, d0)), d1=list(map(float, d1)), potential=t["potential"], **{a: info[a] for a in ("laenge_mm", "abstand_max_mm", "R_plan_gemessen_mm", "glaettung_abw_mm", "S_min_mm", "sekunden")}, loeser=info["loeser"], stromlinie=info["stromlinie"], trassen=tinfo)
        Q.mask_melden(R, k, D, voll); print("Zweig", k, "OK", info["laenge_mm"], "mm, R", info["R_plan_gemessen_mm"], "mm, S_min", info["S_min_mm"], "mm,", info["sekunden"], "s, CG", info["loeser"]["cg_iter"], "Iter, Residuum", f'{info["loeser"]["residuum_rel"]:.1e}', flush=True)
    else:
        gr = info.get("grund")
        if diag and info.get("stromlinie", {}).get("grund") == "Auslass erreicht":
            gr = "Dump unvollstaendig (keine freie Kabelschuh-Drehlage): Strom findet vom Terminal-Anschluss einen Weg (Laenge Stromlinie roh, Radius nicht geprueft), aber ohne Drehlage nicht baubar"
        res[str(k)] = dict(ok=False, grund=gr, potential=t["potential"], sekunden=info["sekunden"], loeser=info.get("loeser"), stromlinie=info.get("stromlinie"), diagnose_terminal=diag)
        print("Zweig", k, "OFFEN", gr, info["sekunden"], "s", flush=True)
out = dict(variante="S12f Stroemung", voxel_mm=R.vox, grob=GROB, planer="Potentialfeld (CG) + RK4-Stromlinie", reihenfolge=[k for k in folge if not NUR or k in NUR], kabel=res, gesamt_s=round(time.time() - T0, 1),
           verlegt=sum(1 for v in res.values() if v["ok"]), laenge_summe_mm=round(sum(v.get("laenge_mm", 0) for v in res.values()), 1), z_geraet_top_mm=z_top, z_deckel_mm=zdeckel, trassen=tinfo)
json.dump(out, open(f"{aus}/wege_stroemung.json", "w"), indent=1)
os.system(f"cp {B}ausgabe_s12e_plan/lugdir_ompl.json {aus}/lugdir_stroemung.json")                   # gleiche Huelsenpaare wie S12e
print("GESAMT", out["verlegt"], "/", len(out["reihenfolge"]), "Laenge", out["laenge_summe_mm"], "gesamt", out["gesamt_s"], "s", flush=True)
