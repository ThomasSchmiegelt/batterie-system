# KI-generiert (Claude Sonnet 5.5, 2026-11-29), Entwurf. Auftrag praesentation/deckblatt/AUFTRAG.md.
# Zellen (125 Platten aus BT-100__Zelle_LFP.stl) mit Elmer-Temperatur K4 (LFP_DAUER_V0) je Knoten; Stromlinien aus FluidX3D lauf_umlenk_re200 (K3); Bauteile der Schaltbox getrennt.
import json, struct, numpy as np, meshio
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator
from scipy.ndimage import map_coordinates
import matplotlib; matplotlib.use("Agg"); from matplotlib import colormaps
H = "/home/cae/hermes/batterie"; D = "/home/cae/cae_projekte/batterie/deckblatt"; K = f"{H}/sim/kuehlung/k3_gesamt"
def stl(fn):
    with open(fn, "rb") as f:
        f.seek(80); n = struct.unpack("<I", f.read(4))[0]; a = np.frombuffer(f.read(50 * n), dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
    return a["v"]
def komponenten(T, n):
    g = coo_matrix((np.ones(len(T) * 2), (np.r_[T[:, 0], T[:, 1]], np.r_[T[:, 1], T[:, 2]])), shape=(n, n)); return connected_components(g, directed=False)[1]
out = {}
# ---------- Zellen + Temperatur ----------
m = meshio.read(f"{K}/elmer_LFP_DAUER_V0/k4_0_t0001.vtu"); X = m.points * 1000.0; Tn = m.point_data["temperature"][:, 0]
Tmin, Tmax = float(Tn.min()), float(Tn.max())
t = stl("/home/cae/cae_projekte/batterie_video/netz_LFP/BT-100__Zelle_LFP.stl")
P = np.round(t.reshape(-1, 3), 2); u, inv = np.unique(P, axis=0, return_inverse=True); T = inv.reshape(-1, 3).astype(np.int32)
lab = komponenten(T, len(u)); nc = lab.max() + 1
cx = np.array([u[lab == i, 0].mean() for i in range(nc)]); order = np.argsort(cx); rank = np.empty(nc, int); rank[order] = np.arange(nc)
ex = (u[:, 0].min(), u[:, 0].max()); ey = (u[:, 1].min(), u[:, 1].max())
# Lage Elmer-Plan -> Pack: Mittelpunkt auf Mittelpunkt der Zellenhuelle (Annahme, siehe PRUEFUNG), z: Elmer-Zellzone beginnt nach 2 mm Blech/Pad
off = np.array([(ex[0] + ex[1]) / 2 - (X[:, 0].max() / 2), (ey[0] + ey[1]) / 2 - (X[:, 1].max() / 2), u[:, 2].min() - 2.0])
Xp = X + off
from scipy.interpolate import RegularGridInterpolator
ax = [np.unique(np.round(X[:, i], 4)) for i in range(3)]; Tg = np.full([len(a) for a in ax], np.nan)
ii = [np.searchsorted(ax[i], np.round(X[:, i], 4)) for i in range(3)]; Tg[ii[0], ii[1], ii[2]] = Tn
assert not np.isnan(Tg).any(), "Elmer-Gitter nicht strukturiert"
rg = RegularGridInterpolator([a + off[i] for i, a in enumerate(ax)], Tg, bounds_error=False, fill_value=None)   # fill_value=None: lineare Extrapolation an den Rändern
Tv = rg(u); bad = np.zeros(len(u), bool); Tv = np.clip(Tv, Tmin, Tmax)
cm = colormaps["inferno"]; col = cm(np.clip((Tv - Tmin) / (Tmax - Tmin), 0, 1))[:, :3].astype(np.float32)
Tc = np.array([Tv[lab == i].mean() for i in range(nc)])
np.savez(f"{D}/zellen.npz", P=u.astype(np.float32), T=T, col=col, Tv=Tv.astype(np.float32), lab=lab.astype(np.int32), rank=rank.astype(np.int32))
out["zellen"] = dict(komponenten=int(nc), dreiecke=int(len(T)), T_min_C=Tmin, T_max_C=Tmax, T_zellmittel_min=float(Tc.min()), T_zellmittel_max=float(Tc.max()),
                     nearest_fallback_punkte=int(bad.sum()), offset_elmer_zu_pack_mm=off.tolist(), huelle_x=ex, huelle_y=ey, Tv_min=float(Tv.min()), Tv_max=float(Tv.max()))
# ---------- Stromlinien ----------
F = np.load(f"{K}/lauf_umlenk_re200/feld.npz"); ux, uz, fl = F["ux"], F["uz"], F["fl"]; Nz, Ny, Nx = ux.shape; ym = Ny // 2
E = json.load(open(f"{K}/eingaben.json")); G = E["geometrie_mm"]; zpm = E["fx"]["zellen_je_mm"]; c = lambda mm: int(round(mm * zpm))
bb = c(G["bahnbreite"]); tr = c(G["trennsteg"]); nw = c(8); sx = c(G["steg"]); mrg0 = (bb - (15 * (nw + sx) - sx)) // 2; pitch = nw + sx
Re = 200.0; u0 = 0.05 * Re / 100; Dh = 2 * 8 * 4 / 12; nu_lat = u0 * (Dh * zpm) / Re; nu_ph = E["kuehlmittel"]["mu"] / E["kuehlmittel"]["rho"]
fakt = nu_ph / (nu_lat * (1e-3 / zpm))   # m/s je Gitter-Einheit
Ux = np.where(fl[:, ym], ux[:, ym], 0.0); Uz = np.where(fl[:, ym], uz[:, ym], 0.0)
def vel(x, z):
    a = map_coordinates(Ux, [[z], [x]], order=1, mode="nearest")[0]; b = map_coordinates(Uz, [[z], [x]], order=1, mode="nearest")[0]; return a, b
def trace(x0, z0, ds=0.5, nmax=6000):
    x, z = float(x0), float(z0); pts = [(x, z, 0.0)]
    for k in range(nmax):
        def f(x, z):
            a, b = vel(x, z); s = np.hypot(a, b) + 1e-12; return a / s, b / s
        k1 = f(x, z); k2 = f(x + ds / 2 * k1[0], z + ds / 2 * k1[1]); k3 = f(x + ds / 2 * k2[0], z + ds / 2 * k2[1]); k4 = f(x + ds * k3[0], z + ds * k3[1])
        x += ds / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); z += ds / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        a, b = vel(x, z); pts.append((x, z, float(np.hypot(a, b))))
        if z < 1.5 and x > bb: break
        if x < 0 or x > Nx - 1 or z > Nz - 1: break
    return np.array(pts)
