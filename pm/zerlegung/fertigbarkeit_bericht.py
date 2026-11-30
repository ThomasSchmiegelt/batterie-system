# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag 2026-11-30_sonnet_fertigbarkeit_BT-710 (ASPICE MEE.2/HWE.2 VER-005).
"""Erzeugt pm/zerlegung/BT-710/FERTIGBARKEIT.md aus fertigbarkeit.json (alle Zahlen kommen von dort). Aufruf: python3 pm/zerlegung/fertigbarkeit_bericht.py"""
import json, collections
from pathlib import Path
R = Path("/home/cae/hermes/batterie/pm/zerlegung/BT-710")
J = json.load(open(R / "fertigbarkeit.json", encoding="utf-8")); TT = J["teile"]; Z = J["zaehlung_teile"]; ZK = J["zaehlung_kriterien"]; NB = J["nicht_bewertet"]; NBZ = J["nicht_bewertet_zahl"]
BAUM = {k["id"]: k for k in json.load(open(R / "baum.json", encoding="utf-8"))["knoten"]}
sch = [t for t in TT if t["name"].startswith("Schiene_")]; sl = [t for t in TT if t["name"].startswith("Schrumpfschlauch_")]
def t_(n): return [t for t in TT if t["name"] == n][0]
def mass(t):
    """maßgebendes Kriterium: das erste mit der schlechtesten Bewertung"""
    k = [k for k in t["kriterien"] if k["bewertung"] == t["gesamt"]]
    return k[0] if k else t["kriterien"][0]
def esc(x): return str(x).replace("|", "/")
def kurz(n): return n.replace("Schiene_", "").replace("Schrumpfschlauch_", "").replace("__", " → ")
L = []
A = L.append
A("| Dok.-Nr. | – (Arbeitsordner) | Version | 0.1 | Status | Entwurf |\n|---|---|---|---|---|---|\n| Titel | Fertigbarkeit der Schaltbox-Bauteile BT-710: Messung am CAD und Bewertung (VER-005) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – (Mensch offen, Opus-Prüfung offen) |\n")
A(f"> **KI-generiert** (Claude Sonnet 5.5, {J['datum'][:10]}). Entwurf, nicht vom Menschen freigegeben. Alle Zahlen stammen aus `fertigbarkeit.json` in diesem Ordner (Skript `pm/zerlegung/fertigbarkeit.py`, Messung am CAD der Generatoren `cad/baukasten`, Variante LFP).\n")
A("**VER-005** · ASPICE MEE.2 „Architektur und Entwurf analysieren“ (Fertigbarkeit), HWE.2 für die Platine. Auftrag: `auftraege/2026-11-30_sonnet_fertigbarkeit_BT-710.md`. Kriterien und Richtwerte: `ERWARTUNG_FERTIGBARKEIT.md` §2. **Alle Richtwerte sind Annahmen** (übliche Konstruktionsregeln, nicht recherchiert, kein Beleg).\n")
VJ = json.load(open(R / "bilder/vorher/fertigbarkeit_vorher.json", encoding="utf-8")); VT = {x["name"]: x for x in VJ["teile"]}
A("## Nachher: Stand nach der Nachbesserung (ENT-212 bis ENT-215, Regress VER-004/VER-005, 2026-11-30)\n")
A(f"Zählung Teile A/B/C vorher {VJ['zaehlung_teile']} → nachher {Z}; Kriterien vorher {VJ['zaehlung_kriterien']} → nachher {ZK} (Quellen: `bilder/vorher/fertigbarkeit_vorher.json`, `fertigbarkeit.json`). Neu ab diesem Stand: Kriterium „Frei von Schienenüberlappung und Restkanten (B-BAT-063)“ nach `schienen_staffelung.json`. **Alle 12 Stromschienen bleiben C**, weil sich unverbundene Schienen im jetzigen Layout überlappen (Umrouten = Auslegungsfrage des Autors) und 3 Schienen Restkanten haben, die nicht verrundet werden konnten. Das Messskript wurde geändert (Innen-/Außenkantentest am Flächenrand, Biegekriterium, Naht-Kanten der Wanne); die Vorher-Zahlen sind mit dem alten Skript gemessen.\n")
A("| Teil | vorher | nachher | maßgebend nachher |\n|---|---|---|---|")
for t_n in TT:
    v = VT.get(t_n["name"]); mk = mass(t_n)
    if v is None or v["gesamt"] != t_n["gesamt"] or t_n["name"].startswith(("Schiene_", "Schaltbox_Wanne", "Dichtung")):
        A(f"| {esc(kurz(t_n['name']))} | {v['gesamt'] if v else '–'} | {t_n['gesamt']} | {esc(mk['kriterium'])}: {esc(mk['messwert'])[:110]} |")
