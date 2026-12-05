#!/usr/bin/env python3
"""K6 (VER-020b): 3D-Thermikrechnung in Elmer FEM für DC/DC (BT-790, 300 W) und OBC (BT-791, 580 W / 1160 W).
1) Bekannte analytische 1D-Lösung zuerst (AGENTS.md Regel 4),
2) 3D-Kühlböden mit lokalisierten Verlustleistungszonen (E5/E6) auf 2 Netzstufen (grob + fein),
3) Export von ergebnis.json und 3D-Wärmebildern mit Zielband & Lesehilfe.
KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf. Erwartung: ERWARTUNG.md."""
import json, math, os, subprocess, time
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
WORK = HERE / "elmer_work"
WORK.mkdir(parents=True, exist_ok=True)

# Material- und Randwerte (Einheiten im Namen, AGENTS.md Regel 5)
K_AL_W_MK = 160.0        # Alu 6005 (W32)
RHO_AL_KG_M3 = 2700.0
CP_AL_J_KGK = 900.0
H_COOL_W_M2K = 2500.0    # Wasser-Glykol-Mäander (Annahme nach K2/W56)
T_COOL_C = 45.0          # REQ-P08 Auslegungsgrenze
TIM_D_M = 0.001          # 1,0 mm Wärmeleitpad
TIM_K_W_MK = 3.0         # 3,0 W/(m·K)
T_LIMIT_CASE_C = 105.0   # Zielgrenze Bauteil-Gehäuse (SiC/Magnetik konservativ)

def make_structured_box_msh(msh_path: Path, L_m, B_m, H_m, nx, ny, nz):
    """Erzeugt ein exakt strukturiertes Hexaeder-Netz in Gmsh-MSH-v2-Format (0 Geometriefehler, 100 % reproduzierbar).
    Physical Surfaces: 1 = Bottom (z=0, Kühlkanal), 2 = Top (z=H, Wärmequellen), 3 = Sides. Physical Volume: 10 = Alu."""
    xs = np.linspace(0.0, L_m, nx + 1)
    ys = np.linspace(0.0, B_m, ny + 1)
    zs = np.linspace(0.0, H_m, nz + 1)
    nid = lambda i, j, k: 1 + i + (nx + 1) * (j + (ny + 1) * k)

    lines = ["$MeshFormat\n2.2 0 8\n$EndMeshFormat\n"]
    n_nodes = (nx + 1) * (ny + 1) * (nz + 1)
    lines.append(f"$Nodes\n{n_nodes}\n")
    for k in range(nz + 1):
        for j in range(ny + 1):
            for i in range(nx + 1):
                lines.append(f"{nid(i,j,k)} {xs[i]:.6f} {ys[j]:.6f} {zs[k]:.6f}\n")
    lines.append("$EndNodes\n")

    elems = []
    eid = 1
    # Bottom (phys 1) & Top (phys 2) quads (type 3)
    for j in range(ny):
        for i in range(nx):
            elems.append(f"{eid} 3 2 1 1 {nid(i,j,0)} {nid(i+1,j,0)} {nid(i+1,j+1,0)} {nid(i,j+1,0)}\n"); eid += 1
            elems.append(f"{eid} 3 2 2 2 {nid(i,j,nz)} {nid(i+1,j,nz)} {nid(i+1,j+1,nz)} {nid(i,j+1,nz)}\n"); eid += 1
    # Hexahedra (type 5, phys 10)
    for k in range(nz):
        for j in range(ny):
            for i in range(nx):
                n0, n1, n2, n3 = nid(i,j,k), nid(i+1,j,k), nid(i+1,j+1,k), nid(i,j+1,k)
                n4, n5, n6, n7 = nid(i,j,k+1), nid(i+1,j,k+1), nid(i+1,j+1,k+1), nid(i,j+1,k+1)
                elems.append(f"{eid} 5 2 10 10 {n0} {n1} {n2} {n3} {n4} {n5} {n6} {n7}\n"); eid += 1

    lines.append(f"$Elements\n{len(elems)}\n")
    lines.extend(elems)
    lines.append("$EndElements\n")
    msh_path.write_text("".join(lines), encoding="utf-8")
    return n_nodes, nx * ny * nz

