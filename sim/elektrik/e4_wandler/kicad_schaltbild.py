#!/usr/bin/env python3
"""KI-generiert (PI/qwen, 2026-12-03), Entwurf. E4: Bausteine für klare Topologie-Schaltpläne
(DC/DC, OBC) als KiCad-Schaltbilder (.kicad_sch) mit eingebetteten Symbolen.
Konvention wie sim/elektrik/e3_platine/schaltplan.py (Blatt, Label, Wire, Teil, schreiben).
Symbole: box, R, C, D, L (Induktor), Q (MOSFET), BR (Brücke), OC (Optokoppler), T (Transformator), GND, SRC, TVS."""
import uuid, pathlib
U = lambda: str(uuid.uuid4())
def q(s): return '"' + str(s).replace('"', "'") + '"'
FONT = "(effects (font (size 1.27 1.27)))"
ST = lambda w=0.254: f"(stroke (width {w}) (type default)) (fill (type none))"
def line(x1, y1, x2, y2, w=0.254): return f"(polyline (pts (xy {x1} {y1}) (xy {x2} {y2})) {ST(w)})"
def rect(x1, y1, x2, y2, w=0.254): return f"(rectangle (start {x1} {y1}) (end {x2} {y2}) (stroke (width {w}) (type default)) (fill (type none)))"
def arc(x1, y1, xm, ym, x2, y2, w=0.254): return f"(arc (start {x1} {y1}) (mid {xm} {ym}) (end {x2} {y2}) {ST(w)})"

def inductor_arcs(cx, top, bottom, r=1.27, h=2.54, side=-1, w=0.254):
    n = max(1, int(round((top - bottom) / h))); out = []
    for i in range(n):
        ys = top - i * h; ye = ys - h; my = (ys + ye) / 2
        out.append(arc(cx, ys, cx + side * r, my, cx, ye, w))
    return "\n".join(out)

def inductor_arcs_h(cy, left, right, r=1.27, h=2.54, side=-1, w=0.254):
    n = max(1, int(round((right - left) / h))); out = []
    for i in range(n):
        xs = left + i * h; xe = xs + h; mx = (xs + xe) / 2
        out.append(arc(xs, cy, mx, cy + side * r, xe, cy, w))
    return "\n".join(out)

def tri_diode():  # Dreieck (Anode links) + Kathodenstrich
    return line(-1.27, 1.27, 1.27, 1.27) + line(1.27, 1.27, 0, -1.27) + line(0, -1.27, -1.27, 1.27) + line(-1.27, -1.27, 1.27, -1.27, 0.508)

SHAPES = {
    "R":   rect(-1.016, -2.54, 1.016, 2.54),
    "C":   line(0, 2.54, 0, 0.762) + line(0, -2.54, 0, -0.762) + line(-2.032, 0.762, 2.032, 0.762, 0.508) + line(-2.032, -0.762, 2.032, -0.762, 0.508),
    "D":   tri_diode(),
    "TVS": line(0, -2.54, 0, -1.0) + line(-1.0, -1.27, 1.0, -1.27, 0.508) + line(0, 2.54, 0, 1.0) + line(-1.0, 1.27, 1.0, 1.27, 0.508),
    "L":   inductor_arcs(0, 5.08, -5.08, 1.27, 2.54, -1),
    "Lh":  inductor_arcs_h(0, -5.08, 5.08, 1.27, 2.54, -1),
    "Dh":  line(-1.27, -1.27, -1.27, 1.27, 0.508) + line(-1.27, -1.27, 1.27, 0) + line(-1.27, 1.27, 1.27, 0) + line(1.27, -1.27, 1.27, 1.27, 0.508),
    "Ch":  line(-0.762, -2.032, -0.762, 2.032, 0.508) + line(0.762, -2.032, 0.762, 2.032, 0.508) + line(-2.54, 0, -0.762, 0) + line(0.762, 0, 2.54, 0),
    "Q":   line(1.27, -2.54, 1.27, 2.54, 0.508) + line(-2.54, -2.54, -2.54, 2.54, 0.508) + line(-5.08, 0, -2.54, 0)
          + line(1.27, 2.54, 0, 5.08) + line(1.27, -2.54, 0, -5.08)
          + line(0, -5.08, -0.762, -3.81) + line(0, -5.08, 0.762, -3.81),
    "BR":  rect(-6.35, -5.08, 6.35, 5.08)
          + line(-5.08, -2.54, -1.27, 0) + line(-1.27, 0, -5.08, 2.54) + line(-5.08, 2.54, -5.08, -2.54, 0.508)
          + line(5.08, -2.54, 1.27, 0) + line(1.27, 0, 5.08, 2.54) + line(5.08, -2.54, 5.08, 2.54, 0.508),
    "OC":  rect(-7.62, -3.81, 7.62, 3.81)
          + line(-4.5, -1.27, -1.9, 1.27) + line(-1.9, 1.27, -1.9, -1.27, 0.508)
          + line(-1.27, -2.54, -1.27, 2.54, 0.508)
          + line(4.5, -1.27, 1.9, 1.27) + line(1.9, 1.27, 1.9, -1.27, 0.508),
}
# Transformator: n Wicklungen + Kern (wird dynamisch gebaut)
def transformer_body(n):
    step = 5.08; xs = [-(n - 1) * step / 2 + i * step for i in range(n)]
    out = ""
    for x in xs: out += inductor_arcs(x, 6.35, -6.35, 1.27, 2.54, -1)
    out += line(-0.635, -5.08, -0.635, 5.08, 0.381) + line(0.0, -5.08, 0.0, 5.08, 0.381)
    return out

