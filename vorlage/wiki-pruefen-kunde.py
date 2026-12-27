#!/usr/bin/env python3
"""Prüfskript fürs Second Brain (Mac). Ändert nichts, misst nur.

Aufruf:  python3 wiki-pruefen-kunde.py "PFAD" RESSOURCEN --backup "HOME/Claude-Backup"
Weitere: --wissen NAME (statt wissen), --eingang NAME (statt raw/inbox), --monate 6

Prüft: tote Verweise, Seiten ohne Eintrag oder ohne Satz im Verzeichnis, Seiten ohne Quelle,
Waisen, offene Markierungen, alte Stand-Marker, angekündigte Werte, deren Tag erreicht ist,
Eingangskorb, Dateinamen (außer denen in alte-namen.txt), ob sich das neueste Backup lesen lässt
und ob nichts darin liegt, was in ~/.claude/backup-ausnahmen.txt steht.
"""
import argparse, datetime, glob, os, re, sys, unicodedata, zipfile

LINK = re.compile(r"\[\[([^\]\n]+?)\]\]")
CODE = re.compile(r"`{3}.*?`{3}|`[^`\n]*`", re.S)
STAND = re.compile(r"\(Stand:\s*(\d{4})-(\d{2})")
AB = re.compile(r"^\W*Ab (\d{4}-\d{2}-\d{2}):")
STEUER = ("index", "start", "log", "testfragen")


def nfc(s):
    return unicodedata.normalize("NFC", s)


