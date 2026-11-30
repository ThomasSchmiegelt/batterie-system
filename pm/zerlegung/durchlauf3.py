# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag auftraege/2026-11-30_sonnet_zerlegung_BT-710_d3.md.
"""Durchlauf 3: D3 Normteile (Norm/Größe/Länge aus CAD-Hüllquader + normteile.py + annahmen_g5.json), D4 BMS-Platine (Funktionsgruppen nach Schaltplanblättern, bms_schaltplan.py SPEC).
Aufruf: python3 pm/zerlegung/durchlauf3.py pm/zerlegung/BT-710   (einmalig auf Stand Durchlauf 2). Kein Maß erfunden."""
import sys, json, re, csv, math, collections
from pathlib import Path
d = Path(sys.argv[1]); root = Path(__file__).resolve().parents[2]
Bm = json.load(open(d/"baum.json", encoding="utf-8")); T = json.load(open(d/"teile.json", encoding="utf-8"))
Z = json.load(open(d/"zustand.json", encoding="utf-8")); R = json.load(open(d/"rueckfragen.json", encoding="utf-8"))
A = json.load(open(root/"cad/baukasten/annahmen_g5.json", encoding="utf-8"))
kn = {k["id"]: k for k in Bm["knoten"]}; tt = {t["id"]: t for t in T["teile"]}
def tri(name, dd):
    w = A[name]["wert"]
    for i in range(0, len(w), 3):
        if abs(w[i] - dd) < 1e-6: return w[i+1], w[i+2]
    return None
def ext(t):
    h = t["huellquader"]; return [h["max"][i] - h["min"][i] for i in range(3)]
close = lambda a, b: abs(a - b) < 0.06
NORM = {"Linsenkopf": ("ISO 7380", "A_g54_iso7380_mm"), "Sechskant": ("ISO 4017", "A_g54_iso4017_mm"), "Mutter": ("ISO 4032", "A_g54_mutter_mm")}
summe = collections.Counter(); nicht_ganz = []; unklar = []
for i, k in kn.items():
    if k["art"] != "normteil" or k.get("norm") != "D3": continue
    t = tt[k["beleg"][4:]]; m = re.match(r"(Linsenkopf|Sechskant|Mutter)_\d+_M([\d.]+)_", t["name"])
    typ, dd = m.group(1), float(m.group(2)); e = ext(t); norm, an = NORM[typ]
    if typ == "Mutter":
        _, s, mh = A[an]["wert"]; ax = [j for j in range(3) if close(e[j], mh)]
        if len(ax) != 1: unklar.append(i); k.update(norm=f"Annahme: {norm} (Achse nicht eindeutig)"); continue
        bez = f"{norm} M{dd:g} (Sechskantmutter)"; gr = f"M{dd:g}, Höhe m {mh:g} mm (CAD-Hüllquader {e[ax[0]]:.1f})"; l = None
    else:
        tr = tri(an, dd)
        if tr is None: unklar.append(i); k.update(norm=f"Annahme: {norm} (Normmaß M{dd:g} fehlt)"); continue
        w1, kh = tr
        if typ == "Linsenkopf": exp = [(w1, w1)]
        else: exp = [(w1, w1 * 2 / math.sqrt(3)), (w1 * 2 / math.sqrt(3), w1)]      # Sechskant: tri liefert (s,k) → Rolle s
        if typ == "Sechskant": s = w1; exp = [tuple(sorted((s, 2 * s / math.sqrt(3))))]
        ax = []
        for j in range(3):
            o = sorted(e[x] for x in range(3) if x != j)
            if any(close(o[0], q[0]) and close(o[1], q[1]) for q in exp) : ax.append(j)
        if len(ax) != 1: unklar.append(i); k.update(norm=f"Annahme: {norm} (Achse nicht eindeutig)"); continue
        l = round(e[ax[0]] - kh, 2); lt = f"{l:g}".replace(".", ",")
        bez = f"{norm} M{dd:g}×{lt} ({typ})"; gr = f"M{dd:g} × {lt} mm, Kopfhöhe k {kh:g} mm (CAD-Hüllquader {e[ax[0]]:.2f})"
        if abs(l - round(l)) > 0.05: nicht_ganz.append((i, l))
    k.update(norm=f"{norm} (Normmaß aus annahmen_g5.json)", groesse=gr, bezeichnung=bez, festigkeit="Annahme 8.8" if typ != "Mutter" else "Annahme (Mutterklasse offen)",
             hinweis="D3: Norm und Maße aus normteile.py/annahmen_g5.json (Annahme Sonnet G5.4, bestätigt Opus); Festigkeit ohne Akte: Annahme (R11)" + ("; Länge aus CAD kein ganzzahliger Wert (R12)" if l is not None and abs(l - round(l)) > 0.05 else ""))
    summe[bez + " [Festigkeit: Annahme]"] += 1
