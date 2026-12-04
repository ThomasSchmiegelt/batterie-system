#!/usr/bin/env python3
"""VER-016 Fall A: Streifenbalken (Einspannung/Gelenk, mittige Punktlast).

KI-generiert (PI/qwen, 2026-12-04). Bekannte Lösung (ebene Spannung, Lehrbuch):
    delta = F*L^3 / (48 * E*I/(1-nu^2)),  I = b*h^3/12.
Zwei Elementfamilien: C3D8 (Vollspannung) und S4R (Schaale, ebene Spannung).
Jede Zahl mit Quelle: eingaben.json / ERWARTUNG.md.
Keine stillen Fehler: Fehlwerte brechen mit Namen ab.
"""
import json, os, subprocess, sys, time

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, ".."))  # frd.py liegt in ver016
sys.path.insert(0, HIER)
CCX = os.path.expanduser("~/.local/bin/ccx")

def wg(*pfad):
    """Pfad relativ zu diesem Ordner."""
    return os.path.join(HIER, *pfad)

def lade_eingaben():
    d = json.load(open(wg("eingaben.json")))
    allg = d["allgemein"]
    fa = d["fall_a_streifenbalken"]
    for schluessel in ("E", "nu"):
        if schluessel not in allg:
            raise KeyError(f"eingaben.json allgemein: '{schluessel}' fehlt")
    for schluessel in ("L", "b", "h", "F"):
        if schluessel not in fa:
            raise KeyError(f"eingaben.json fall_a_streifenbalken: '{schluessel}' fehlt")
    return {"E": allg["E"]["wert"], "nu": allg["nu"]["wert"],
            "L": fa["L"]["wert"], "b": fa["b"]["wert"],
            "h": fa["h"]["wert"], "F": fa["F"]["wert"]}

def ccx_lauf(inhalt, name):
    """INP schreiben, ccx laufen lassen, FRD-Pfad pruefen. Laut scheitern."""
    os.makedirs(wg("lauf"), exist_ok=True)
    inp = wg("lauf", f"{name}.inp")
    open(inp, "w").write(inhalt)
    env = dict(os.environ)
    t0 = time.time()
    proc = subprocess.run([CCX, name], cwd=wg("lauf"),
                          capture_output=True, text=True, env=env)
    dauer = time.time() - t0
    log = proc.stdout + proc.stderr
    if proc.returncode != 0:
        raise RuntimeError(f"ccx {name}: rc={proc.returncode}\n{log[-2000:]}")
    frd_pfad = wg("lauf", f"{name}.frd")
    if not os.path.exists(frd_pfad):
        raise RuntimeError(f"ccx {name}: FRD fehlt\n{log[-2000:]}")
    fehler = log.count("*ERROR")
    return frd_pfad, dauer, fehler, log

def letzte_disp(frd_pfad):
    sys.path.insert(0, HIER)
    from frd import lies
    knoten, rahmen = lies(frd_pfad)
    mit_u = [r for r in rahmen if "DISP" in r]
    if not mit_u:
        raise RuntimeError(f"FRD {frd_pfad}: kein DISP-Rahmen")
    return knoten, mit_u[-1]["DISP"]

