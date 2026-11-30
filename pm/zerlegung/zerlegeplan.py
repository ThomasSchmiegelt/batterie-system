# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag 2026-11-30_sonnet_zerlegung_BT-710_abschluss (ASPICE MEE.2/HWE.2 VER-004).
"""Demontagereihenfolge der Schaltbox BT-710 aus baum.json (Skript, keine KI). Aufruf: python3 pm/zerlegung/zerlegeplan.py
Ausgabe: pm/zerlegung/BT-710/ZERLEGEPLAN.md. Werkzeug nur aus der Kopfform (Auftrag): ISO 7380 Innensechskant, ISO 4032 M8 Steckschlüssel SW 13,
ISO 4017 M5 Steckschlüssel SW 8 (CAD-Hüllquader 9,2 x 8,0 mm). Anzugsmoment: offen (R16), keine Annahme."""
import json, collections, re
from pathlib import Path
R = Path("/home/cae/hermes/batterie/pm/zerlegung/BT-710")
B = json.load(open(R / "baum.json", encoding="utf-8")); kn = {k["id"]: k for k in B["knoten"]}
Z = json.load(open(R / "zustand.json", encoding="utf-8"))
kind = collections.defaultdict(list)
for k in B["knoten"]:
    if k["eltern"]: kind[k["eltern"]].append(k)
V = sorted([k for k in B["knoten"] if k["art"] == "verbindung"], key=lambda k: int(k["id"][1:]))
def werkzeug(bez):
    if "ISO 7380" in bez: return "Innensechskantschlüssel (Linsenkopf ISO 7380)"
    if "ISO 4032" in bez: return "Steckschlüssel SW 13 (Mutter M8 nach ISO 4032)"
    if "ISO 4017" in bez: return "Steckschlüssel SW 8 (Sechskantkopf, CAD-Hüllquader 9,2 x 8,0 mm)"
    return "–"
def elemente(v):
    c = collections.Counter(x.get("bezeichnung") or x["name"] for x in kind[v["id"]]); return "; ".join(f"{n} × {b}" for b, n in c.items()) if c else "–"
def kurz(i): return kn[i]["name"].replace("_", " ")
def vz(v): return ", ".join(sorted({kurz(x) for x in v["verbindung"]["verbindet"]}))
def folge(ids): return f"{ids[0]}–{ids[-1]}" if len(ids) > 1 else ids[0]
def bereich(a, b): return [v for v in V if a <= int(v["id"][1:]) <= b]
def summe(vs):
    c = collections.Counter()
    for v in vs:
        for x in kind[v["id"]]: c[x.get("bezeichnung") or x["name"]] += 1
    return "; ".join(f"{n} × {b}" for b, n in c.items()) or "–"