# Kabelschuhe: Datenblatt A_g5_kabelschuh_m8_50_mm (LFP 50 mm², ENT-100)
db = A["A_g5_kabelschuh_m8_50_mm"]["wert"]
for i, k in kn.items():
    if i.startswith("590.2/Kabelschuh"):
        t = tt[k["beleg"][4:]]; e = ext(t)
        k.update(norm="DIN 46235 (Datenblatt Pfisterer M8 50 mm², A_g5_kabelschuh_m8_50_mm)", bezeichnung="DIN 46235 Rohrkabelschuh M8 50 mm²",
                 groesse=f"M8, 50 mm²; CAD-Hüllquader {e[0]:.0f} x {e[1]:.0f} x {e[2]:.0f} mm, CAD-Loch 8 mm; Datenblatt L {db[0]:g}, B {db[1]:g}, Hülse Ø{db[2]:g}, Loch {db[3]:g}",
                 hinweis="D3: Loch Datenblatt 8,4 mm trägt M8-Bolzen; CAD-Kabelschuh kleiner als Datenblatt (R13), Variante LFP 50 mm² (ENT-100)")
        summe["DIN 46235 Rohrkabelschuh M8 50 mm² (Cu)"] += 1
# D4 Platine
bom = list(csv.DictReader(open(root/"sim/elektrik/e3c_bms_platine/bms_bom.csv", encoding="utf-8"), delimiter=";"))
ref_tag = {r["Ref"]: r["Tag"] for r in bom}
SPEC = [  # (Gruppe-Id, Name, Blatt, Tags) aus bms_schaltplan.py SPEC (Zeilen je Blatt)
 ("PF01", "Versorgung 12 V (Verpolschutz, TVS, Filter, Systembasis-IC)", "versorgung", ["J_VERSORGUNG","R_KL15","Q_VERPOL","R_VERPOL","D_VERPOL","U_SBC","D_TVS","L_VERSORGUNG","C_SBC_OUT0","C_SBC_OUT1","C_SBC_VS","C_VBAT0","C_VBAT1","C_VBAT_ELKO","C_VBAT_HF"]),
 ("PF02", "Mikrocontroller mit Takt, Debug, LED, Temperatur", "rechner", ["Y_MCU","C_XTAL0","C_XTAL1","U_MCU","J_DEBUG","R_LED1","R_LED2","R_LED3","R_NTC","R_NTC_PU","D_LED1","D_LED2","D_LED3"]),
 ("PF03", "Abblockung Mikrocontroller (+3V3/GND)", "rechner", [f"C_MCU{i}" for i in range(1,11)]+["C_MCUA0","C_MCUA1","C_MCUA2","C_MCUB0","C_MCUB1","C_RESET"]),
 ("PF04", "CAN-FD Kanal 1 (Fahrzeug)", "can", ["R_STB1","U_CAN1","L_CAN1","D_ESD1_0","R_TERM1_0","R_TERM1_1","C_TERM1","D_ESD1_1","J_CAN1","C_CAN1_0","C_CAN1_1"]),
 ("PF05", "CAN-FD Kanal 2 (Laden)", "can", ["R_STB2","U_CAN2","L_CAN2","D_ESD2_0","R_TERM2_0","R_TERM2_1","C_TERM2","D_ESD2_1","J_CAN2","C_CAN2_0","C_CAN2_1"]),
 ("PF06", "Schützansteuerung Kanal P (Plus-Hauptschütz, mit Hardware-UND 1)", "schuetz", ["U_AND1","C_AND1","R_HS_PD_P","U_HS_P","R_LS_G_P","R_LS_PD_P","J_SPULE_P","D_PWM_P","D_FREI_P","D_ZENER_P","Q_LS_P","R_SENSE_P","R_I_P","C_I_P"]),
 ("PF07", "Schützansteuerung Kanal M (Minus-Hauptschütz)", "schuetz", ["R_HS_PD_M","U_HS_M","R_LS_G_M","R_LS_PD_M","J_SPULE_M","D_PWM_M","D_FREI_M","D_ZENER_M","Q_LS_M","R_SENSE_M","R_I_M","C_I_M"]),
 ("PF08", "Schützansteuerung Kanal V (Vorladeschütz, mit Hardware-UND 2)", "schuetz", ["U_AND2","C_AND2","R_HS_PD_V","U_HS_V","R_LS_G_V","R_LS_PD_V","J_SPULE_V","D_PWM_V","D_FREI_V","D_ZENER_V","Q_LS_V","R_SENSE_V","R_I_V","C_I_V"]),
 ("PF09", "Isoliertes Daisy-Chain-Interface (Master, 2 Übertrager, TVS)", "daisy", ["U_DM","C_DM","T_DAISY1","T_DAISY2","J_DAISY1","D_TVS_DAISY1","R_DC1","J_DAISY2","D_TVS_DAISY2","R_DC2"]),
 ("PF10", "Sekundärpfad der CMUs (verstärkt isolierter Digitalisolator)", "daisy", ["R_SEK_NV","C_ISO2_NV","U_ISO_SEK","J_SEKUNDAER","R_SEK_HV","C_ISO2_HV"]),
 ("PF11", "Strommessung HV-Seite (Shunt-Filter, Shunt-ADC, Digitalisolator)", "strom", ["C_ISO1_NV","U_ISO_SHUNT","C_ISO1_HV","U_ADC","C_ADC0","C_ADC1","R_SHF0","R_SHF1","C_SHF_D","C_SHF0","C_SHF1","J_SHUNT"]),
]
tag_ref = {v: k for k, v in ref_tag.items()}
alle = [x for s in SPEC for x in s[3]]
assert sorted(alle) == sorted(tag_ref) and len(alle) == len(set(alle)) == 134, (set(tag_ref) - set(alle), set(alle) - set(tag_ref))
PL = "300.1/BMS_Platine/1"; neu = []
for gid, name, blatt, tags in SPEC:
    neu.append(dict(id=gid, name=name, art="baugruppe", eltern=PL, menge=1, einheit="Stk", werkstoff=None, norm=None, groesse=None, masse_kg=None,
                    beleg=f"gliederung:D4 (Schaltplanblatt {blatt}, bms_schaltplan.py SPEC)", verbindung=None))
    for tg in tags: kn["300.1/" + tag_ref[tg]]["eltern"] = gid