class Sym:
    def __init__(self, name, pins, kind="box", prefix="U"):
        self.name, self.kind, self.prefix, self.pins = name, kind, prefix, pins
        if kind == "R": self.w, self.h = 2.54, 5.08
        elif kind == "C": self.w, self.h = 5.08, 2.54
        elif kind in ("D", "TVS"): self.w, self.h = 2.54, 5.08
        elif kind in ("L",): self.w, self.h = 2.54, 10.16
        elif kind == "Lh": self.w, self.h = 10.16, 5.08
        elif kind in ("Dh", "Ch"): self.w, self.h = 5.08, 5.08
        elif kind == "Q": self.w, self.h = 7.62, 10.16
        elif kind == "BR": self.w, self.h = 12.7, 10.16
        elif kind == "OC": self.w, self.h = 15.24, 7.62
        elif kind == "T":
            n = self._nw(); self.w, self.h = 5.08 * (n + 1), 12.7
        else:
            L = [v for v in pins.values() if v[3] == 0]      # links (Winkel 0)
            Rr = [v for v in pins.values() if v[3] == 180]   # rechts (Winkel 180)
            self.h = 2 * 2.54 * max(1, max(len(L), len(Rr))); self.w = 15.24
    def _nw(self):
        s = set()
        for num, (nm, x, y, a) in self.pins.items():
            if nm.startswith("W") and y > 0: s.add(int(nm[1:]))
        return max(1, len(s))
    def body(self):
        if self.kind == "T": return transformer_body(self._nw())
        if self.kind in SHAPES: return SHAPES[self.kind]
        return rect(-self.w / 2, -self.h / 2, self.w / 2, self.h / 2)
    def lib(self):
        nm = "e4:" + self.name; h = self.h
        if self.kind in ("R", "C", "D", "TVS"):
            p1, p2 = list(self.pins.items())
            ps = (f'(pin passive line (at 0 5.08 270) (length 2.54) (name {q(p1[1][0])} (effects (font (size 1.0 1.0)))) (number {q(p1[0])} (effects (font (size 1.0 1.0)))))\n'
                  f'(pin passive line (at 0 -5.08 90) (length 2.54) (name {q(p2[1][0])} (effects (font (size 1.0 1.0)))) (number {q(p2[0])} (effects (font (size 1.0 1.0)))))')
        else:
            ps = "\n".join(f'(pin passive line (at {x} {y} {a}) (length 2.54) (name {q(n)} (effects (font (size 1.0 1.0)))) (number {q(num)} (effects (font (size 1.0 1.0)))))'
                           for num, (n, x, y, a) in self.pins.items())
        return f'''  (symbol {q(nm)} (pin_names (offset 0.5) hide) (exclude_from_sim no) (in_bom yes) (on_board yes)
    (property "Reference" {q(self.prefix)} (at 0 {h/2+2} 0) {FONT})
    (property "Value" "" (at 0 {-h/2-2} 0) {FONT})
    (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
    (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
    (symbol {q(self.name + "_0_1")} {self.body()})
    (symbol {q(self.name + "_1_1")}
{ps}
    )
  )'''