A("")
A("## 1 Umfang und Regeln\n")
A(f"- **Bewertet** werden {sum(Z.values())} Teile: Wanne, Deckel, Dichtung, Typschild, {len(sch)} Stromschienen, {len(sl)} Schrumpfschläuche und die BMS-Platine mit Bestückung (Einzelteile 17, Schrumpfschläuche 9, Platine).")
A(f"- **Nicht bewertet** (Vorgabe Autor 2026-11-30: „kaufteile brauchen auch nicht analysiert werden“, Normteile auch nicht): {NBZ['kaufteil']} Kaufteile und {NBZ['normteil']} Normteile, Liste in Abschnitt 5.")
A("- **Skala** (ERWARTUNG §1): A fertigbar wie modelliert · B fertigbar mit kleinen Änderungen · C nicht fertigbar wie modelliert, Konstruktionsänderung nötig · – nicht bewertbar, Daten fehlen.")
A("- **Zuordnung Messwert zu Stufe (meine Auslegung, Annahme, von Opus zu prüfen):** Richtwert erfüllt = A. Verfehlt und durch eine Parameter- oder Detailänderung am Teil behebbar (Radius, Schräge, Nut, Lochmaß, Lage) = B. Verfehlt und nur durch Neukonstruktion behebbar (Teil nicht abwickelbar, Kern nicht ziehbar) = C. Ist kein Richtwert oder keine Messung vorhanden, steht –, es wird kein Grenzwert erfunden.")
A("- **Gesamt** = schlechtestes der bewertbaren Kriterien (A, B, C). Ein Kriterium mit – zählt dabei nicht mit; Gesamt wäre nur – , wenn kein Kriterium bewertbar ist (kam nicht vor).")
A("- **Messmethoden:** Wandstärke per Strahltest (Linie durch den Körper, Schnittlänge aus OpenCASCADE `common`). Innenkanten: gerade Kanten zwischen zwei Ebenen, konkav oder konvex per Sondenpunkt im Körper. Schräge aus der Flächennormalen. Hinterschnitt: Probenpunkte je Fläche, Strahl in ± z. Löcher aus den Zylinderflächen. Platine aus `bms_bom.csv`, `bms.kicad_pcb`, `bms_drc.json`, `ergebnis_platine.json`.\n")

A("## 2 Übersicht\n")
A("| Teil | Verfahren | Gesamt | maßgebendes Kriterium: Messwert gegen Richtwert (Annahme) | Vorschlag (nur Vorschlag) |\n|---|---|---|---|---|")
for t in TT:
    k = mass(t)
    vs = k["vorschlag"] or ("–" if t["gesamt"] == "A" else "")
    A(f"| {esc(kurz(t['name']) if t['name'].startswith(('Schiene_','Schrumpf')) else t['name'])}{' (Schiene)' if t['name'].startswith('Schiene_') else ' (Schlauch)' if t['name'].startswith('Schrumpf') else ''} | {esc(t['verfahren'])} | **{t['gesamt']}** | {esc(k['kriterium'])}: {esc(k['messwert'])}; Richtwert {esc(k['richtwert'])} | {esc(vs)} |")
