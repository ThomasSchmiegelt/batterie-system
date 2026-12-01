"""KI-generiert (Claude Sonnet 5.5, 2026-12-01), Auftrag Opus auftraege/2026-12-01_sonnet_wissensnetz_vernetzung.md (SUP.8/SUP.1, REQ-D14). Status: Entwurf.
wissensnetz_vernetzung.py -- Vernetzung des Obsidian-Tresors wissen/ und Ebene Normteile/Befestigungselemente.

Wird von wissensnetz_obsidian.py nach dem Anlegen aller Notizen (nach den Textkopien, vor dem Schreiben) aufgerufen:
    VN.ergaenze(notes, bodies, D, ROOT)
Es ändert nur das Notizen-Wörterbuch `notes` (Schlüssel ohne .md), nichts auf der Platte.

Neue Kanten nur aus echten Verweisen (kein Raten):
  1. Akten (pm/entscheidungen), Befunde (BEFUNDE.md), Dokumente (docs/*.md und alle als Kopie geholten Dateien): IDs im Text
     ENT-, B-BAT-, REQ-, BT-, BAT-DOC-NN, docs/NN, Recherche-IDs W/P/T und `belege` -> Wikilinks im Abschnitt "Verweise aus dem Text".
  2. Recherche <-> Akten: Rückverweis "Genutzt in" in der Recherche-Notiz; Bauteile über die Akten.
  3. Folienbaustein-Kopie <-> Baustein, Vorgang (Dateiname = Vorgang-ID), Folienplan.
  4. Was danach noch <= 1 Nachbarn hat: Recherche -> Sammelknoten "Recherchefeld ..." (Gebiet aus Spalte `wozu` der themen_*.tsv).
Neue Ebene: Normteil/<Typ> (aus pm/zerlegung/BT-710/baum.json und teile.json, Pack-Zahlen aus cad/baukasten/ausgabe/ergebnis_LFP.json,
Normmaße aus cad/baukasten/annahmen_g5.json) und Sammelknoten/{Befestigungselemente, Elektrische Verbindungselemente, Dichtelemente}.
"""
import json, re
from pathlib import Path

KOPF = "> KI-generiert, erzeugt aus pm/plan/wissensnetz_vernetzung.py (Entwurf) – nicht von Hand bearbeiten"
RE_REC = re.compile(r"(?<![-–…\w/.])([WPT]\d{2}[a-z]?)\b")
RE_RANGE = re.compile(r"REQ-[PD]\d+\s*(?:…|\.\.\.|–|-|bis)\s*[PD]?\d+")
RE_WL = re.compile(r"(?<!!)\[\[([^\]]+)\]\]")
MAXN = 300   # Obergrenze je Verweisliste

SAMMEL = {
    "Befestigungselemente": "Schrauben, Muttern, Scheiben, Bolzen, Niete, Clips",
    "Elektrische Verbindungselemente": "Kabelschuhe, Abgriffbolzen, Stecker, Schrumpfschlauch an der Crimpstelle",
    "Dichtelemente": "Dichtungen",
}


def safe(s): return re.sub(r"[^\w.\-]+", "_", s).strip("_")


def _lk(key, alias=None):
    return f"[[{key}|{alias}]]" if alias else f"[[{key}]]"


def _cut(ids):
    ids = sorted(ids)
    return ids[:MAXN], max(0, len(ids) - MAXN)