def werkz_set(vs): return "; ".join(sorted({werkzeug(x.get("bezeichnung") or x["name"]) for v in vs for x in kind[v["id"]]})) or "–"
n_v = len(V); n_los = sum(1 for v in V if v["verbindung"]["loesbar"]); n_zer = n_v - n_los
n_norm = sum(1 for k in B["knoten"] if k["art"] == "normteil")
S = [  # (Nr, Titel, Verbindungen, Hinweis, nicht abbildbar)
 ("1", "Stecker lösen (Flanschschrauben)", bereich(27, 36), "Stecker HV250, HV40, NV; Entnahme erst nach Schritt 4 (Muttern V46, V48, V53, V54 halten die Schienen an den Steckern).", "teilweise: Schrauben berühren im CAD nur das Gerät, das Gegenstück in der Wand fehlt (R6, B-BAT-062)"),
 ("2", "Deckelschrauben lösen", bereich(1, 26), "26 Schrauben über dem Deckel, Reihenfolge diagonal ist nicht festgelegt (Anzugsfolge offen, R16).", "ja"),
 ("3", "Deckel abnehmen (Dichtung klemmend)", bereich(59, 59), "Teile: Schaltbox_Deckel, Druckausgleich-Kappe, Dichtung_Schaltbox. Die Kappe hat im CAD keine Halterung (R5).", "teilweise: Kappe ohne Halterung (R5)"),
 ("4", "Muttern der Stromschienen lösen", bereich(37, 54), "18 Verbindungen, 22 Muttern; an V38, V44, V52 liegen 2 bzw. 3 Muttern deckungsgleich (Modellfehler B-BAT-061, im Bild gestaffelt).", "ja (Muttern); die Bolzen sind keine eigenen Teile im CAD"),
 ("5", "Stromschienen entnehmen, Schrumpfschläuche entfernen", bereich(60, 68), "12 Stromschienen aus Cu; die Schrumpfschläuche sitzen aufgeschrumpft und werden beim Abziehen zerstört (zerstörend). 8 Schienen liegen an der Wanne an, Isolation fehlt im CAD (R7).", "teilweise: Schienen ohne Isolierträger (R7)"),
 ("6", "Kabelschuhe Plus und Minus abnehmen", [], "2 × DIN 46235 Rohrkabelschuh M8 50 mm² (Cu). Im Baum keine Verbindung, Klemmung und Kabel fehlen im CAD (R8).", "nein: Klemmung und Kabel fehlen (R8, B-BAT-062)"),
 ("7", "Geräte von der Wanne schrauben (Hauptschütze)", bereich(55, 58), "Hauptschütz plus (V55, V56), Hauptschütz minus (V57, V58).", "ja"),
 ("8", "Geräte ohne Befestigung entnehmen", [], "Pyrosicherung, Schmelzsicherung, Shunt, Vorladeschütz, Vorladewiderstand, Isolationswächter, Gassensor, BMS-Platine (134 Bauelemente, nicht einzeln demontiert), danach die Hauptschütze und die drei Stecker HV250, HV40, NV.", "nein: liegen nur auf, keine Schraube im CAD (R5, B-BAT-062)"),
 ("9", "Entgasungsventil und Typschild", [], "berühren im CAD nichts, 30 mm bzw. 1203 mm Abstand zur Wanne (R9).", "nein: ohne Befestigung im CAD (R9, B-BAT-062)"),
]
L = []
A = L.append
A("| Dok.-Nr. | VER-004-ZP | Version | 0.1 | Status | Entwurf |\n| --- | --- | --- | --- | --- | --- |\n| Titel | Zerlegeplan Schaltbox BT-710 (Demontagereihenfolge) | Ersteller | Claude Sonnet 5.5 (KI) | Prüfer | – (Opus offen) |\n")
A("> **KI-generiert** (Claude Sonnet 5.5, 2026-11-30). Entwurf, nicht vom Menschen freigegeben. Testprojekt „KI im Engineering“, kein Produkt. Anlage zu VER-004 (Zerlegung BT-710), ASPICE MEE.2/HWE.2. Erzeugt von `pm/zerlegung/zerlegeplan.py` aus `pm/zerlegung/BT-710/baum.json`, nicht von Hand bearbeiten.\n")
A("# Zerlegeplan Schaltbox BT-710\n")
A("## Zweck und Grundlage\nDemontagereihenfolge aus den Verbindungen des Zerlegungsbaums: lösbare Verbindungen zuerst, von außen nach innen. Grundlage ist der CAD-Stand der Variante LFP (`pm/zerlegung/BT-710/baum.json`, Stufe D3/D4). Der Plan ist **aus dem CAD abgeleitet**, nicht aus einer Montageanweisung. Wo das CAD keine Befestigung hat, steht das in der Spalte „im CAD abbildbar“ (B-BAT-062).\n")
A(f"**Zahlen** (aus `baum.json`): {len(kn)} Knoten, {len([k for k in kn.values() if k['art'] in ('einzelteil','kaufteil','normteil','werkstoff')])} Körperknoten, {n_norm} Normteile, {n_v} Verbindungen, davon {n_los} lösbar (Schrauben/Muttern {sum(1 for v in V if v['verbindung']['art']=='schrauben')}, klemmend {sum(1 for v in V if v['verbindung']['art']=='klemmen')}) und {n_zer} zerstörend (aufgeschrumpft).\n")
A("**Anzugsmoment:** für alle Schraubverbindungen **offen (R16)**: im Projekt gibt es dafür weder Akte noch Annahme (`pm/zerlegung/BT-710/rueckfragen.json`, an den Autor gemeldet). **Festigkeitsklassen** der Normteile sind Annahmen (R11). Schraubenlängen aus dem CAD sind keine Normlängen (R12).\n")
A("## Reihenfolge (Schritte)\n")
A("| Schritt | Tätigkeit | Verbindungen | Elemente (Norm × Stückzahl) | Werkzeug | lösbar | Anzugsmoment | im CAD abbildbar (B-BAT-062) |\n|---|---|---|---|---|---|---|---|")
for nr, t, vs, h, nab in S:
    if vs:
        los = "nein (zerstörend)" if all(not v["verbindung"]["loesbar"] for v in vs) else "ja"
        wk = "Schneidwerkzeug oder Heißluft, Schlauch wird zerstört (Annahme zur Tätigkeit)" if los.startswith("nein") else werkz_set(vs)
        if nr == "3": wk = "von Hand (Deckel abheben); Klemmung nur durch die Deckelschrauben (V59)"; el = "Dichtung EPDM (Einzelteil)"
        elif nr == "5": el = "12 × Stromschiene (Cu, Einzelteil); 9 × Schrumpfschlauch (Werkstoff Kunststoff)"
        else: el = summe(vs)
        mom = "–" if nr in ("3", "5") else "offen (R16)"
        if nr == "5": los = "Schrauben/Muttern gelöst, Schlauch: nein (zerstörend)"
        A(f"| {nr} | {t} | {folge([v['id'] for v in vs])} ({len(vs)}) | {el} | {wk} | {los} | {mom} | {nab} |")
    else:
        el = {"6": "2 × DIN 46235 Rohrkabelschuh M8 50 mm²", "8": "8 Kaufteile bzw. Platine ohne Befestigung, dazu 2 Hauptschütze und 3 Stecker (siehe Hinweis)", "9": "Entgasungsventil, Typschild (je 1)"}[nr]
        A(f"| {nr} | {t} | – | {el} | von Hand (kein Befestigungselement im CAD) | – (keine Verbindung im Baum) | – | {nab} |")
