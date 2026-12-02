# KI-generiert (Claude Sonnet, 2026-11-23), Entwurf. Erzeugt video/begleittext.md aus `pm.py kontext <BT>` (nicht frei geschrieben). Auftrag video/AUFTRAG_VIDEO.md.
import subprocess, re, os, datetime
R = "/home/cae/hermes/batterie"
SZ = [(1, "BT-100", "Zelle", "1 bis 12 s"), (2, "BT-200", "Zellstack", "12 bis 24 s"), (3, "BT-300", "Regelung (BMS)", "24 bis 34 s"), (4, "BT-400", "Verkabelung", "34 bis 44 s"),
      (5, "BT-500", "Struktur", "44 bis 58 s"), (6, "BT-600", "Kühlung", "58 bis 72 s"), (7, "BT-700", "Zusatzkomponenten", "72 bis 82 s"), (8, "BT-000", "Gesamtsystem", "82 bis 110 s")]
o = ["| Dok.-Nr. | BAT-DOC-13-T | Version | 0.1 | Status | Entwurf |", "|---|---|---|---|---|---|", "| Titel | Abschlussvideo: Begleittext (DE) | Ersteller | Claude Sonnet (KI) | Prüfer | – |", "",
     "> **KI-generiert.** Erzeugt von `video/begleittext.py` aus `python3 pm/pm.py kontext <BT>` (Stand " + datetime.date.today().isoformat() + "). Im Video steht nur der Name; dieser Text begleitet es. Entwurf, nicht freigegeben.", ""]
for n, bt, name, zeit in SZ:
    txt = subprocess.run(["python3", f"{R}/pm/pm.py", "kontext", bt], capture_output=True, text=True, cwd=R).stdout
    f = f"{R}/pm/gespraeche/kontext_{bt}.md"; k = open(f).read() if os.path.exists(f) else txt
    o += [f"## Szene {n}: {bt} {name} ({zeit})", ""]
    m = re.search(r"## Ich bin\n(.*?)\n\n", k, re.S)
    if m: o += [m.group(1), ""]
    ents = [x for x in re.findall(r"### (ENT-\d+) (.*?)\n(Merkmal: .*?)\n", k) if not re.search(r"Variante: NMC\)", x[1])]   # Video zeigt Variante LFP
    if ents:
        o += ["Entscheidungen, die die Form bestimmen (Quelle: Akten `pm/entscheidungen/`):", ""]
        for e, t, mk in ents: o.append(f"- **{e}** {t.split(' (')[0]}. {mk}")
    else: o.append("Keine Entscheidungsakte zu diesem Bauteil im Kontext gefunden.")
    ra = re.search(r"## Anforderungen an mich \(Lastenheft\)\n(.*?)\n\n", k, re.S)
    if ra: o += ["", "Anforderungen:", "", ra.group(1)]
    o.append("")
# --- Kapitel Schaltbox BT-710 (Schleife 2, Auftrag auftraege/2026-12-02_sonnet_video_schaltbox.md): Zitate des Autors wörtlich aus pm/vorentwurf/BT-710/VORGABEN.md ---
vg = open(f"{R}/pm/vorentwurf/BT-710/VORGABEN.md").read()
def zit(nr):
    m = re.search(r"\| " + nr + r" \|[^|]*\|[^|]*\| („[^|]*?“|[^|]*?) \|", vg); return m.group(1).strip() if m else "(Zitat nicht gefunden)"