# ---------------------------------------------------------------- Verweise im Text
def refs(text, notes, nr2key, docnum2key):
    """Notizschlüssel, auf die der Text (nur echte IDs) verweist, nach Art gruppiert."""
    t = RE_RANGE.sub("", text)
    out = {"Entscheidung": set(), "Befund": set(), "Anforderung": set(), "Bauteil": set(), "Recherche": set(), "Dokument": set()}
    for m in re.finditer(r"\bENT-\d+\b", t):
        if f"Entscheidung/{m.group(0)}" in notes: out["Entscheidung"].add(f"Entscheidung/{m.group(0)}")
    for m in re.finditer(r"\bB-BAT-\d+\b", t):
        if f"Befund/{m.group(0)}" in notes: out["Befund"].add(f"Befund/{m.group(0)}")
    for m in re.finditer(r"\bREQ-[PD]\d+\b", t):
        if f"Anforderung/{m.group(0)}" in notes: out["Anforderung"].add(f"Anforderung/{m.group(0)}")
    for m in re.finditer(r"\bBT-\d{3}\b", t):
        if f"Bauteil/{m.group(0)}" in notes: out["Bauteil"].add(f"Bauteil/{m.group(0)}")
    for m in RE_REC.finditer(t):
        if f"Recherche/{m.group(1)}" in notes: out["Recherche"].add(f"Recherche/{m.group(1)}")
    for m in re.finditer(r"\bBAT-DOC-(\d+[a-z]?)\b", t):
        k = nr2key.get(m.group(1).lstrip("0") or "0")
        if k: out["Dokument"].add(k)
    for m in re.finditer(r"\bdocs/(\d{2}[a-z]?)(?:_[\w.\-]*)?", t):
        k = docnum2key.get(m.group(1))
        if k: out["Dokument"].add(k)
    for m in re.finditer(r"[\w./\-]+\.(?:md|json|csv|tsv)\b", t):   # Dateipfade nur, wenn schon eine Nachweis-/Dokument-Notiz existiert
        p = m.group(0)
        for k in (f"Nachweis/{re.sub(r'[^\w.-]+', '_', p).strip('_')}",):
            if k in notes: out["Dokument"].add(k)
    return out


def abschnitt(titel, r, notes, self_key):
    z = []
    for art in ("Entscheidung", "Befund", "Anforderung", "Bauteil", "Recherche", "Dokument"):
        ks = {k for k in r[art] if k != self_key and k in notes}
        if not ks: continue
        lst, rest = _cut(ks)
        z.append(f"**{art}**\n" + "\n".join(f"- {_lk(k, k.split('/', 1)[1] if art != 'Dokument' else None)}" for k in lst)
                 + (f"\n- … und {rest} weitere" if rest else ""))
    return (f"\n\n## {titel}\n\n" + "\n\n".join(z) + "\n") if z else ""


def anhaengen(notes, key, text):
    if text and key in notes: notes[key] = notes[key].rstrip("\n") + text


def grad(notes, ohne=("Start",)):
    """Nachbarn je Notiz (ein- und ausgehende Wikilinks, ohne Einstiegsnotiz)."""
    nb = {k: set() for k in notes}
    for k, t in notes.items():
        if k in ohne: continue
        for m in RE_WL.finditer(t):
            z = m.group(1).replace("\\|", "|").split("|")[0].split("#")[0]
            if z in notes and z != k and z not in ohne: nb[k].add(z); nb[z].add(k)
    return nb


# ---------------------------------------------------------------- Normteile
def lese_json(p):
    return json.loads(p.read_text())