streams = []
for ch in range(15):
    for fr in (0.35, 0.65):
        xs = mrg0 + ch * pitch + fr * nw; p = trace(xs, 1.5); streams.append(p)
ok = [p for p in streams if p[-1, 1] < 2.0 and p[-1, 0] > bb]
print("Stromlinien", len(streams), "bis Auslass", len(ok))
S = [np.c_[p[:, 0] * 0.25, p[:, 1] * 0.25, p[:, 2] * fakt] for p in ok]    # mm, mm, m/s
np.savez(f"{D}/stromlinien.npz", n=len(S), **{f"s{i}": s for i, s in enumerate(S)})
vm = np.concatenate([s[:, 2] for s in S])
out["stroemung"] = dict(linien=len(S), von=len(streams), faktor_m_s_je_gitter=float(fakt), u_max_m_s=float(vm.max()), u_min_m_s=float(vm.min()), u_mittel_m_s=float(vm.mean()), Re_gerechnet=Re,
                        nu_ph=nu_ph, nu_lat=nu_lat, bb=bb, tr=tr, Nz=Nz, Nx=Nx, mrg0=mrg0, pitch=pitch, u_lane_anfang_mittel=float(np.mean([s[2:20, 2].mean() for s in S])))
# ---------- Schaltbox: Bauteile trennen ----------
N = json.load(open("/home/cae/cae_projekte/batterie/e2/netz_LFP_e2d_e3c_sv1_gesamt.json"))
v = N["E2_Schaltbox_Inhalt"]; Pp = np.array(v["punkte"]); Tt = np.array(v["dreiecke"]); l2 = komponenten(Tt, len(Pp)); cen = Pp[Tt].mean(1)
REG = {"Hauptschuetz_1": (1703, 1783, 740, 800), "Hauptschuetz_2": (1793, 1873, 740, 800), "Vorladeschuetz": (1883, 1923, 740, 770), "Vorladewiderstand": (1933, 1993, 740, 760),
       "Pyrosicherung": (1745, 1790, 805, 845), "Schmelzsicherung": (1840, 1890, 805, 855), "Shunt": (1905, 1995, 575, 625)}
dev = {k: [] for k in REG}; rest = []
for ci in np.unique(l2[Tt[:, 0]]):
    mk = l2[Tt[:, 0]] == ci; cc = cen[mk].mean(0); hit = None
    for k, (x0, x1, y0, y1) in REG.items():
        if x0 <= cc[0] <= x1 and y0 <= cc[1] <= y1 and cc[2] > 122.5 and not (cc[0] < 1865 and cc[1] < 690 and k == "Shunt"): hit = k; break
    (dev[hit] if hit else rest).append(np.where(mk)[0])
sd = {}
for k, lst in dev.items():
    idx = np.concatenate(lst) if lst else np.array([], int); sd[k + "_p"] = Pp.astype(np.float32); sd[k + "_t"] = Tt[idx].astype(np.int32)
idx = np.concatenate(rest) if rest else np.array([], int); sd["Rest_p"] = Pp.astype(np.float32); sd["Rest_t"] = Tt[idx].astype(np.int32)
np.savez(f"{D}/schaltbox_teile.npz", **sd)
out["schaltbox"] = {k: int(len(sd[k + "_t"])) for k in list(REG) + ["Rest"]}
json.dump(out, open(f"{D}/prep_pack.json", "w"), indent=1, default=float)
print(json.dumps(out, indent=1, default=float)[:2500])