def bau_c3d8(E, nu, L, b, h, nx, ny, nz, F):
    """C3D8-Streifenbalken. L in x, h in y, b in z.
    C3D8-Knotenreihenfolge (positives Jacobian, geprueft 2026-12-04):
    (i,j,k) (i+1,j,k) (i+1,j+1,k) (i,j+1,k) dann +k.
    """
    hy, hz = h/ny, b/nz
    hn = (nx+1)*(ny+1)*(nz+1)
    def kn(ix, iy, iz):
        return ix*(ny+1)*(nz+1) + iy*(nz+1) + iz + 1
    zeilen = ["*HEADING", "VER-016 A: C3D8 Streifenbalken", "*NODE"]
    for ix in range(nx+1):
        for iy in range(ny+1):
            for iz in range(nz+1):
                zeilen.append(f"{kn(ix,iy,iz)},  {ix*L/nx:.6f},  {iy*hy:.6f},  {iz*hz:.6f}")
    zeilen.append("*ELEMENT, TYPE=C3D8")
    for ix in range(nx):
        for iy in range(ny):
            for iz in range(nz):
                zeilen.append(f"{ix*(ny*nz)+iy*nz+iz+1},  "
                         f"{kn(ix,iy,iz)},{kn(ix+1,iy,iz)},{kn(ix+1,iy+1,iz)},{kn(ix,iy+1,iz)},"
                         f"{kn(ix,iy,iz+1)},{kn(ix+1,iy,iz+1)},{kn(ix+1,iy+1,iz+1)},{kn(ix,iy+1,iz+1)}")
    zeilen += ["*MATERIAL, NAME=M", "*ELASTIC", f"{E:.6e},  {nu}",
          "*ELSET, ELSET=ALL"] + [f"{i}," for i in range(1, nx*ny*nz+1)]
    zeilen += ["*SOLID SECTION, ELSET=ALL, MATERIAL=M"]
    # Stuetzungen: Knoten (0,0,0): u_x,u_y,u_z; x=L: u_y
    zeilen += ["*STEP, INC=1", "*STATIC", "0.01, 1.0, 1.e-5, 1.0", "*BOUNDARY"]
    zeilen += ["1,  1", "1,  2", "1,  3"]
    for iy in range(ny+1):
        for iz in range(nz+1):
            zeilen.append(f"{kn(nx,iy,iz)},  2")
    # Last: Querschnitt x = L/2, gleichmaessig, Summe F in -y
    if abs(nx % 2) != 0:
        raise ValueError("nx muss gerade sein (Lastquerschnitt x=L/2)")
    hm = L/nx
    lastknoten = [kn(nx//2, iy, iz) for iy in range(ny+1) for iz in range(nz+1)]
    fq = F/len(lastknoten)
    zeilen += ["*CLOAD"] + [f"{k},  2,  -{fq:.6e}" for k in lastknoten]
    zeilen += ["*NODE FILE", "U, RF", "*END STEP"]
    return "\n".join(zeilen), lastknoten

def bau_s4(nx, F, E, nu, L, b, h):
    """S4-Schaale (vollintegriert, Mindlin): Mittelaeche y=0, Breite b in z, Dicke h.
    B31/S4R defekt in diesem Build (s. ERGEBNIS), daher S4.
    Stuetzungen: x=0 und x=L: u_y; Knoten (0,0,-b/2): u_x,u_z.
    """
    nz = 4  # Elemente ueber die Breite
    if abs(nx % 2) != 0:
        raise ValueError("nx muss gerade sein (Lastquerschnitt x=L/2)")
    def kn(ix, iz):
        return ix*(nz+1) + iz + 1
    zeilen = ["*HEADING", "VER-016 A: S4 Streifenbalken", "*NODE"]
    for ix in range(nx+1):
        for iz in range(nz+1):
            z = -b/2 + iz*b/nz
            zeilen.append(f"{kn(ix,iz)},  {ix*L/nx:.6f},  0.0,  {z:.6f}")
    zeilen.append("*ELEMENT, TYPE=S4")
    for ix in range(nx):
        for iz in range(nz):
            zeilen.append(f"{ix*nz+iz+1},  {kn(ix,iz)},{kn(ix,iz+1)},{kn(ix+1,iz+1)},{kn(ix+1,iz)}")
    zeilen += ["*MATERIAL, NAME=M", "*ELASTIC", f"{E:.6e},  {nu}",
          "*ELSET, ELSET=ALL"] + [f"{i}," for i in range(1, nx*nz+1)]
    zeilen += ["*SHELL SECTION, ELSET=ALL, MATERIAL=M", f"{h:.6f}"]
    zeilen += ["*STEP, INC=1", "*STATIC", "0.01, 1.0, 1.e-5, 1.0", "*BOUNDARY"]
    zeilen += [f"{kn(0,0)},  1", f"{kn(0,0)},  2", f"{kn(0,0)},  3"]
    for iz in range(nz+1):
        zeilen += [f"{kn(0,iz)},  2", f"{kn(nx,iz)},  2"]
    lastknoten = [kn(nx//2, iz) for iz in range(nz+1)]
    fq = F/len(lastknoten)
    zeilen += ["*CLOAD"] + [f"{k},  2,  -{fq:.6e}" for k in lastknoten]
    zeilen += ["*NODE FILE", "U, RF", "*END STEP"]
    return "\n".join(zeilen), lastknoten

def haupt():
    e = lade_eingaben()
    E, nu = e["E"], e["nu"]
    L, b, h, F = e["L"], e["b"], e["h"], e["F"]
    I = b*h**3/12
    I_ps = I/(1-nu**2)
    d_theo = F*L**3/(48*E*I_ps)
    print(f"E={E} Pa  nu={nu}  L={L} m  b={b} m  h={h} m  F={F} N")
    print(f"I={I:.6e} m^4  E*I_ps={E*I_ps:.6e} N*m^2  delta_theo={d_theo:.6e} m")
    ergebnis = {"delta_theo_m": d_theo, "quelle": "ERWARTUNG.md Fall A (Lehrbuch, ebene Spannung)",
                "C3D8": [], "S4": []}
    for (nx, ny, nz) in ((16,4,8), (40,8,16), (80,8,16)):
        inp, lastkn = bau_c3d8(E, nu, L, b, h, nx, ny, nz, F)
        frd, dauer, fehler, log = ccx_lauf(inp, f"c3d8_{nx}x{ny}x{nz}")
        knoten, disp = letzte_disp(frd)
        # Masspunkt: x=L/2, y=0 (Lastflaeche), z=b/2 (Mitte Breite)
        ziel = [k for k in knoten if abs(knoten[k][0]-L/2) < 1e-9 and abs(knoten[k][1]) < 1e-9
                and abs(knoten[k][2]-b/2) < 1e-9]
        if not ziel:
            raise RuntimeError(f"c3d8 {nx}x{ny}x{nz}: Massknoten (L/2, 0, b/2) nicht im FRD")
        k = ziel[0]
        uy = disp[k][1]
        print(f"  C3D8 {nx}x{ny}x{nz}: u_y={uy:.6e} m  Abw={100*(abs(uy)-d_theo)/d_theo:+.2f} %  {dauer:.1f} s  fehler={fehler}")
        ergebnis["C3D8"].append({"netz": f"{nx}x{ny}x{nz}", "u_y_m": uy,
            "abweichung_prozent": 100*(abs(uy)-d_theo)/d_theo, "dauer_s": dauer, "fehler": fehler})
    for nx in (10, 20, 40):
        inp, lastkn = bau_s4(nx, F, E, nu, L, b, h)
        frd, dauer, fehler, log = ccx_lauf(inp, f"s4_{nx}")
        knoten, disp = letzte_disp(frd)
        ziel = [k for k in knoten if abs(knoten[k][0]-L/2) < 1e-9 and abs(knoten[k][2]+b/2) < 1e-9]
        if not ziel:
            raise RuntimeError(f"s4 {nx}: Massknoten (L/2, *, -b/2) nicht im FRD")
        k = ziel[0]
        uy = disp[k][1]
        print(f"  S4 {nx}: u_y={uy:.6e} m  Abw={100*(abs(uy)-d_theo)/d_theo:+.2f} %  {dauer:.1f} s  fehler={fehler}")
        ergebnis["S4"].append({"netz": f"{nx}", "u_y_m": uy,
            "abweichung_prozent": 100*(abs(uy)-d_theo)/d_theo, "dauer_s": dauer, "fehler": fehler})
    json.dump(ergebnis, open(wg("ergebnis_a.json"), "w"), indent=1)
    print("ergebnis_a.json geschrieben")

if __name__ == "__main__":
    haupt()