def lesen(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except (UnicodeDecodeError, OSError):
        return ""


def ziel(verweis):
    z = nfc(verweis.split("|")[0].split("#")[0].strip().rstrip("\\"))
    return z[:-3] if z.endswith(".md") else z


def block(titel, liste):
    print(f"\n## {titel}: {len(liste)}")
    for x in liste[:30]:
        print(f"- {x}")
    if len(liste) > 30:
        print(f"- … und {len(liste) - 30} weitere")


def ausnahmen(pfad):
    """Pfade aus backup-ausnahmen.txt, die im Arbeitsordner liegen, so wie sie im Zip hießen."""
    datei = os.environ.get("BACKUP_AUSNAHMEN") or os.path.expanduser("~/.claude/backup-ausnahmen.txt")
    voll = nfc(pfad).rstrip("/") + "/"
    zeilen = [nfc(z.strip()).rstrip("/") for z in lesen(datei).splitlines() if z.strip()]
    return [os.path.basename(voll[:-1]) + "/" + z[len(voll):] for z in zeilen if z.lower().startswith(voll.lower())]


def backup_pruefen(ordner, pfad, wissen_rel):
    """Öffnet das neueste Zip und vergleicht die Wissensseiten darin mit der Platte."""
    print("\n## Backup")
    zips = sorted(glob.glob(os.path.join(glob.escape(ordner), "claude-backup_*.zip")))
    if not zips:
        print(f"- FEHLT: kein Backup in {ordner}")
        return
    neu = zips[-1]
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", os.path.basename(neu))
    alter = (datetime.date.today() - datetime.date(*map(int, m.groups()))).days if m else None
    try:
        with zipfile.ZipFile(neu) as z:
            kaputt = z.testzip()
            gleich = anders = weg = 0
            verboten, drin = [v.lower() for v in ausnahmen(pfad)], set()
            for i in z.infolist():
                name = i.filename
                if not i.flag_bits & 0x800:
                    try:
                        name = name.encode("cp437").decode("utf-8")
                    except (UnicodeEncodeError, UnicodeDecodeError):
                        pass
                name = nfc(name)
                drin.update(v for v in verboten if (name.lower() + "/").startswith(v + "/"))
                marke = "/" + nfc(wissen_rel) + "/"
                if marke not in name or not name.endswith(".md"):
                    continue
                original = os.path.join(pfad, wissen_rel, name.split(marke, 1)[1])
                if not os.path.exists(original):
                    weg += 1
                    continue
                with open(original, "rb") as f:
                    if f.read() == z.read(i):
                        gleich += 1
                    else:
                        anders += 1
    except (zipfile.BadZipFile, OSError, RuntimeError) as e:
        print(f"- FEHLER: {os.path.basename(neu)} lässt sich nicht lesen ({e})")
        return
    if kaputt:
        print(f"- FEHLER: beschädigte Datei im Backup: {kaputt}")
    for v in sorted(drin):
        print(f"- FEHLER: gesperrter Ordner liegt im Backup: {v}")
    if gleich + anders + weg == 0:
        print("- FEHLER: im Backup liegen keine Wissensseiten")
    print(f"- {os.path.basename(neu)}, {alter} Tage alt" + (", ZU ALT" if alter and alter > 7 else ""))
    print(f"- Wissensseiten im Backup: {gleich} gleich, {anders} seitdem geändert, {weg} heute nicht mehr da")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pfad")
    ap.add_argument("ressourcen")
    ap.add_argument("--wissen", default="wissen")
    ap.add_argument("--eingang", default=os.path.join("raw", "inbox"))
    ap.add_argument("--monate", type=int, default=6)
    ap.add_argument("--backup")
    a = ap.parse_args()

    pfad = os.path.abspath(a.pfad)
    wissen_rel = os.path.join(a.ressourcen, a.wissen)
    wissen = os.path.join(pfad, wissen_rel)
    inbox = os.path.join(pfad, a.ressourcen, a.eingang)
    if not os.path.isdir(wissen):
        sys.exit(f"Kein Ordner {wissen}. Stimmen PFAD und RESSOURCEN?")

    seiten, namen = {}, []
    bleibt = {nfc(z.strip()).rstrip("/") for z in lesen(os.path.join(wissen, "alte-namen.txt")).splitlines()}
    for dp, dn, fn in os.walk(wissen):
        dn[:] = [d for d in dn if not d.startswith(".")]
        fn = [f for f in fn if not f.startswith(".")]
        for n in dn + fn:
            if " " in n or re.search(r"[A-ZÄÖÜäöüß]", nfc(n)):
                rel = nfc(os.path.relpath(os.path.join(dp, n), pfad))
                if rel not in bleibt:
                    namen.append(rel)
        for f in fn:
            if f.endswith(".md"):
                seiten[nfc(os.path.relpath(os.path.join(dp, f), pfad))[:-3]] = lesen(os.path.join(dp, f))

    stamm = nfc(wissen_rel)
    steuer = {f"{stamm}/{s}" for s in STEUER}
    heute = datetime.date.today()
    tot, offen, alt, faellig, verlinkt = [], [], [], [], set()
    for rel, text in seiten.items():
        if rel == f"{stamm}/log":  # Verlauf: alte Stände und Pfade sind dort gewollt
            continue
        rein = CODE.sub("", text)
        for v in LINK.findall(rein):
            z = ziel(v)
            if rel != f"{stamm}/testfragen" and z != rel:
                verlinkt.add(z)
            if z and not any(os.path.exists(os.path.join(pfad, k)) for k in (z + ".md", z)):
                tot.append(f"{rel} → [[{v}]]")
        for zeile in rein.splitlines():
            if "WIDERSPRUCH:" in zeile or "OFFENE FRAGE:" in zeile:
                offen.append(f"{rel}: {zeile.strip()[:120]}")
            ab = AB.match(zeile)
            if ab and ab.group(1) <= heute.isoformat():
                faellig.append(f"{rel}: {zeile.strip()[:120]}")
        for j, m in STAND.findall(rein):
            if (heute.year - int(j)) * 12 + heute.month - int(m) > a.monate:
                alt.append(f"{rel} (Stand {j}-{m})")

    fehlt, ohne_satz, ohne_quelle, waisen, ohne_index = [], [], [], [], []
    for d in sorted(os.listdir(wissen)):
        if os.path.isdir(os.path.join(wissen, d)) and not d.startswith("."):
            if f"{stamm}/{nfc(d)}/index" not in seiten:
                ohne_index.append(f"{stamm}/{nfc(d)}")
    inhalt = [r for r in seiten if r not in steuer and os.path.basename(r) != "index"]
    for rel in inhalt:
        zeilen = [z for z in seiten.get(os.path.dirname(rel) + "/index", "").splitlines()
                  if rel in {ziel(v) for v in LINK.findall(z)}]
        if not zeilen:
            fehlt.append(rel)
        elif max(len(re.sub(r"[\W_]+", "", LINK.sub("", z))) for z in zeilen) < 15:
            ohne_satz.append(rel)
        if rel not in verlinkt:
            waisen.append(rel)
        quellen = [ziel(v) for v in LINK.findall(CODE.sub("", seiten[rel])) if not ziel(v).startswith(stamm + "/")]
        if not quellen and "gepflegt_von:" not in seiten[rel][:400]:
            ohne_quelle.append(rel)

    eingang = []
    if os.path.isdir(inbox):
        eingang = [f for f in sorted(os.listdir(inbox)) if not f.startswith(".") and f != "index.md"]

    print(f"# Prüfung Second Brain, {heute.isoformat()}")
    print(f"Wissensseiten: {len(inhalt)}")
    block("Tote Verweise", tot)
    block("Ablagen ohne Verzeichnis", ohne_index)
    block("Fehlen im Verzeichnis ihrer Ablage", fehlt)
    block("Im Verzeichnis ohne erklärenden Satz", ohne_satz)
    block("Waisen (keine Seite verweist darauf)", waisen)
    block("Namen mit Großbuchstaben, Leerzeichen oder Umlauten", namen)
    block("Seiten ohne Quelle", ohne_quelle)
    block("Offene Markierungen", offen)
    block(f"Stand älter als {a.monate} Monate", alt)
    block("Angekündigte Werte, deren Tag erreicht ist", faellig)
    block("Noch im Eingangskorb", eingang)
    if a.backup:
        backup_pruefen(os.path.expanduser(a.backup), pfad, wissen_rel)
    summe = sum(map(len, (tot, ohne_index, fehlt, ohne_satz, waisen, namen)))
    print(f"\nTechnische Befunde: {summe}. Quellen, Markierungen, Stand und Eingang klärt /pruefung.")


if __name__ == "__main__":
    main()
