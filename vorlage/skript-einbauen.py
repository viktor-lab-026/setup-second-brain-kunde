#!/usr/bin/env python3
"""Überträgt wiki-pruefen-kunde.py in den Python-Codeblock von SETUP.md.

python3 skript-einbauen.py            überträgt
python3 skript-einbauen.py --pruefen  vergleicht nur (Rückgabewert 1 bei Abweichung)
"""
import pathlib, re, sys

hier = pathlib.Path(__file__).resolve().parent
setup = hier / "SETUP.md"
skript = (hier / "wiki-pruefen-kunde.py").read_text(encoding="utf-8").rstrip("\n") + "\n"
text = setup.read_text(encoding="utf-8")
bloecke = list(re.finditer(r"`{3}python\n(.*?)`{3}", text, re.S))
if len(bloecke) != 1:
    sys.exit(f"Erwartet genau einen Python-Codeblock in SETUP.md, gefunden: {len(bloecke)}")
b = bloecke[0]
if b.group(1) == skript:
    print("Gleich: SETUP.md enthält das aktuelle Prüfskript.")
elif "--pruefen" in sys.argv:
    sys.exit("ABWEICHUNG: Prüfskript und Codeblock unterscheiden sich. Aufruf ohne --pruefen überträgt.")
else:
    setup.write_text(text[: b.start(1)] + skript + text[b.end(1):], encoding="utf-8")
    print("Übertragen.")
