#!/usr/bin/env python3
"""Prüfskript Nachweise (ASPICE M4/M9). Nur Lesen, stdlib. Schreibt docs/27a_aspice_nachweise.md und pm/aspice/nachweise.json.
KI-generiert (Claude Sonnet 5.5, 2026-11-30, Auftrag auftraege/2026-11-30_sonnet_aspice_sofortmassnahmen.md)."""
import re, json, subprocess, datetime, collections
from pathlib import Path

R = Path(__file__).resolve().parents[2]
rd = lambda p: (R / p).read_text(encoding="utf-8", errors="replace") if (R / p).exists() else ""
Q = {}  # Kennzahl -> (Wert, Quelle)

def rows(text, prefix):
    return [[c.strip() for c in l.strip().strip("|").split("|")] for l in text.splitlines() if l.startswith(prefix)]

# --- Anforderungen und Verifikation
la = rd("docs/01_lastenheft.md")
req_la = sorted({m for m in re.findall(r"^\| (REQ-[A-Za-z0-9]+)", la, re.M)})
vp = rd("docs/06_verifikationsplan.md")
vrows = rows(vp, "| REQ-")
ver = {}
for c in vrows:
    if len(c) >= 6:
        ver.setdefault(c[0], []).append(c[5])
req_ohne06 = [r for r in req_la if r not in ver]
req_06_ohne_lh = [r for r in ver if r not in req_la]
req_ohne_bew = [r for r, b in ver.items() if all(not x.strip() or x.strip() == "–" for x in b)]
bew = collections.Counter(re.sub(r"\s*\(Kriterium Annahme, Autor offen\)", "", c[5]).strip() for c in vrows if len(c) >= 6)
bew_mitannahme = sum(1 for c in vrows if len(c) >= 6 and "Kriterium Annahme" in c[5])
Q["REQ im Lastenheft (eindeutig)"] = (len(req_la), "docs/01_lastenheft.md, Zeilen `| REQ-`")
Q["Zeilen im Verifikationsplan"] = (len(vrows), "docs/06_verifikationsplan.md, Zeilen `| REQ-`")

# --- sim-Ordner
erw = {p.parent for p in (R / "sim").rglob("ERWARTUNG.md")}
erg = {p.parent for p in (R / "sim").rglob("ERGEBNIS.md")}
rel = lambda s: sorted(str(p.relative_to(R)) for p in s)
nur_erw, nur_erg = rel(erw - erg), rel(erg - erw)
ohne_ver = [str(p.relative_to(R)) for p in sorted(erw) if not re.search(r"VER-\d+", (p / "ERWARTUNG.md").read_text(errors="replace"))]
ver_ids = sorted({m for p in (R / "sim").rglob("*.md") for m in re.findall(r"VER-\d+", p.read_text(errors="replace"))})
ver_plan_ids = sorted(set(re.findall(r"^\| (VER-\d+)", vp, re.M)))

# --- Befunde SUP.9
bf = rd("BEFUNDE.md")
teile = re.split(r"^(?=## B-BAT-\d+)", bf, flags=re.M)
b_mit, b_ohne, b_offen = [], [], []
for t in teile:
    m = re.match(r"## (B-BAT-\d+)", t)
    if not m: continue
    s = re.search(r"^\W*\**Status\**\s*:\s*(.*)$", t, re.M | re.I)
    if s:
        b_mit.append(m.group(1))
        if re.match(r"\W*offen", s.group(1), re.I): b_offen.append(m.group(1))
    else:
        b_ohne.append(m.group(1))

# --- Änderungen SUP.10
ae = rd("docs/09_aenderungen.md")
kopf = next((l for l in ae.splitlines() if l.startswith("| Nr")), "")
spalten = [c.strip() for c in kopf.strip("|").split("|")]
aen = rows(ae, "| AEN-")
neu = [s for s in spalten if re.search(r"Auslöser|genehmigt|bestätigt", s, re.I)]

# --- KI-Protokoll, ENT, Tags
p08 = rd("docs/08_ki_einsatz_protokoll.md")
n08 = len([l for l in p08.splitlines() if re.match(r"\| 20\d\d-", l)])
st = collections.Counter()
for p in sorted((R / "pm/entscheidungen").glob("ENT-*.md")):
    m = re.search(r"^status:\s*(.*)$", p.read_text(errors="replace"), re.M)
    if not m: st["(ohne Status)"] += 1; continue
    s = m.group(1).split("#")[0].strip()
    k = "entschieden" if s.startswith("entschieden") else "vorgeschlagen" if s.startswith("vorgeschlagen") else "ersetzt" if s.startswith("ersetzt") else s
    st[k] += 1