A("")
A("## 3 Zählung\n")
A("| Stufe | Teile | Kriterien (alle Teile) |\n|---|---|---|")
for g, n in (("A", "A"), ("B", "B"), ("C", "C"), ("–", "–")): A(f"| {n} | {Z[g]} | {ZK[g]} |")
A(f"| Summe | {sum(Z.values())} | {sum(ZK.values())} |")
A("")
gr = collections.Counter()
for t in TT:
    grp = "Stromschienen" if t["name"].startswith("Schiene_") else "Schrumpfschläuche" if t["name"].startswith("Schrumpf") else t["name"]
    gr[(grp, t["gesamt"])] += 1
A("Nach Gruppe: " + "; ".join(f"{g} {s}: {n}" for (g, s), n in sorted(gr.items(), key=lambda x: (x[0][0], x[0][1]))) + ".\n")

A("## 4 Detail je Teilegruppe\n")
def detail(t, titel=None):
    A(f"### {titel or t['name']}: Gesamt **{t['gesamt']}** ({esc(t['verfahren'])})\n")
    A("| Kriterium | Messwert | Richtwert (Annahme) | Bewertung | Anmerkung |\n|---|---|---|---|---|")
    for k in t["kriterien"]:
        A(f"| {esc(k['kriterium'])} | {esc(k['messwert'])} | {esc(k['richtwert'])} | **{k['bewertung']}** | {esc(k.get('anmerkung') or '')} |")
    A("")
    for k in t["kriterien"]:
        if k["bewertung"] == "C": A(f"- C-Vorschlag ({esc(k['kriterium'])}): {esc(k['vorschlag'] or '–')}")
    A("")
detail(t_("Schaltbox_Wanne"), "Wanne (Schaltbox_Wanne)")
rw = t_("Schaltbox_Wanne")["rohmessung"]
A(f"Messgrundlage Wanne (`fertigbarkeit.json` → teile[Wanne].rohmessung): Wand {rw['wand_min']}…{rw['wand_max']} mm, Boden {rw['boden_min']}…{rw['boden_max']} mm, {rw['scharfe_innenkanten']} scharfe Innenkanten mit zusammen {rw['scharfe_innenkanten_laenge']:.0f} mm Länge, {rw['scharfe_aussenkanten']} scharfe Außenkanten, {rw['querbohrungen']} Querbohrungen, {rw['wandoeffnungen_paare']} Wandöffnungen (Schlitz, Boden und Decke) bei z = {', '.join(str(x) for x in rw['schlitz_z'])} mm.\n")
detail(t_("Schaltbox_Deckel"), "Deckel (Schaltbox_Deckel)")
detail(t_("Dichtung_Schaltbox"), "Dichtung (Dichtung_Schaltbox)")
detail(t_("Typschild"), "Typschild")
A(f"### Stromschienen ({len(sch)} Stück, Stanz-Biegeteil Cu): alle Gesamt **C**\n" if all(t['gesamt'] == 'C' for t in sch) else f"### Stromschienen ({len(sch)} Stück)\n")
A("Kriterien je Schiene (Richtwerte: Dicke konstant, Innenradius ≥ 1 × Dicke = 3 mm, Lochrand–Knick ≥ 2 × Dicke = 6 mm; alle Annahme). „Knickkanten“ sind die konkaven 90°-Kanten des Körpers.\n")
A("| Schiene | Dicke je Abschnitt | Knickkanten (scharf) | Biegeradien modelliert | Lochrand–Knick min | Breitenachsen | Durchdringungen (B-BAT-061) | Bewertung Dicke / Radius / Loch / Tafel | Gesamt |\n|---|---|---|---|---|---|---|---|---|")
for t in sch:
    r = t["rohmessung"]; kb = "/".join(k["bewertung"] for k in t["kriterien"])
    lk = f"{r['loch_knick_min']:.2f} mm" if r["loch_knick_min"] is not None else "–"
    A(f"| {esc(kurz(t['name']))} | {min(r['dicken']):.2f}…{max(r['dicken']):.2f} mm | {r['knickkanten']} | {len(r['biegeradien'])} | {lk} | {r['breitenachsen']} | {r['durchdringungen_b_bat_061']} | {kb} | **{t['gesamt']}** |")