def normteile(notes, D, ROOT):
    """Ebene Normteil/ und Sammelknoten/. Rückgabe: Kennzahlen für den Bericht."""
    pz = ROOT / "pm/zerlegung/BT-710"
    baum = lese_json(pz / "baum.json"); teile = lese_json(pz / "teile.json")["teile"]
    pack = {p["pos"]: p for p in lese_json(ROOT / "cad/baukasten/ausgabe/ergebnis_LFP.json")["positionen"]}
    ann = lese_json(ROOT / "cad/baukasten/annahmen_g5.json")
    zk = {k["knoten"]: k for k in D.get("zerlegung", {}).get("BT-710", {}).get("knoten", [])}
    zkey = lambda i: f"Zerlegung/BT-710/{zk[i]['datei']}" if i in zk else None
    kn = {k["id"]: k for k in baum["knoten"]}
    nt = [k for k in baum["knoten"] if k.get("art") == "normteil"]
    ent_exist = lambda e: f"Entscheidung/{e}" in notes
    moment_ent = sorted({f.stem for f in (ROOT / "pm/entscheidungen").glob("ENT-*.md") if re.search(r"Anzugsmoment[^\n]*\d+[,.]?\d*\s*Nm", f.read_text())})

    def body(prefix=None, m=None, gen=None):
        def f(t):
            if gen and t["generator"] != gen: return False
            if prefix and not t["name"].startswith(prefix): return False
            return not m or f"_M{m}_" in t["name"]
        return f

    # id, Name, Sammelknoten, Norm (Text), Baum-Filter, Körper-Filter (teile.json), Pack-Position, Annahmeschlüssel, Hinweis
    T = [
        ("ISO_7380_Linsenkopf_M5", "ISO 7380 Linsenkopfschraube M5 (M5×12)", "Befestigungselemente", "ISO 7380",
         lambda k: (k.get("bezeichnung") or "").startswith("ISO 7380 M5×12"), body("Linsenkopf_", "5"), "590.1", ["A_g54_iso7380_mm"], ""),
        ("ISO_7380_Linsenkopf_M4", "ISO 7380 Linsenkopfschraube M4", "Befestigungselemente", "ISO 7380",
         lambda k: (k.get("bezeichnung") or "").startswith("ISO 7380 M4"), body("Linsenkopf_", "4"), "590.1", ["A_g54_iso7380_mm"], "Nur außerhalb der Schaltbox (teile.json: in_schaltbox falsch)."),
        ("ISO_4032_Sechskantmutter_M8", "ISO 4032 Sechskantmutter M8", "Befestigungselemente", "ISO 4032",
         lambda k: (k.get("bezeichnung") or "").startswith("ISO 4032"), body("Mutter_", "8"), "590.1", ["A_g54_mutter_mm"], ""),
        ("ISO_7089_Scheibe_M8", "ISO 7089 Scheibe M8", "Befestigungselemente", "ISO 7089",
         lambda k: (k.get("bezeichnung") or "").startswith("ISO 7089"), body("Scheibe_"), "440.2", ["A_g7_scheibe_mm"], "Im CAD Teil der Stromschienen-Montage (Generator verbinder.stromschiene)."),
        ("ISO_4017_Sechskantschraube", "ISO 4017 Sechskantschraube (M4 bis M8)", "Befestigungselemente", "ISO 4017",
         lambda k: (k.get("bezeichnung") or "").startswith("ISO 4017"), body("Sechskant_"), "590.1", ["A_g54_iso4017_mm"], "Typ im Pack-CAD vorgesehen (normteile.py), Stückzahl je Typ nicht ausgewiesen."),
        ("ISO_10642_Senkschraube_M5", "ISO 10642 Senkschraube M5", "Befestigungselemente", "ISO 10642",
         lambda k: (k.get("bezeichnung") or "").startswith("ISO 10642"), body("Senkkopf_"), "590.1", ["A_g54_iso10642_mm"], "Typ im Pack-CAD vorgesehen (normteile.py), Stückzahl je Typ nicht ausgewiesen."),
        ("Gewindebolzen_M8_Bolzenverlaengerung", "Gewindebolzen M8 (Bolzenverlängerung am Gerätebolzen)", "Befestigungselemente", "keine Norm (Annahme)",
         lambda k: False, body("Bolzenverlaengerung_"), "440.2", ["A_g7_bolzen_ueberstand_mm"], ""),
        ("Clip", "Clip (Pos. 590.3)", "Befestigungselemente", "offen",
         lambda k: False, lambda t: False, "590.3", [], "Nur in der Pack-Montage (ergebnis_LFP.json), nicht in der Zerlegung BT-710."),
        ("DIN_46235_Rohrkabelschuh_M8", "DIN 46235 Rohrkabelschuh M8, 50 mm²", "Elektrische Verbindungselemente", "DIN 46235 (Annahme, Maß in D3 prüfen)",
         lambda k: (k.get("norm") or "").startswith("DIN 46235"), body("Kabelschuh_"), "590.2", ["A_g5_kabelschuh_m8_50_mm", "A_g54_kabelschuh_huelse_wand_mm"], ""),
        ("Abgriffbolzen_M8", "Abgriffbolzen M8 (Einpressbolzen auf der Hauptschiene)", "Elektrische Verbindungselemente", "keine Norm (Kaufteil, Annahme)",
         lambda k: False, body("Abgriffbolzen_"), "440.2", ["A_g7_abgriffbolzen_mm"], ""),
        ("Schrumpfschlauch_Kabelschuh", "Schrumpfschlauch an Kabelschuh und Hülse", "Elektrische Verbindungselemente", "offen",
         lambda k: False, body("Schrumpfschlauch_"), "590.4", ["A_g7_schrumpf_kabelende_mm"], "In der Zerlegung sind die 16 Verbindungen als „aufschrumpfen“ geführt, nicht als Normteil-Knoten."),
        ("Flachdichtung_Schaltbox_EPDM", "Flachdichtung Schaltbox (EPDM 3×3 mm)", "Dichtelemente", "keine Norm (Eigenteil)",
         lambda k: False, body("Dichtung_"), "580.1", ["A_g6_dichtung_eckradius_mm"], "Entscheidung ENT-214."),
    ]
    zuordnung = {}   # baum-id -> typ-id
    for t in T:
        for k in nt:
            if t[4](k):
                if k["id"] in zuordnung: raise SystemExit(f"Normteilknoten {k['id']} passt zu zwei Typen: {zuordnung[k['id']]} und {t[0]}")
                zuordnung[k["id"]] = t[0]
    lose = [k for k in nt if k["id"] not in zuordnung]
    if lose: print("WARNUNG Normteilknoten ohne Typ:", [k["id"] for k in lose][:5], len(lose))
    gez = sum(1 for k in nt if k["id"] in zuordnung)

    stat = []
    mitglieder = {s: [] for s in SAMMEL}
    for tid, name, sam, norm, fb, fk, pos, akeys, hinw in T:
        knoten = [k for k in nt if zuordnung.get(k["id"]) == tid]
        koerper = [x for x in teile if fk(x)]
        n_baum = sum(k.get("menge") or 1 for k in knoten)
        n_cad = len(koerper)
        werk = sorted({k.get("werkstoff") for k in knoten if k.get("werkstoff")} | {x.get("werkstoff") for x in koerper if x.get("werkstoff")})
        mass = sorted({k["masse_kg"] for k in knoten if k.get("masse_kg") is not None})
        pk = pack.get(pos)
        bts = sorted({x["bt"] for x in koerper if x.get("bt")} | ({"BT-710"} if knoten else set()) | ({pk["bt"]} if pk and pk.get("bt") else set()))
        feste = sorted({k.get("festigkeit") for k in knoten if k.get("festigkeit")})
        groessen = sorted({k.get("groesse") for k in knoten if k.get("groesse")})
        pk = pack.get(pos)
        # Annahmen
        az = []; ents = set()
        for a in akeys:
            if a not in ann: print(f"WARNUNG: Annahmeschlüssel {a} fehlt in cad/baukasten/annahmen_g5.json (Typ {tid})"); az.append(f"- `{a}`: Schlüssel nicht gefunden (Warnung beim Erzeugen)"); continue
            v = ann[a]; w = v.get("wert") if isinstance(v, dict) else v; h = (v.get("herkunft", "") if isinstance(v, dict) else "")
            az.append(f"- `{a}` = {json.dumps(w, ensure_ascii=False)} – {h[:240]}"); ents |= set(re.findall(r"ENT-\d+", h))
        if tid == "Flachdichtung_Schaltbox_EPDM": ents.add("ENT-214")
        for k in knoten: ents |= set(re.findall(r"ENT-\d+", str(k.get("beleg") or "") + str(k.get("hinweis") or "")))
        ents = sorted(e for e in ents if ent_exist(e))
        # Zerlegungsknoten und deren Verbindungsknoten
        zl = []; vl = []
        for k in knoten:
            z = zkey(k["id"]);
            if z and z in notes: zl.append(z)
            e = kn.get(k.get("eltern"))
            if e and e.get("art") == "verbindung" and zkey(e["id"]) in notes: vl.append(zkey(e["id"]))
        zl = sorted(set(zl)); vl = sorted(set(vl))
        mom = f"offen (R16: weder Akte noch Annahme, siehe pm/zerlegung/BT-710/ZERLEGEPLAN.md)" if not moment_ent else "Akten: " + ", ".join(moment_ent)
        z = (f"---\ntyp: normteil\nsammelknoten: {json.dumps(sam, ensure_ascii=False)}\nnorm: {json.dumps(norm, ensure_ascii=False)}\n"
             f"anzahl_zerlegung_BT710: {n_baum}\nanzahl_cad_koerper_BT710: {n_cad}\ntags: [\"normteil\", \"sammel/{sam.replace(' ', '_')}\"]\n---\n"
             f"# {name}\n\n{KOPF}\n\n- Sammelknoten: {_lk('Sammelknoten/' + sam.replace(' ', '_'), sam)}\n- Norm: {norm}\n"
             f"- Größe: {'; '.join(groessen) or 'siehe Normmaße unten'}\n- Werkstoff: {', '.join(werk) or 'offen'}\n"
             f"- Masse je Stück (baum.json): {', '.join(f'{m:g} kg' for m in mass) or 'offen'}\n"
             f"- Festigkeitsklasse: {', '.join(feste) or 'offen'}\n- Anzugsmoment: {mom}\n"
             f"- Anzahl in der Zerlegung BT-710 (`pm/zerlegung/BT-710/baum.json`, Knoten art normteil): {n_baum}\n"
             f"- Anzahl CAD-Körper in der Schaltbox-Auswahl (`pm/zerlegung/BT-710/teile.json`): {n_cad}\n"
             f"- Anzahl im Pack-CAD, Position {pos} (`cad/baukasten/ausgabe/ergebnis_LFP.json`): "
             + (f"{pk['ist']} (alle Typen der Position zusammen)" if pk else "Position nicht vorhanden") + "\n"
             + (f"- Hinweis: {hinw}\n" if hinw else "") +
             f"\n## Akte bzw. Annahme (Normmaß)\n" + ("\n".join(az) or "- keine Annahme im CAD benannt (offen)") + "\n"
             + ("\n## Entscheidungen\n" + "\n".join(f"- {_lk('Entscheidung/' + e, e)}" for e in ents) + "\n" if ents else "")
             + "\n## Bauteile\n" + ("\n".join(f"- {_lk('Bauteil/' + b, b)}" for b in bts if f'Bauteil/{b}' in notes) or "- –") + "\n"
             + "\n## Zerlegungsknoten (BT-710), die dieses Normteil nutzen\n" + ("\n".join(f"- {_lk(x)}" for x in zl) or "- keiner im aktuellen baum.json") + "\n"
             + ("\n## Verbindungsknoten\n" + "\n".join(f"- {_lk(x)}" for x in vl) + "\n" if vl else ""))
        notes[f"Normteil/{tid}"] = z
        mitglieder[sam].append((tid, name, n_baum, n_cad))
        stat.append(dict(id=tid, name=name, sammel=sam, baum=n_baum, cad=n_cad, pack=(pk or {}).get("ist"), pos=pos))
    # Sammelknoten
    kauf = [k for k in baum["knoten"] if k.get("art") == "kaufteil" and k["name"] in ("HV250", "HV40", "NV") and zkey(k["id"]) in notes]
    for s, beschr in SAMMEL.items():
        zeilen = "\n".join(f"- {_lk('Normteil/' + t, n)} – Zerlegung BT-710: {b} Stk, CAD-Körper: {c}" for t, n, b, c in mitglieder[s]) or "- –"
        extra = ""
        if s == "Elektrische Verbindungselemente":
            extra = "\n## Stecker (Kaufteile in der Zerlegung BT-710, keine Normteile)\n" + "\n".join(f"- {_lk(zkey(k['id']), k['name'])}" for k in kauf) + "\n"
        notes[f"Sammelknoten/{s.replace(' ', '_')}"] = (f"---\ntyp: sammelknoten\ntags: [\"sammelknoten\", \"normteil_ebene\"]\n---\n# {s}\n\n{KOPF}\n\n"
            f"- Inhalt: {beschr}\n- Ebene: Normteile und Befestigungselemente (Autor 2026-12-01)\n\n## Normteiltypen\n{zeilen}\n{extra}"
            f"\n## Einordnung\n- Zerlegung: {_lk('Bauteil/BT-710', 'BT-710')}, Pack-Normteile: {_lk('Bauteil/BT-590', 'BT-590')}\n")
    return dict(typen=stat, baum_normteile=len(nt), zugeordnet=gez, nicht_zugeordnet=len(lose), kaufteil_stecker=len(kauf), bodies=len(teile))