o += ["## Kapitel Schaltbox BT-710 (Szene 7a, nach Szene 7; ca. 45 s)", "",
      "Bild: Die Stände der Schaltbox S5, S10, S11, S12c und S12d gehen ineinander über (Rundflug). Danach zeigt das Video vier Skizzen des Autors, jeweils gefolgt vom Modell aus derselben Kamera: zuerst der alte Stand, dann S12d. Zum Schluss fährt die Kamera auf die roten, offenen Zweige 5 und 6 am Stecker HV40. Im Bild steht nur der Name.", "",
      "**Was der Autor vorgab (wörtlich aus `pm/vorentwurf/BT-710/VORGABEN.md`, Skizzen in `pm/vorentwurf/BT-710/skizzen/`)**", "",
      f"- V-002 (Skizze 2026-12-01_14-02-33, Stand S5): {zit('V-002')}",
      f"- V-004 (Skizze 2026-12-01_14-14-58, Stand S10): {zit('V-004')}",
      f"- V-008 (Skizze 2026-12-02_10-15-26, Stand S12c): {zit('V-008')}",
      f"- V-009 (Skizze 2026-12-02_10-16-00, Stand S12c): {zit('V-009')}",
      f"- V-005 (Chat 2026-12-02): {zit('V-005')}",
      f"- V-010 (Chat 2026-12-02): {zit('V-010')}", "",
      "**Was die KI daraus gemacht hat (Quelle `cad/teilmontage/VER-011_ERGEBNIS.md`, Lauf 2, Abschnitte L2.1 bis L2.7)**", "",
      "- Die KI deutete V-002 so, dass die Kabel den Kabelschuh waagerecht zur Seite verlassen, V-004 so, dass der Biegeradius auch hinter der Hülse gelten muss, V-008 und V-009 so, dass Zweig 5 senkrecht, waagerecht auf Höhe von rund 200 mm und wieder senkrecht verläuft (Deutung Opus, Spalte „Deutung“ in VORGABEN.md).",
      "- Ergebnis Stand S12d: Zweige 2 und 4 sind geroutet, die Zweige 5 und 6 sind offen. Grund laut VER-011 L2.2: Die HV40-Bolzen liegen unmittelbar vor dem Gerät Hauptschuetz_plus, zwischen Wanneninnenfläche und Gerät bleiben 6,8 mm; ein Kabelschuh mit Hülse nach oben schneidet das Gerät. Das Urteil für Lauf 2 lautet FAIL (VER-011 L2.1).",
      "- Weitere benannte Fehler: Kollisionspaare mit Kabelkörper 19 → 11 → 8 (S12b → S12c → S12d), P1i-Treffer 9 → 7 (VER-011 L2.3).",
      "- Die Kabelebene liegt nicht bei 200 mm, sondern bei etwa 221 bis 222 mm (VER-011 L2.5 Nr. 3). Der Biegeradius von 5 × D wird bei Zweig 4 mit 3 × D unterschritten, weil V-005 den Radius vorläufig nachrangig stellt (VER-011, Abschnitt L2.3).", "",
      "**Offene Lagefrage (endet das Kapitel bewusst so):** Wie sollen die HV40-Anschlüsse von Zweig 5 und 6 liegen: Hauptschuetz_plus nach +x rücken, die Brückenhöhe des Kabelschuhs am HV40 erhöhen oder die HV40-Bolzen höher setzen? Die KI hat keinen dieser Auswege umgesetzt (VER-011 L2.2 und L2.7 Nr. 1). Die Entscheidung liegt bei Opus und dem Autor.", "",
      "Darstellung (Entscheidung der KI, keine Auslegung): Wanne und Deckel sind durchsichtig, die roten Körper sind die offenen Zweige (Datei `6_offen_zweige.stl`), Kabel grün, Schienen orange. Der Renderer ist Blender Workbench, nicht EEVEE wie in den Szenen 1 bis 8, daher ein anderer Bildstil.", ""]