A("\nHinweise zu den Schritten:\n")
for nr, t, vs, h, nab in S: A(f"- **Schritt {nr}:** {h}")
A("\n## Verbindungen einzeln (Anhang)\nJede Zeile ein Verbindungsknoten aus `baum.json` (Feld `verbindung`). Reihenfolge innerhalb eines Schritts nach Verbindungsnummer, nicht nach Zugänglichkeit.\n")
A("| Schritt | Verbindung | Art | verbindet | Elemente | Werkzeug | lösbar | Anzugsmoment | Hinweis aus baum.json |\n|---|---|---|---|---|---|---|---|---|")
sch_von = {}
for nr, t, vs, h, nab in S:
    for v in vs: sch_von[v["id"]] = nr
for v in V:
    w = v["verbindung"]; el = elemente(v); bez = (kind[v["id"]][0].get("bezeichnung") or kind[v["id"]][0]["name"]) if kind[v["id"]] else ""
    wk = werkzeug(bez) if w["art"] == "schrauben" else ("von Hand" if w["art"] == "klemmen" else "zerstörend entfernen")
    mom = w.get("anzugsmoment", "–") if w["art"] == "schrauben" else "–"
    A(f"| {sch_von[v['id']]} | {v['id']} | {w['art']} | {vz(v)} | {el} | {wk} | {'ja' if w['loesbar'] else 'nein (zerstörend)'} | {mom} | {(v.get('hinweis') or '–').replace('|', '/')} |")
A("\n## Normteile gesamt (zustand.json, normteil_summenliste)\n\n| Normteil | Stückzahl |\n|---|---|")
for k_, n in Z["normteil_summenliste"].items(): A(f"| {k_} | {n} |")
A(f"| **Summe** | **{sum(Z['normteil_summenliste'].values())}** |")
A("\n## Offene Punkte\n- **R16** Anzugsmomente aller Schraubverbindungen (Autor, keine Annahme eingesetzt).\n- **R5–R9 / B-BAT-062** Befestigungen, Isolierträger, Kabelklemmung fehlen im CAD; Schritte 1, 3, 5 sind nur teilweise, Schritte 6, 8, 9 nicht abbildbar.\n- **B-BAT-061** deckungsgleiche Muttern und Schrumpfschläuche (Modellfehler im Generator); die Stückzahl der Muttern im Plan folgt dem CAD, nicht der realen Anlage.\n- **R11, R12** Festigkeitsklassen und Schraubenlängen sind Annahmen bzw. keine Normlängen.\n- Das Werkzeug folgt nur aus der Kopfform (Innensechskantgröße ist nicht angegeben, keine Annahme).\n- Demontage von Platine und Bauelementen (134) ist nicht Teil dieses Plans.\n")
A("\n---\n*KI-generiert (Claude Sonnet 5.5, 2026-11-30). Status Entwurf, Prüfer offen. Freigabe nur durch den Autor.*\n")
(R / "ZERLEGEPLAN.md").write_text("\n".join(L), encoding="utf-8"); print("ok", len(L))