# ---------------------------------------------------------------- Recherchefelder
def feld(wozu, datei):
    w = wozu.lower()
    if re.search(r"\b(un r\d+|eu 20\d\d|fmvss|gb/?t? ?\d|iec|nasa|us-dod|automotive spice|norm|regelwerk|verordnung)", w): return "Normen und Regelwerke"
    if re.search(r"crash|pfahl|seitenaufprall", w): return "Crash"
    if re.search(r"kost|preis", w): return "Kosten"
    if re.search(r"k[üu]hl|wärme|thermisch", w): return "Kühlung und Wärme"
    if re.search(r"bms|elektr|kabel|strom|spannung|schütz|schnellladen|steuerung|platine|luftstrecke|ersatzschaltbild|impedanz|messung", w): return "Elektrik und Steuerung"
    if re.search(r"gehäuse|struktur|werkstoff|strangpress|verstrebung|fixierung|einbau|zusammenbau|pack", w): return "Pack, Gehäuse und Mechanik"
    if re.search(r"chemie|zell|blade|lfp|nmc|festkörper|sicherheit|entgas", w): return "Zelle und Chemie"
    return {"themen_werkzeuge": "Werkzeuge und Simulation", "themen_patente": "Patentrecherche, übrige", "themen_wissen": "Wissen, übrige"}[datei]