class Blatt:
    def __init__(s, titel, datei, seite=0, papier="A3"):
        s.titel, s.datei, s.seite, s.papier = titel, datei, seite, papier
        s.el = []; s.libs = {}; s.uuid = U()
    def label(s, name, x, y, ang, art="global"):
        j = {0: "left", 180: "right"}.get(ang, "left")
        if art == "global": s.el.append(f'(global_label {q(name)} (shape input) (at {x} {y} {ang}) (fields_autoplaced yes) (effects (font (size 1.27 1.27)) (justify {j})) (uuid {q(U())}))')
        elif art == "hier": s.el.append(f'(hierarchical_label {q(name)} (shape bidirectional) (at {x} {y} {ang}) (effects (font (size 1.27 1.27)) (justify {j})) (uuid {q(U())}))')
        else: s.el.append(f'(label {q(name)} (at {x} {y} {ang}) (effects (font (size 1.27 1.27)) (justify {j} bottom)) (uuid {q(U())}))')
    def wire(s, *pts):
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]): s.el.append(f'(wire (pts (xy {x1} {y1}) (xy {x2} {y2})) (stroke (width 0) (type default)) (uuid {q(U())}))')
    def junc(s, x, y): s.el.append(f'(junction (at {x} {y}) (diameter 0) (color 0 0 0 0) (uuid {q(U())}))')
    def text(s, txt, x, y, gr=1.8): s.el.append(f'(text {q(txt)} (exclude_from_sim no) (at {x} {y} 0) (effects (font (size {gr} {gr})) (justify left)) (uuid {q(U())}))')
    def teil(s, ref, value, sym, cx, cy, netmap, art="global", akt="", skip=(), noconn=True):
        s.libs[sym.name] = sym
        bx = sym.kind == "box"; rx = cx + sym.w / 2 + 1.5; ry = cy - sym.h / 2 - 1.5; vx = cx + sym.w / 2 + 1.5; vy = cy + 0.5
        jj = "" if bx else " (justify left)"
        props = (f'(property "Reference" {q(ref)} (at {rx} {ry} 0) (effects (font (size 1.27 1.27)){jj}))\n'
                 f'(property "Value" {q(value)} (at {vx} {vy} 0) (effects (font (size 1.0 1.0)){jj}))\n'
                 f'(property "Footprint" "" (at {cx} {cy} 0) (effects (font (size 1.27 1.27)) hide))\n'
                 f'(property "Datasheet" "" (at {cx} {cy} 0) (effects (font (size 1.27 1.27)) hide))\n'
                 f'(property "Akte" {q(akt)} (at {vx} {vy+2.5} 0) (effects (font (size 1.0 1.0)){jj}))')
        pins = "".join(f'(pin {q(n)} (uuid {q(U())}))' for n in sym.pins)
        s.el.append(f'(symbol (lib_id {q("e4:" + sym.name)}) (at {cx} {cy} 0) (unit 1) (exclude_from_sim no) (in_bom yes) (on_board yes) (dnp no) (fields_autoplaced yes) (uuid {q(U())})\n{props}\n{pins}\n(instances (project {q("e4")} (path {q("/")} (reference {q(ref)}) (unit 1))))\n)')
        for num, (nn, px, py, a) in sym.pins.items():
            if num in skip: continue
            net = netmap.get(num)
            if net: s.label(net, cx + px, cy - py, 180 if a in (0,) else 0, art)
            elif noconn: s.el.append(f'(no_connect (at {cx + px} {cy - py}) (uuid {q(U())}))')
    def schreiben(s, pfad, titel_dok, quelle, kommentar=""):
        lib = "\n".join(y.lib() for y in s.libs.values())
        tb = (f'(title_block (title {q(s.titel)}) (date "2026-12-03") (rev "0.1") (company "KI-generiert, Entwurf") '
              f'(comment 1 {q(titel_dok)}) (comment 2 {q("KI-generiert (PI/qwen, 2026-12-03), nicht freigegeben, Prüfer Opus offen")}) '
              f'(comment 3 {q(quelle)}) (comment 4 {q(kommentar)}))')
        txt = f'(kicad_sch (version 20250114) (generator "eeschema") (generator_version "10.0") (uuid {q(s.uuid)}) (paper {q(s.papier)})\n{tb}\n(lib_symbols\n{lib}\n)\n{chr(10).join(s.el)}\n(embedded_fonts no)\n)\n'
        (pathlib.Path(pfad) / s.datei).write_text(txt)