nent = sum(st.values())
try:
    tags = subprocess.run(["git", "-C", str(R), "tag", "-l", "BL-*", "--sort=creatordate"], capture_output=True, text=True).stdout.split()
except Exception: tags = []

Q["AEN-Zeilen"] = (len(aen), "docs/09_aenderungen.md, Zeilen `| AEN-`")
Q["Zeilen KI-Protokoll"] = (n08, "docs/08_ki_einsatz_protokoll.md, Zeilen `| 20..-`")
Q["ENT gesamt"] = (nent, "pm/entscheidungen/ENT-*.md, Feld status")
Q["B-BAT gesamt"] = (len(b_mit) + len(b_ohne), "BEFUNDE.md, Überschriften `## B-BAT-`")
Q["BL-Tags"] = (len(tags), "git tag -l 'BL-*'")

pct = lambda a, b: f"{100*a/b:.0f} %" if b else "–"
nach = bew.get("nachgewiesen", 0)
tab = lambda h, z: "| " + " | ".join(h) + " |\n|" + "---|" * len(h) + "\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in z) + "\n"
lst = lambda l: ", ".join(f"`{x}`" for x in l) if l else "keine"
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

md = f"""| Dok.-Nr. | BAT-DOC-27a | Version | 0.1 | Status | Entwurf |
|---|---|---|---|---|---|
| Titel | ASPICE-Nachweise (Prüfskript, erzeugt) | Ersteller | Claude Sonnet 5.5 (KI), pm/aspice/nachweise.py | Prüfer | – (Opus offen) |

> **KI-generiert.** Entwurf, nicht vom Menschen freigegeben. Testprojekt „KI im Engineering“, kein Produkt. **Erzeugt am {now} von `pm/aspice/nachweise.py`, nicht von Hand bearbeiten.** Zahlen auch in `pm/aspice/nachweise.json`. Grundlage: `docs/27_prozess_aspice.md` (M4, M9).

## 1 Waisen (SYS.2, SYS.4/5, HWE.3/4)
{tab(["Prüfung", "Anzahl", "Fundstellen", "Quelle"], [
 ["REQ im Lastenheft ohne Zeile in docs/06", len(req_ohne06), lst(req_ohne06), "docs/01_lastenheft.md, docs/06_verifikationsplan.md"],
 ["REQ in docs/06 ohne Eintrag im Lastenheft", len(req_06_ohne_lh), lst(req_06_ohne_lh), "docs/06_verifikationsplan.md, docs/01_lastenheft.md"],
 ["REQ in docs/06 ohne Bewertung", len(req_ohne_bew), lst(req_ohne_bew), "docs/06_verifikationsplan.md (Spalte Bewertung)"],
 ["sim-Ordner mit ERWARTUNG, ohne ERGEBNIS", len(nur_erw), lst(nur_erw), "sim/**/ERWARTUNG.md, ERGEBNIS.md"],
 ["sim-Ordner mit ERGEBNIS, ohne ERWARTUNG", len(nur_erg), lst(nur_erg), "sim/**/ERGEBNIS.md, ERWARTUNG.md"],
 [f"ERWARTUNG ohne VER-ID (von {len(erw)} Ordnern)", len(ohne_ver), "alle bis auf VER-ID-Träger; Liste in nachweise.json" if len(ohne_ver) > 8 else lst(ohne_ver), "sim/**/ERWARTUNG.md (Suche `VER-\\d+`)"],
])}
VER-IDs in sim/**/*.md gefunden: {lst(ver_ids)}. VER-IDs im Anhang von docs/06 (Altstand v0.1): {lst(ver_plan_ids)} (`docs/06_verifikationsplan.md`). Nachtrag der IDs je ERWARTUNG: nächste Schleife (M4).

## 2 SUP.9 Problemlösung (Befunde)
{tab(["Größe", "Wert", "Quelle"], [
 ["B-BAT gesamt", len(b_mit)+len(b_ohne), "BEFUNDE.md"],
 ["mit Zeile `Status:`", len(b_mit), "BEFUNDE.md"],
 ["ohne Zeile `Status:` (Altbestand vor ASPICE bis M8 eingeführt)", len(b_ohne), "BEFUNDE.md"],
 ["davon Status offen", len(b_offen), "BEFUNDE.md (Status beginnt mit „offen“)"],
])}
## 3 SUP.10 Änderungen
{tab(["Größe", "Wert", "Quelle"], [
 ["AEN-Zeilen", len(aen), "docs/09_aenderungen.md"],
 ["Spalten der Tabelle", f"{len(spalten)}: " + ", ".join(spalten), "docs/09_aenderungen.md (Tabellenkopf)"],
 ["neue Spalten (Auslöser/genehmigt/bestätigt) vorhanden", ", ".join(neu) if neu else "nein", "docs/09_aenderungen.md"],
])}
## 4 SUP.8 Konfiguration
{tab(["Größe", "Wert", "Quelle"], [
 ["Baselines (Git-Tags `BL-*`)", len(tags), "git tag -l 'BL-*'"],
 ["letzter Tag", tags[-1] if tags else "keiner (erste Baseline `BL-2026-11-30-aspice` ist nach M6 geplant)", "git tag"],
 ["Zeilen in docs/08 (KI-Protokoll)", n08, "docs/08_ki_einsatz_protokoll.md"],
])}
## 5 Kennzahlen (M9)
Bewertungswörter in `docs/06_verifikationsplan.md` (Spalte Bewertung, Zusatz „(Kriterium Annahme, Autor offen)“ abgetrennt; {bew_mitannahme} Zeilen tragen den Zusatz):

{tab(["Bewertung", "Zeilen", f"Anteil an {len(vrows)}"], [[k, v, pct(v, len(vrows))] for k, v in bew.most_common()])}
Eine Zeile ist ein Kriterium, nicht eine REQ; eine REQ kann mehrere Zeilen haben (`{len(ver)}` verschiedene REQ in docs/06).

{tab(["Kennzahl", "Wert", "Quelle"], [
 ["Anteil Zeilen mit Bewertung „nachgewiesen“ (ohne Zusatz „Kriterium Annahme“ gezählt wie dort ausgewiesen)", f"{nach} von {len(vrows)} = {pct(nach, len(vrows))}", "docs/06_verifikationsplan.md"],
 ["Anteil ENT entschieden (alle Formen)", f"{st['entschieden']} von {nent} = {pct(st['entschieden'], nent)}", "pm/entscheidungen/ENT-*.md"],
 ["ENT-Status", ", ".join(f"{k} {v}" for k, v in st.most_common()), "pm/entscheidungen/ENT-*.md"],
 ["offene B-BAT (Status offen)", f"{len(b_offen)} (davon {len(b_ohne)} ohne Statuszeile, nicht bewertbar)", "BEFUNDE.md"],
 ["REQ ohne Zeile in docs/06", f"{len(req_ohne06)} von {len(req_la)}", "docs/01, docs/06"],
])}
Hinweis: „entschieden“ zählt „Mensch“ und „Opus, delegiert“ zusammen; die Aufteilung steht in `pm/aspice/nachweise.json` (`ent_status_roh`). Ziele zu diesen Kennzahlen setzt Opus (M9, nächste Schleife): offen (Opus).

---
*KI-generiert (Claude Sonnet 5.5, {now[:10]}). Status Entwurf. Freigabe nur durch den Autor. Erzeugt, nicht von Hand bearbeiten.*
"""
(R / "docs/27a_aspice_nachweise.md").write_text(md, encoding="utf-8")
roh = collections.Counter()
for p in sorted((R / "pm/entscheidungen").glob("ENT-*.md")):
    m = re.search(r"^status:\s*(.*)$", p.read_text(errors="replace"), re.M)
    if m: roh[re.sub(r"\s*#.*", "", m.group(1)).strip()] += 1
js = {"erzeugt": now, "kennzahlen": {k: {"wert": v[0], "quelle": v[1]} for k, v in Q.items()},
      "bewertungen_docs06": dict(bew), "bewertung_mit_annahmezusatz": bew_mitannahme,
      "req_ohne_zeile_06": req_ohne06, "req_06_ohne_bewertung": req_ohne_bew,
      "sim_nur_erwartung": nur_erw, "sim_nur_ergebnis": nur_erg, "erwartung_ohne_ver": ohne_ver, "ver_ids": ver_ids,
      "bbat_mit_status": b_mit, "bbat_ohne_status": b_ohne, "bbat_offen": b_offen,
      "aen_spalten": spalten, "aen_neue_spalten": neu, "ent_status": dict(st), "ent_status_roh": dict(roh), "tags_BL": tags}
(R / "pm/aspice/nachweise.json").write_text(json.dumps(js, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok", now)