def run_elmer_case(case_dir: Path, L_m, B_m, H_m, nx, ny, nz, heat_expr_matc: str):
    """Baut Gmsh-Netz, konvertiert via ElmerGrid, löst 3D-Wärmeleitung mit ElmerSolver, liest Knoten-Temperaturen aus VTU."""
    case_dir.mkdir(parents=True, exist_ok=True)
    msh = case_dir / "box.msh"
    n_nodes, n_hex = make_structured_box_msh(msh, L_m, B_m, H_m, nx, ny, nz)

    subprocess.run(["ElmerGrid", "14", "2", "box.msh", "-out", "mesh"], cwd=case_dir, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    sif = f"""Header
  CHECK KEYWORDS Warn
  Mesh DB "." "mesh"
  Include Path ""
  Results Directory "."
End

Simulation
  Max Output Level = 4
  Coordinate System = Cartesian 3D
  Simulation Type = Steady state
  Steady State Max Iterations = 1
  Post File = "case.vtu"
End

Body 1
  Target Bodies(1) = 10
  Equation = 1
  Material = 1
End

Equation 1
  Active Solvers(1) = 1
End

Solver 1
  Equation = Heat Equation
  Procedure = "HeatSolve" "HeatSolver"
  Variable = Temperature
  Exec Solver = Always
  Linear System Solver = Iterative
  Linear System Iterative Method = BiCGStab
  Linear System Max Iterations = 1000
  Linear System Convergence Tolerance = 1.0e-10
  Linear System Preconditioning = ILU0
  Steady State Convergence Tolerance = 1.0e-6
End

Material 1
  Name = "Alu6005"
  Heat Conductivity = {K_AL_W_MK}
  Density = {RHO_AL_KG_M3}
  Heat Capacity = {CP_AL_J_KGK}
End

Boundary Condition 1
  Name = "Kuehlboden"
  Target Boundaries(1) = 1
  Heat Transfer Coefficient = {H_COOL_W_M2K}
  External Temperature = {T_COOL_C}
End

Boundary Condition 2
  Name = "Waermequellen"
  Target Boundaries(1) = 2
  Heat Flux = Variable Coordinate
    Real MATC "{heat_expr_matc}"
End
"""
    (case_dir / "case.sif").write_text(sif, encoding="utf-8")
    p = subprocess.run(["ElmerSolver", "case.sif"], cwd=case_dir, check=True, capture_output=True, text=True)
    if "ELMER SOLVER FINISHED" not in p.stdout:
        raise RuntimeError(f"ElmerSolver nicht sauber beendet in {case_dir}")

    # VTU parsen (ASCII/base64 via meshio oder direkt mit xml/struct — nutze Python-Auswertung über Elmer-SaveData oder VTU)
    vtu_files = sorted(case_dir.rglob("case*.vtu"))
    if not vtu_files:
        raise RuntimeError(f"Keine VTU-Datei in {case_dir}")
    # Elmer schreibt ASCII-VTU wenn nicht binary; alternativ direkt SaveScalars oder VTU lesen
    return parse_vtu_top_slice(vtu_files[-1], L_m, B_m, H_m, nx, ny, nz), n_nodes, n_hex

def parse_vtu_top_slice(vtu_path: Path, L_m, B_m, H_m, nx, ny, nz):
    """Liest Koordinaten und Temperature aus Elmers VTU (unterstützt ASCII und appended binary)."""
    import base64, struct, xml.etree.ElementTree as ET
    raw = vtu_path.read_bytes()
    marker = b"<AppendedData"
    if marker in raw:
        xml_part = raw[:raw.index(marker)] + b"</VTKFile>"
        app_part = raw[raw.index(marker):]
        us = app_part.index(b"_") + 1
        app_bytes = app_part[us:]
    else:
        xml_part = raw
        app_bytes = b""
    root = ET.fromstring(xml_part)
    piece = root.find(".//Piece")
    npts = int(piece.attrib["NumberOfPoints"])

    def read_da(da):
        fmt = da.attrib.get("format", "ascii")
        tp = da.attrib.get("type", "Float64")
        dt = np.float64 if tp == "Float64" else (np.float32 if tp == "Float32" else np.int32)
        if fmt == "ascii":
            return np.fromstring(da.text.strip(), sep=" ", dtype=dt)
        elif fmt == "appended":
            off = int(da.attrib["offset"])
            # Header = 4-byte uint32 byte-length (oder base64)
            enc = root.find(".//AppendedData").attrib.get("encoding", "raw") if root.find(".//AppendedData") is not None else "raw"
            if enc == "raw" or b"encoding=\"raw\"" in raw:
                nbytes = struct.unpack("<I", app_bytes[off:off+4])[0]
                return np.frombuffer(app_bytes[off+4:off+4+nbytes], dtype=dt)
            else:
                # base64
                raise RuntimeError("Unerwartete VTU-Codierung")
        elif fmt == "binary":
            dec = base64.b64decode(da.text.strip())
            nbytes = struct.unpack("<I", dec[:4])[0]
            return np.frombuffer(dec[4:4+nbytes], dtype=dt)
        raise RuntimeError(f"Unbekanntes VTU-Format: {fmt}")

    pts = read_da(piece.find("./Points/DataArray")).reshape(npts, 3)
    temp = None
    for da in piece.findall("./PointData/DataArray"):
        if da.attrib.get("Name", "").lower() == "temperature":
            temp = read_da(da)
            break
    if temp is None:
        raise RuntimeError("Kein Temperature-Feld in VTU gefunden!")

    # Top-Oberfläche (z ≈ H_m) & Bottom (z ≈ 0)
    top_mask = np.abs(pts[:, 2] - H_m) < 1e-6
    bot_mask = np.abs(pts[:, 2]) < 1e-6
    pt_top = pts[top_mask]
    t_top = temp[top_mask]
    # In geordnetes 2D-Gitter (ny+1, nx+1) sortieren
    order = np.lexsort((np.round(pt_top[:, 0], 6), np.round(pt_top[:, 1], 6)))
    X = pt_top[order, 0].reshape(ny + 1, nx + 1) * 1000.0
    Y = pt_top[order, 1].reshape(ny + 1, nx + 1) * 1000.0
    T = t_top[order].reshape(ny + 1, nx + 1)
    return dict(
        X_mm=X, Y_mm=Y, T_top_C=T,
        T_min_C=float(temp.min()), T_max_C=float(temp.max()),
        T_bot_mean_C=float(temp[bot_mask].mean()),
        T_top_mean_C=float(t_top.mean()),
    )

def matc_rect_sum(zones):
    """Erzeugt MATC-Ausdruck für stückweise konstante Flächenwärmeströme q'' [W/m²] auf Rechtecken (x0,x1,y0,y1) in m."""
    terms = []
    for z in zones:
        x0, x1, y0, y1 = [v / 1000.0 for v in z["rect_mm"]]
        area = (x1 - x0) * (y1 - y0)
        q = z["P_W"] / area
        # MATC: Bedingung (tx(0)>=x0)*(tx(0)<=x1)*(tx(1)>=y0)*(tx(1)<=y1)*q
        terms.append(f"((tx(0)>={x0:.6f})*(tx(0)<={x1:.6f})*(tx(1)>={y0:.6f})*(tx(1)<={y1:.6f})*{q:.2f})")
    return " + ".join(terms)

def plot_thermal_card(out_png: Path, title: str, fld: dict, zones: list, t_case_max: float, p_tot_W: float, subtitle: str):
    fig, ax = plt.subplots(figsize=(9.2, 5.8))
    vmin = T_COOL_C
    vmax = float(fld["T_max_C"]) + 0.5
    levels = np.linspace(vmin, vmax, 30)
    cf = ax.contourf(fld["X_mm"], fld["Y_mm"], fld["T_top_C"], levels=levels, cmap="inferno")
    cb = fig.colorbar(cf, ax=ax, pad=0.02)
    cb.set_label("Kühlboden-Oberfläche T [°C]", fontsize=10)
    for z in zones:
        x0, x1, y0, y1 = z["rect_mm"]
        rect = plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec="cyan", lw=2.0, ls="--")
        ax.add_patch(rect)
        ax.text((x0 + x1) / 2, (y0 + y1) / 2, f"{z['name']}\n{z['P_W']:.0f} W", ha="center", va="center",
                color="white", fontsize=8.8, weight="bold", bbox=dict(boxstyle="round,pad=0.22", fc="black", alpha=0.62, ec="none"))
    ax.set_aspect("equal")
    ax.set_xlabel("x [mm]"); ax.set_ylabel("y [mm]")
    status = "PASS" if t_case_max <= T_LIMIT_CASE_C else "GRENZFALL > 105 °C"
    ax.set_title(f"{title} ({p_tot_W:.0f} W) | T_Boden max = {fld['T_max_C']:.1f} °C | T_Case max = {t_case_max:.1f} °C (Ziel ≤ {T_LIMIT_CASE_C:.0f} °C: {status})",
                 fontsize=9.2, weight="bold", pad=10)
    fig.text(0.015, 0.012,
             f"KI-generiert (Gemini 4 Neon, 2026-12-05), Entwurf. {subtitle}\n"
             f"Lesehilfe: Gelb/hell = wärmste Zone (unter SiC/Trafo); gestrichelt = Verlustzonen; Ziel T_Case ≤ {T_LIMIT_CASE_C:.0f} °C (T_Kühl = {T_COOL_C:.0f} °C).",
             fontsize=7.8, color="#333")
    fig.tight_layout(rect=(0.01, 0.06, 0.99, 0.96))
    fig.savefig(out_png, dpi=130)
    plt.close(fig)
    print(f"Grafik gespeichert: {out_png}")