# ---------------------------------------------------------------- Hauptfunktion
def ergaenze(notes, bodies, D, ROOT):
    vor = grad(notes)
    nr2key, docnum2key = {}, {}
    for d in D.get("dokumente", []):
        k = f"Dokument/{safe(d['stem'])}"
        m = re.search(r"BAT-DOC-(\d+[a-z]?)", d.get("nr") or "")
        if m: nr2key[m.group(1).lstrip("0") or "0"] = k
        n = re.match(r"(\d{2}[a-z]?)_", d["stem"])
        if n: docnum2key.setdefault(n.group(1), k)
    nr2key.update({str(int(a)): b for a, b in [(n, docnum2key[n]) for n in docnum2key if re.fullmatch(r"\d{2}", n)] if str(int(a)) not in nr2key})   # BAT-DOC-NN = Nummer der Datei
    stat = {}

    # 1. Akten
    nent = 0; rueck = {}   # Recherche-Schlüssel -> [Entscheidung-Schlüssel]
    for f in sorted((ROOT / "pm/entscheidungen").glob("ENT-*.md")):
        key = f"Entscheidung/{f.stem}"
        if key not in notes: continue
        t = f.read_text(); r = refs(t, notes, nr2key, docnum2key)
        mb = re.search(r"^belege:\s*\[([^\]]*)\]", t, re.M)
        if mb: r["Recherche"] |= {f"Recherche/{x.strip()}" for x in mb.group(1).split(",") if f"Recherche/{x.strip()}" in notes}
        anhaengen(notes, key, abschnitt("Verweise aus dem Text der Akte", r, notes, key))
        for x in r["Recherche"]: rueck.setdefault(x, set()).add(key)
        nent += 1
    # 2. Befunde
    nb = 0
    bf = (ROOT / "BEFUNDE.md").read_text()
    for m in re.finditer(r"^## (B-BAT-\d+)[^\n]*\n(.*?)(?=^## |\Z)", bf, re.M | re.S):
        key = f"Befund/{m.group(1)}"
        if key not in notes: continue
        r = refs(m.group(0), notes, nr2key, docnum2key)
        anhaengen(notes, key, abschnitt("Verweise aus dem Befundtext", r, notes, key)); nb += 1
        for x in r["Recherche"]: rueck.setdefault(x, set()).add(key)
    # 3. Dokumente (geplante docs und alle Kopien)
    nd = 0
    dok_quelle = {f"Dokument/{safe(d['stem'])}": ROOT / d["datei"] for d in D.get("dokumente", [])}
    for key in [k for k in notes if k.startswith("Dokument/")]:
        src = bodies.get(key) or dok_quelle.get(key)
        if not src or not Path(src).is_file(): continue
        try: t = Path(src).read_text(errors="replace")
        except OSError: continue
        r = refs(t, notes, nr2key, docnum2key)
        extra = ""
        if "praesentation/bausteine/" in str(src):   # Folienbaustein-Kopie: Dateiname = Vorgang-ID, Folienplan
            stem = Path(src).stem
            vid = next((k["id"] for k in D["knoten"] if k["id"].upper() == stem.split("_")[0].upper()), None)
            bk = "Baustein/" + safe(stem)
            ex = f"- Baustein-Notiz: {_lk(bk)}\n" if bk in notes else ""
            ex += f"- Vorgang: {_lk('Vorgang/' + vid, vid)}\n" if vid and f"Vorgang/{vid}" in notes else ""
            ex += f"- Folienplan: {_lk('Dokument/praesentation__STORYBOARD')}\n" if "Dokument/praesentation__STORYBOARD" in notes and key != "Dokument/praesentation__STORYBOARD" else ""
            extra = f"\n\n## Folienbaustein\n\n{ex}" if ex else ""
        a = abschnitt("Verweise aus dem Text", r, notes, key)
        if a or extra:
            # vor dem Kopierabschnitt einfügen, damit die Verweise oben stehen
            kopf, sep, rest = notes[key].partition("\n\n## Inhalt")
            notes[key] = kopf.rstrip("\n") + extra + a + (sep + rest if sep else "\n"); nd += 1
    # 4. Folienbausteine: Baustein-Notiz -> Kopie (Rückverweis steht schon über die Kopie), Vorgang falls vorhanden ergänzt 3.
    # 5. Recherche: Rückverweis, Bauteile über die Akten
    nr = 0
    ent_bt = {}
    for f in (ROOT / "pm/entscheidungen").glob("ENT-*.md"):
        m = re.search(r"^bauteile:\s*\[([^\]]*)\]", f.read_text(), re.M)
        ent_bt[f"Entscheidung/{f.stem}"] = [b.strip() for b in m.group(1).split(",")] if m else []
    for key in [k for k in notes if k.startswith("Recherche/")]:
        es = rueck.get(key, set())
        if not es: continue
        lst, rest = _cut(es)
        bts = sorted({b for e in es for b in ent_bt.get(e, []) if f"Bauteil/{b}" in notes})
        z = "\n\n## Genutzt in (Akten und Befunde mit diesem Beleg)\n\n" + "\n".join(f"- {_lk(e, e.split('/', 1)[1])}" for e in lst) + (f"\n- … und {rest} weitere" if rest else "")
        if bts: z += "\n\n## Bauteile (über diese Akten)\n\n" + "\n".join(f"- {_lk('Bauteil/' + b, b)}" for b in bts[:60])
        kopf, sep, rest_ = notes[key].partition("\n\n## Inhalt")
        notes[key] = kopf.rstrip("\n") + z + "\n" + (sep + rest_ if sep else ""); nr += 1
    # 6. Normteil-Ebene
    stat["normteile"] = normteile(notes, D, ROOT)
    # 7. Recherchefelder für Themen, die noch lose sind
    nb_ = grad(notes)
    wozu = {}
    for datei in ("themen_wissen", "themen_werkzeuge", "themen_patente"):
        f = ROOT / "forschung" / f"{datei}.tsv"
        for z in f.read_text().splitlines():
            if z.strip() and not z.startswith("#"):
                p = z.split("\t"); wozu[p[0]] = (p[3] if len(p) > 3 else "", datei)
    felder = {}
    for key in sorted(k for k in notes if k.startswith("Recherche/")):
        if len(nb_[key]) <= 1:
            nr_ = key.split("/")[1]
            if nr_ not in wozu: print("WARNUNG: Recherchethema ohne Zeile in themen_*.tsv:", nr_); continue
            fd = feld(*wozu[nr_]); felder.setdefault(fd, []).append(nr_)
    for fd, ids in felder.items():
        sk = "Sammelknoten/Recherchefeld_" + re.sub(r"[^\w]+", "_", fd).strip("_")
        notes[sk] = (f"---\ntyp: sammelknoten\ntags: [\"sammelknoten\", \"recherchefeld\"]\n---\n# Recherchefeld {fd}\n\n{KOPF}\n\n"
                     f"- Zweck: Sammelknoten für Recherchethemen, die sonst nur eine Verbindung hätten. Gebiet abgeleitet aus Spalte `wozu` der `forschung/themen_*.tsv` (Stichwortregel in `feld()`).\n\n## Themen\n"
                     + "\n".join(f"- {_lk('Recherche/' + i, i)} – {wozu[i][0][:100]}" for i in ids) + "\n")
        for i in ids:
            kopf, sep, rest_ = notes[f"Recherche/{i}"].partition("\n\n## Inhalt")
            notes[f"Recherche/{i}"] = kopf.rstrip("\n") + f"\n\n## Recherchefeld\n\n- {_lk(sk, 'Recherchefeld ' + fd)}\n" + (sep + rest_ if sep else "")
    nach = grad(notes)
    stat.update(akten=nent, befunde=nb, dokumente=nd, recherche_rueckverweis=nr, felder={k: len(v) for k, v in felder.items()},
                vorher_gesamt=len(vor), nachher_gesamt=len(nach))
    print("Vernetzung:", json.dumps({k: v for k, v in stat.items() if k != "normteile"}, ensure_ascii=False), "| Normteile:", stat["normteile"]["baum_normteile"], "Knoten,", len(stat["normteile"]["typen"]), "Typen")
    return stat
