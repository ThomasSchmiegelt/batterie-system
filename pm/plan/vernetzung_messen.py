"""KI-generiert (Claude Sonnet, 2026-12-01, Auftrag sonnet_wissensnetz_vernetzung). Misst die Vernetzung des Tresors wissen/:
je Notiz die Zahl verschiedener Nachbarn (ein- und ausgehende Wikilinks). Ausgabe JSON auf stdout."""
import json, re, sys
from pathlib import Path
W = Path(__file__).resolve().parents[2] / "wissen"
WL = re.compile(r"(?<!!)\[\[([^\]]+)\]\]")
keys = {str(p.relative_to(W))[:-3]: p for p in W.rglob("*.md") if ".obsidian" not in p.parts and "_bilder" not in p.parts}
OHNE = {"Start"}   # Einstiegsnotiz verlinkt fast alles: zählt nicht als Verbindung
nb = {k: set() for k in keys}
for k, p in keys.items():
    for m in WL.finditer(p.read_text()):
        z = m.group(1).replace("\\|", "|").split("|")[0].split("#")[0]
        if z in keys and z != k and k not in OHNE and z not in OHNE: nb[k].add(z); nb[z].add(k)
res = {"gesamt": len(keys), "isoliert": sorted(k for k in keys if not nb[k])}
for typ in sorted({k.split("/")[0] for k in keys}):
    ks = [k for k in keys if k.split("/")[0] == typ]
    res[typ] = dict(n=len(ks), max1=sum(len(nb[k]) <= 1 for k in ks), isoliert=sum(len(nb[k]) == 0 for k in ks))
print(json.dumps(res, ensure_ascii=False, indent=1))