def main():
    print(f"Eingangswerte K6: k_Al={K_AL_W_MK} W/(mK), h={H_COOL_W_M2K} W/(m²K), T_cool={T_COOL_C} °C, TIM={TIM_D_M*1000} mm / {TIM_K_W_MK} W/(mK)", flush=True)
    res = {"hinweis": "KI-generiert (Gemini 4 Neon, 2026-12-05), Rohdaten K6 / VER-020b", "eingaben": {
        "k_Al_W_mK": K_AL_W_MK, "h_cool_W_m2K": H_COOL_W_M2K, "T_cool_C": T_COOL_C,
        "TIM_d_mm": TIM_D_M * 1000.0, "TIM_k_W_mK": TIM_K_W_MK, "T_limit_case_C": T_LIMIT_CASE_C
    }}

    # 1. Bekannte analytische 1D-Lösung (AGENTS.md Regel 4)
    q_ref = 20000.0
    t_bot_ana = T_COOL_C + q_ref / H_COOL_W_M2K
    t_top_ana = t_bot_ana + q_ref * 0.012 / K_AL_W_MK
    fld_ref, nn_r, nh_r = run_elmer_case(WORK / "ref_1d", 0.10, 0.10, 0.012, 8, 8, 4, f"{q_ref}")
    err_pct = abs(fld_ref["T_max_C"] - t_top_ana) / (t_top_ana - T_COOL_C) * 100.0
    res["verifikation_1d"] = {
        "T_top_analytisch_C": round(t_top_ana, 4), "T_top_elmer_C": round(fld_ref["T_max_C"], 4),
        "T_bot_analytisch_C": round(t_bot_ana, 4), "T_bot_elmer_C": round(fld_ref["T_bot_mean_C"], 4),
        "abweichung_dT_pct": round(err_pct, 4), "pass": bool(err_pct < 0.5)
    }
    print("1D-Verifikation:", res["verifikation_1d"], flush=True)
    if err_pct >= 0.5:
        raise SystemExit(f"FEHLER: 1D-Analytik-Check verfehlt ({err_pct:.3f} % >= 0.5 %)!")

    # 2. DC/DC BT-790 (240 x 180 x 14 mm, 300 W) — 2 Netzstufen (grob + fein)
    dcdc_zones = [
        {"name": "SiC-Brücke Q1..Q4", "rect_mm": [55, 165, 34, 60],  "P_W": 140.0},
        {"name": "Planartrafo T1",    "rect_mm": [80, 130, 68, 98],  "P_W": 70.0},
        {"name": "SyncRect 12V/48V",  "rect_mm": [40, 150, 108, 134],"P_W": 90.0},
    ]
    dcdc_matc = matc_rect_sum(dcdc_zones)
    f_dc_g, nn_dg, nh_dg = run_elmer_case(WORK / "dcdc_grob", 0.240, 0.180, 0.014, 24, 18, 3, dcdc_matc)
    f_dc_f, nn_df, nh_df = run_elmer_case(WORK / "dcdc_fein", 0.240, 0.180, 0.014, 48, 36, 5, dcdc_matc)
    f_dc_s, nn_ds, nh_ds = run_elmer_case(WORK / "dcdc_sehrfein", 0.240, 0.180, 0.014, 96, 72, 6, dcdc_matc)
    dc_mesh_diff_pct = abs(f_dc_s["T_max_C"] - f_dc_f["T_max_C"]) / (f_dc_s["T_max_C"] - T_COOL_C) * 100.0
    # Maximaler lokaler TIM-Sprung (höchste Leistungsdichte unter SiC-Brücke)
    dc_q_max = max(z["P_W"] / ((z["rect_mm"][1]-z["rect_mm"][0])*(z["rect_mm"][3]-z["rect_mm"][2])*1e-6) for z in dcdc_zones)
    dc_dt_tim = dc_q_max * TIM_D_M / TIM_K_W_MK
    dc_t_case = f_dc_s["T_max_C"] + dc_dt_tim
    res["DCDC_BT790_300W"] = {
        "P_verlust_W": 300.0,
        "T_boden_max_stufen_C": [round(f_dc_g["T_max_C"], 2), round(f_dc_f["T_max_C"], 2), round(f_dc_s["T_max_C"], 2)],
        "T_boden_max_fein_C": round(f_dc_s["T_max_C"], 2), "netz_abw_dT_pct": round(dc_mesh_diff_pct, 2),
        "q_max_W_m2": round(dc_q_max, 0), "dT_TIM_K": round(dc_dt_tim, 2),
        "T_case_max_C": round(dc_t_case, 2), "ziel_ok": bool(dc_t_case <= T_LIMIT_CASE_C),
        "knoten_stufen": [nn_dg, nn_df, nn_ds], "elemente_stufen": [nh_dg, nh_df, nh_ds]
    }
    print("DC/DC 300 W:", res["DCDC_BT790_300W"], flush=True)
    plot_thermal_card(HERE / "k6_dcdc_temp.png", "K6 DC/DC BT-790 (5 kW)", f_dc_s, dcdc_zones, dc_t_case, 300.0, "Quelle: Elmer FEM sehr fein (96×72×6 Hex).")

    # 3. OBC BT-791 (300 x 200 x 14 mm) — Fall A: 11 kW (580 W), Fall B: 22 kW (1160 W), 2 Netzstufen bei 11 kW
    def obc_zones(p_tot):
        return [
            {"name": "PFC-SiC Q_PFC", "rect_mm": [95, 225, 16, 44],   "P_W": 0.40 * p_tot},
            {"name": "LLC-SiC Q1..Q2","rect_mm": [205, 275, 48, 80],  "P_W": 0.35 * p_tot},
            {"name": "HF-Trafo + D",  "rect_mm": [55, 165, 92, 132],  "P_W": 0.25 * p_tot},
        ]
    z11 = obc_zones(580.0)
    m11 = matc_rect_sum(z11)
    f_ob11_g, nn_og, nh_og = run_elmer_case(WORK / "obc11_grob", 0.300, 0.200, 0.014, 30, 20, 3, m11)
    f_ob11_f, nn_of, nh_of = run_elmer_case(WORK / "obc11_fein", 0.300, 0.200, 0.014, 60, 40, 5, m11)
    f_ob11_s, nn_os, nh_os = run_elmer_case(WORK / "obc11_sehrfein", 0.300, 0.200, 0.014, 120, 80, 6, m11)
    ob_mesh_diff_pct = abs(f_ob11_s["T_max_C"] - f_ob11_f["T_max_C"]) / (f_ob11_s["T_max_C"] - T_COOL_C) * 100.0
    q11_max = max(z["P_W"] / ((z["rect_mm"][1]-z["rect_mm"][0])*(z["rect_mm"][3]-z["rect_mm"][2])*1e-6) for z in z11)
    dt11_tim = q11_max * TIM_D_M / TIM_K_W_MK
    t11_case = f_ob11_s["T_max_C"] + dt11_tim
    res["OBC_BT791_11kW_580W"] = {
        "P_verlust_W": 580.0,
        "T_boden_max_stufen_C": [round(f_ob11_g["T_max_C"], 2), round(f_ob11_f["T_max_C"], 2), round(f_ob11_s["T_max_C"], 2)],
        "T_boden_max_fein_C": round(f_ob11_s["T_max_C"], 2), "netz_abw_dT_pct": round(ob_mesh_diff_pct, 2),
        "q_max_W_m2": round(q11_max, 0), "dT_TIM_K": round(dt11_tim, 2),
        "T_case_max_C": round(t11_case, 2), "ziel_ok": bool(t11_case <= T_LIMIT_CASE_C),
        "knoten_stufen": [nn_og, nn_of, nn_os], "elemente_stufen": [nh_og, nh_of, nh_os]
    }
    print("OBC 11 kW (580 W):", res["OBC_BT791_11kW_580W"], flush=True)
    plot_thermal_card(HERE / "k6_obc_11kw_temp.png", "K6 OBC BT-791 (11 kW Nenn)", f_ob11_s, z11, t11_case, 580.0, "Quelle: Elmer FEM sehr fein (120×80×6 Hex).")

    # Fall B: 22 kW (1160 W) — ehrlicher Grenzlast-Check!
    z22 = obc_zones(1160.0)
    f_ob22_f, _, _ = run_elmer_case(WORK / "obc22_sehrfein", 0.300, 0.200, 0.014, 120, 80, 6, matc_rect_sum(z22))
    q22_max = max(z["P_W"] / ((z["rect_mm"][1]-z["rect_mm"][0])*(z["rect_mm"][3]-z["rect_mm"][2])*1e-6) for z in z22)
    dt22_tim = q22_max * TIM_D_M / TIM_K_W_MK
    t22_case = f_ob22_f["T_max_C"] + dt22_tim
    res["OBC_BT791_22kW_1160W"] = {
        "P_verlust_W": 1160.0, "T_boden_max_fein_C": round(f_ob22_f["T_max_C"], 2),
        "q_max_W_m2": round(q22_max, 0), "dT_TIM_K": round(dt22_tim, 2),
        "T_case_max_C": round(t22_case, 2), "ziel_ok": bool(t22_case <= T_LIMIT_CASE_C)
    }
    print("OBC 22 kW (1160 W):", res["OBC_BT791_22kW_1160W"], flush=True)
    plot_thermal_card(HERE / "k6_obc_22kw_temp.png", "K6 OBC BT-791 (22 kW Ausbau)", f_ob22_f, z22, t22_case, 1160.0, "Quelle: Elmer FEM sehr fein (120×80×6 Hex).")

    (HERE / "ergebnis.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print("K6 ELMER THERMIK FERTIG -> ergebnis.json", flush=True)

if __name__ == "__main__":
    main()