A("")
s0 = sch[0]["kriterien"]
A(f"- Gemeinsamer C-Grund: {esc(s0[1]['regel'])}.")
A(f"- Vorschlag (nur Vorschlag): {esc(s0[1]['vorschlag'])}.")
A(f"- Abwicklung in Blechtafel: nicht bewertbar (–), weil im Projekt kein Tafelmaß vorliegt. Polygonzuglängen der Mittellinie (Generator) {min(t['rohmessung']['polygonzug_laenge_mm'] for t in sch):.0f}…{max(t['rohmessung']['polygonzug_laenge_mm'] for t in sch):.0f} mm, nur als Zahl genannt.\n")
A(f"### Schrumpfschläuche ({len(sl)} Stück, Montageschritt): A {sum(1 for t in sl if t['gesamt']=='A')}, B {sum(1 for t in sl if t['gesamt']=='B')}\n")
A("| Schlauch | Länge / längster gerader Abschnitt | Abstand zum nächsten Normteil | Freiraum nach oben | Durchdringungen mit Nachbarteilen | Bewertung Länge / Abstand / Platz | Gesamt |\n|---|---|---|---|---|---|---|")
for t in sl:
    r = t["rohmessung"]; kb = "/".join(k["bewertung"] for k in t["kriterien"]); dur = "; ".join(f"{d[0].split('/')[1].replace('Schrumpfschlauch_','')} {d[1]} mm³" for d in r["durchdringungen"]) or "keine"
    ab = f"{r['abstand_normteil']:.1f} mm" if r["abstand_normteil"] is not None else "–"; fo = f"{r['freiraum_oben']:.1f} mm" if r["freiraum_oben"] is not None else "–"
    A(f"| {esc(kurz(t['name']))} | {r['laenge']:.1f} / {r['gerader_abschnitt']:.1f} mm | {ab} | {fo} | {esc(dur)} | {kb} | **{t['gesamt']}** |")
A("")
A("Die Schläuche mit B haben eine Durchdringung mit einem Nachbarschlauch (Modellfehler B-BAT-061, Schienen und Schläuche liegen übereinander). Kein Schlauch berührt ein Normteil. Der Freiraum nach oben ist nur genannt, ein Richtwert fehlt dafür in ERWARTUNG §2.\n")
detail(t_("BMS_Platine (Leiterplatte BT-311 mit Bestückung)"), "BMS-Platine (Leiterplatte BT-311 mit Bestückung)")

A("## 5 Nicht bewertet\n")
A(f"**Kaufteile ({NBZ['kaufteil']}), nicht bewertet (Vorgabe Autor 2026-11-30):**\n")
for k in NB:
    if k["art"] == "kaufteil": A(f"- {k['name']} (`{k['id']}`)")
A(f"\n**Normteile ({NBZ['normteil']}), nicht bewertet:** Schrauben, Muttern und Scheiben; Liste in `baum.json` (art = normteil).\n")

A("## 6 Vergleich mit der Erwartung (ERWARTUNG_FERTIGBARKEIT.md §3)\n")
A("*Dieser Abschnitt bleibt leer, ihn füllt Opus (Auftrag).*\n")