# --- Szene 7b Stueckliste und Anforderungen (Auftrag auftraege/2026-12-02_sonnet_video_7b_stueckliste_req.md): nur aus video/szene_7b_daten.json ---
import json as _j
d7 = _j.load(open(f"{R}/video/szene_7b_daten.json")); z7 = d7["zaehlung"]; nw = _j.load(open(f"{R}/pm/aspice/nachweise.json")); b06 = z7["req_bewertung_docs06"]
n_ok = sum(v for k, v in b06.items() if k.startswith("nachgewiesen")); n_nicht = z7["req_in_docs06"] - n_ok; n_ohne = len(nw["req_ohne_zeile_06"])
hv = next(t for t in d7["teile"] if t["label"] == "HV40")
o += ["## Szene 7b Stückliste und Anforderungen (Schaltbox S12d, ca. 30 s, direkt nach Kapitel 7a)", "",
      "Bild: Erst fliegen die Teile der Schaltbox in der Reihenfolge der Stückliste in die Wanne, am Teil steht die Positionsnummer. Dann wird der HV-Stecker HV40 hervorgehoben, daneben läuft die Kette "
      f"{hv['req'][0]} → {' / '.join(hv['ent'])} → {hv['bt']} → VER-011. Zuletzt färben sich alle Teile nach dem Nachweisstatus ihrer Anforderungen; am Rand stehen die Anforderungen als Punkte in denselben Farben. "
      "Im Bild stehen nur Kürzel und Nummern und unten der Name (Ausnahme zu Regel 1, Autor 2026-12-02).", "",
      "**Was der Autor vorgab:** Er wollte den Prozess nach Automotive SPICE im Video sehen, über die Anforderungen oder die Stückliste. Dem Vorschlag, beides in einer Szene zu zeigen, hat er zugestimmt. Kürzel und Nummern im Bild erlaubte er (2026-12-02).", "",
      "**Was die KI daraus gemacht hat (Quelle `video/szene_7b_daten.json`, erzeugt aus Stückliste, Akten und Verifikationsplan, ohne Hand-Zuordnung):**", "",
      f"- Gezeigt werden {z7['teile']} Einzelteile der Schaltbox aus {z7['positionen_im_bild']} Stücklistenpositionen. Teile je Farbe: "+", ".join(f"{k} {v}" for k, v in z7['teile_je_status'].items())+".",
      f"- Positionen je Farbe: "+", ".join(f"{k} {v}" for k, v in z7['positionen_je_status'].items())+f". Grün heißt: alle Anforderungen des Teils sind nachgewiesen. Gelb: mindestens eine ist offen, blockiert oder nur gerechnet. Rot: verfehlt, oder Zweig 5 und 6, die in VER-011 Lauf 2 offen blieben (FAIL). Grau: keine Stücklistenposition bzw. keine entschiedene Akte.",
      f"- Grau sind {z7['teile_ohne_position']} Teile, weil die Bauteile {', '.join(z7['bt_ohne_position'])} (Schienen und Laschen, Normteile, Dichtung) keine Position in `pm/bauteile/stueckliste.json` haben; {z7['teile_ohne_akte']} davon haben auch keine entschiedene Entscheidungsakte. Das ist ein Befund, keine Zuordnung der KI.",
      f"- Die Kette am Beispiel HV40: {hv['req'][0]} (Bewertung im Verifikationsplan: {hv['req_bewertung'][hv['req'][0]]}) → {', '.join(hv['ent'])} → {hv['bt']} (Stücklistenposition {', '.join(hv['pos'])}) → VER-011. VER-011 ist die Verifikation der Teilmontage Schaltbox, ihr Lauf 2 steht auf FAIL.",
      f"- Ehrlich gezählt: Von {z7['req_in_docs06']} Anforderungen im Verifikationsplan sind {n_ok} nachgewiesen und {n_nicht} nicht ({b06.get('offen', 0)} offen, {b06.get('blockiert', 0)} blockiert, {sum(v for k, v in b06.items() if k.startswith('verfehlt'))} verfehlt, {sum(v for k, v in b06.items() if k.startswith('rechnerisch'))} nur gerechnet). Dazu kommen {n_ohne} Anforderungen im Lastenheft ohne Zeile im Verifikationsplan (`docs/27a`, `docs/06`). Von den {z7['req_verknuepft']} Anforderungen, die an die gezeigten Teile hängen, ist {z7['req_je_status'].get('gruen', 0)} grün und {z7['req_je_status'].get('gelb', 0)} gelb.", ""]
o += ["## Gestaltungsentscheidungen der KI (Darstellung, keine Auslegung)", "", "- Obere Pad-Lage (BT-230 oben) erscheint erst mit der Struktur (Szene 5) und hebt in Szene 6 ab, sonst verdeckt sie den Zellblock.", "- Obere Kühlplattenhälfte (BT-610 oben) und Schaltboxdeckel (BT-710 eloxiert) erscheinen erst in der Explosion.", "- Stahl-Befestigungsmaterial BT-590 ist ausgeblendet (verdeckt Innenteile).", "- Szene 1 beginnt mit einer einzelnen Zelle (aus dem gemeinsamen BT-100-Netz abgetrennt: erste Zelle in x, erste von zwei in y), danach erscheint der Rest.", "- Ergebnisbilder (Kühlung V4p, Crash X3) werden nicht eingeblendet; die Ergebnisse stehen in den Berichten der Akten (sim/kuehlung/k3_gesamt, sim/mechanik/x3_crash_g5).", "",
     "---", "KI-generiert (Claude Sonnet). Entwurf, nicht freigegeben. Bildtext im Video nur: Thomas Schmiegelt."]
open(f"{R}/video/begleittext.md", "w").write("\n".join(o) + "\n"); print("begleittext.md", len(o), "Zeilen")