neu.append(dict(id="300.1/Rohplatine", name="Leiterplatte (Rohplatine) 4 Lagen", art="einzelteil", eltern=PL, menge=1, einheit="Stk", werkstoff="FR-4",
                fertigung="Annahme: Leiterplattenfertigung 4 Lagen (ENT-190), Kupfer 70 µm (Annahme E3)", norm=None,
                groesse="160 x 100 mm (ENT-188/189, ERGEBNIS.md e3c_bms_platine)", masse_kg=None, beleg="ENT-190; sim/elektrik/e3c_bms_platine/ERGEBNIS.md",
                hinweis="Masse steckt in der Platinenbaugruppe (CAD 0,4 kg, R14); KiCad: FR4 43,5 g", verbindung=None))
Bm["knoten"] = list(kn.values()) + neu
Bm["hinweis"] = "KI-generiert (Claude Sonnet 5.5, durchlauf3.py), Entwurf. Durchlauf 3: Normteile, BMS-Platine"
Bm["knoten_zahl"] = len(Bm["knoten"])
json.dump(Bm, open(d/"baum.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
woff = sum("Wert offen" in b["wert"] for b in T["bauelemente"])
R += [
 dict(id="R11", durchlauf=3, thema=f"Festigkeitsklasse der {sum(summe[x] for x in summe if 'Annahme]' in x)} Schrauben/Muttern steht in keiner Akte; eingetragen 'Annahme 8.8' (Mutter: Klasse offen)", knoten="590.1/*", auslegungsfolge=False, status="offen, Annahme gekennzeichnet; Bestätigung/Akte durch Autor"),
 dict(id="R12", durchlauf=3, thema="Schraubenlängen aus CAD nicht ganzzahlig, keine Normlängen: " + ", ".join(f"{i.split('/')[1]} {l:g}" for i, l in nicht_ganz[:6]) + (" …" if len(nicht_ganz) > 6 else "") + f" ({len(nicht_ganz)} Stück)", knoten="590.1/Linsenkopf_*", auslegungsfolge=False, status="offen, Länge aus CAD-Hüllquader minus Kopfhöhe übernommen"),
 dict(id="R13", durchlauf=3, thema=f"Kabelschuh Box: CAD 20 x 44 x 20 mm, Loch 8 mm; Datenblatt Pfisterer DIN 46235 M8 50 mm² L {db[0]:g}, B {db[1]:g}, Hülse Ø{db[2]:g}, Loch {db[3]:g}. Loch 8,4 trägt M8-Bolzen, CAD-Loch 8 = Nennmaß", knoten="590.2/Kabelschuh_*_Box", auslegungsfolge=False, status="offen, nur Beobachtung (CAD-Maßabweichung zum Datenblatt)"),
 dict(id="R14", durchlauf=3, thema="Masse BMS-Platine: CAD 0,4 kg (Hüllquader 200 x 150 x 21,6 mm) gegen KiCad 66,6 g (FR4 43,5 g, Kupfer 18,6 g, Bauteile 4,4 g); Zerlegung führt 0,4 kg", knoten="300.1/BMS_Platine/1", auslegungsfolge=False, status="offen, nur Beobachtung (Massenbilanz P3 bleibt CAD)"),
 dict(id="R15", durchlauf=3, thema=f"{woff} von {len(T['bauelemente'])} Bauelementen mit 'Wert offen' in der BOM (bms_bom.csv); Wert unverändert übernommen", knoten="300.1/*", auslegungsfolge=False, status="offen, gezählt, keine Annahme eingesetzt"),
]
json.dump(R, open(d/"rueckfragen.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
kinder = {k["eltern"] for k in Bm["knoten"] if k.get("eltern")}
nd3 = [k["id"] for k in Bm["knoten"] if "D3" in str(k.get("norm")) or str(k.get("norm")).startswith("Annahme")]
Z["durchlauf"] = 3; Z["offen"] = [x for x, ok in (("D3", nd3 or unklar), ("D4", False)) if ok]
Z["offen_detail"] = {"D3": nd3, "unklar": unklar}
Z["normteil_summenliste"] = dict(sorted(summe.items(), key=lambda x: -x[1]))
Z["funktionsgruppen_platine"] = len(SPEC)
json.dump(Z, open(d/"zustand.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(summe.most_common(), "nicht_ganz", nicht_ganz, "unklar", unklar, "woff", woff, "offen", Z["offen"])