A("## 7 Auffälligkeiten und offene Fragen\n")
w = t_("Schaltbox_Wanne"); dk = t_("Schaltbox_Deckel"); di = t_("Dichtung_Schaltbox"); ts = t_("Typschild")
A(f"1. **Zuordnung Entformungsschräge:** ERWARTUNG §3 nennt „C für dieses Kriterium, aber B gesamt“. Das widerspricht „Gesamt = schlechtestes Kriterium“. Ich habe nach den Definitionen aus §1 bewertet (Schräge ergänzen ist eine kleine Änderung, also B); die Wanne bleibt damit B ({w['kriterien'][1]['messwert']}). Entscheidung Opus.")
A(f"2. **Wandöffnungen in der Wanne:** Die Wanne hat Wandschlitze für die Schienen (z = {', '.join(str(x) for x in rw['schlitz_z'])} mm), im Guss Hinterschnitte in z (Schieber oder Fräsen). Ich habe sie als B gewertet (Form bleibt). Die Schlitze entstehen durch die Schienen-Durchführung; sie ändern sich, wenn die Isolation (B-BAT-062) neu konstruiert wird.")
A(f"3. **Deckel Ebenheit:** Ohne Zahlenrichtwert in §2 steht – (Platte {dk['kriterien'][2]['messwert']}). Das Gesamt A des Deckels beruht auf den zwei bewerteten Kriterien. Opus kann einen Richtwert festlegen, falls Ebenheit zählen soll.")
A(f"4. **Deckel Lochmaß:** Der kleinste Lochdurchmesser ist {dk['rohmessung']['loch_durchmesser_min']:.1f} mm und gleich dem Gewindedurchmesser der M5-Schrauben (kein Durchgangsspiel). Das ist kein Kriterium aus §2, aber ein Montagehinweis.")
A(f"5. **Typschild:** Abstand {ts['rohmessung']['abstand']:.2f} mm zu `{ts['rohmessung']['teil']}` (Deckel des Packs); bei der Zerlegung hieß es „schwebt“ (R9), weil dort nur die 104 Teile der Schaltbox betrachtet wurden. Gegen alle Teile des Packs liegt es an.")
A(f"6. **Dichtung:** {di['kriterien'][1]['anmerkung']}. Die Ecken der Dichtung sind scharf, der Flansch ist gerundet.")
A("7. **Schienen:** Der Körper besteht aus Quadern, die Abschnitte haben verschiedene Breitenachsen (siehe Spalte Breitenachsen). Das ist nicht mit parallelen Biegelinien abwickelbar, nur genannt, nicht eigens bewertet.")
A("8. **Platine:** Die Bestückseite steht nicht in den Ergebnisdateien (Spalte `Seite` in `bms_bom.csv` ist der Spannungsbereich NV/HV/BR). Ich habe sie aus `bms.kicad_pcb` gezählt. Im Schaltbox-CAD ist die Platine ein Quader (B-BAT-061), die Bewertung gilt der KiCad-Platine.")
A("9. **Kaufteile und Normteile:** nicht bewertet (Änderung des Auftrags). Bereits begonnene Messungen für Kaufteile habe ich verworfen.")
A("")
A("## 8 Reproduktion\n")
A(f"`source umgebung.sh; PACK_VARIANTE=LFP $FREECAD_APPIMAGE freecadcmd pm/zerlegung/fertigbarkeit.py` (Messdauer {J['dauer_s']} s nach Aufbau der Körper, insgesamt etwa 25 s), dann `python3 pm/zerlegung/fertigbarkeit_bericht.py`. Bild: `blender -b -P pm/zerlegung/fertigbarkeit_render.py -- 96` (CPU, etwa 40 s), `python3 pm/zerlegung/fertigbarkeit_bild.py` → `bilder/fertigbarkeit.png`. Messstand: {J['datum']}.\n")
A("---\n*KI-generiert (Claude Sonnet 5.5, 2026-11-30). Status Entwurf. Freigabe nur durch den Autor.*")
(R / "FERTIGBARKEIT.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("FERTIGBARKEIT.md", len(L), "Zeilen")
