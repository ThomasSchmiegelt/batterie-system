#!/usr/bin/env python3
"""KI-generiert (Claude Sonnet 5.5, 2026-12-02), Entwurf. VER-013: Fall mit bekannter Loesung (AGENTS.md Regel 4).
Fall 1: homogener Quader, Dirichlet an den Stirnflaechen: phi muss linear in x sein (exakt). Fall 2: zwei parallele Schichten k=1 und k=10 (Fluss parallel): phi linear, Fluss = Summe k_i A_i /L.
Fall 3: Rohr (Kreisquerschnitt) mit Kruemmung entfaellt; Fall 3 = Stromlinie im Quader mit schraegem Einlass: gerade Linie von x=0 nach x=L (RK4)."""
import sys, numpy as np
sys.path.insert(0, "/home/cae/hermes/batterie/pm/verlegung/stroemung")
import potential as Q
nx, ny, nz = 60, 20, 20; frei = np.ones((nx, ny, nz), bool)
d1 = np.zeros_like(frei); d0 = np.zeros_like(frei); d1[0] = True; d0[-1] = True
kz = np.ones(frei.shape, np.float32)
phi, li = Q.loese(kz, frei, d1, d0, rtol=1e-10)
x = np.arange(nx)[:, None, None] * np.ones((1, ny, nz)); ex = 1 - x / (nx - 1)
print("Fall 1 homogen: max |phi - linear| =", float(np.nanmax(np.abs(phi - ex))), li)
kz2 = kz.copy(); kz2[:, : ny // 2] = 10.0
phi2, li2 = Q.loese(kz2, frei, d1, d0, rtol=1e-10)
print("Fall 2 Schichten: max |phi - linear| =", float(np.nanmax(np.abs(phi2 - ex))))
# Fluss an der Stirnflaeche x=0..1: Summe k * (phi0-phi1) je Zelle = sum k /(nx-1)... Erwartung: sum(k_y) / (nx-1) je z-Zeile
fl = float(sum(kz2[0, j, k] * (1.0 - phi2[1, j, k]) for j in range(ny) for k in range(nz))); soll = float(kz2[0].sum() / (nx - 1))
print("Fall 2 Fluss", round(fl, 4), "soll", round(soll, 4), "Abw. %", round(100 * (fl - soll) / soll, 4))
R_ = type("R", (), {})(); R_.vox = 1.0; R_.o = np.zeros(3); R_.shape = frei.shape; R_.idx = lambda P, R_=R_: (np.asarray(P, float) - R_.o) / R_.vox
S = np.ones(frei.shape, np.float32) * 10
pts, si = Q.stromlinie(R_, phi, S, np.array([2.0, 10.0, 10.0]), np.array([nx - 3.0, 10.0, 10.0]), 2.5)
print("Fall 3 Stromlinie:", si, "max Abweichung von gerader Linie (y,z) =", float(np.abs(pts[:, 1:] - 10.0).max()), "Punkte", len(pts), "Schritt", float(np.linalg.norm(np.diff(pts, axis=0), axis=1).max()))
