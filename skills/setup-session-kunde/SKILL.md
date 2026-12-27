---
name: setup-session-kunde
description: Nutzen, wenn Viktor eine 1:1-Setup-Session (Claude Code einrichten, Second Brain, Briefing, Befehle) für einen Kunden oder eine Kundin vorbereiten will. Trigger "Setup-Session für [Name] vorbereiten", "Setup-Datei und Handout für [Kunde]", "neuer Kunde fürs Claude-Setup", "/setup-session-kunde". NICHT für KI-Werkstatt-Sessions (werkstatt), allgemeine Anleitungen ohne Setup (kundenanleitung).
---

# Setup-Session für einen Kunden vorbereiten

**Kernprinzip:** Die Setup-Datei läuft bei jedem Kunden gleich, sie kommt aus der zentralen Vorlage. Den Kunden tragen das Handout und der Use-Case-Plan. Deshalb steht das Kundenprofil am Anfang, und alles Persönliche fließt aus ihm.

**Quellen, vor jedem Lauf frisch lesen:**

| Datei | Wofür |
|---|---|
| `03-resources/templates/setup-second-brain-kunde/SETUP.md` | Setup-Datei, Grundsetup (Etappen 0 bis 6, mit CLAUDE.md zuerst, `/interview`, vier Befehlen, Monatsprüfung als Automation), dazu seit 23.11.2026 die optionale Etappe 7 (Sicherung auf GitHub, nur bei `{{GITHUB_SICHERUNG}}` = ja). Die Bausteine A, B und D stehen seit 27.10.2026 im Archiv, C (Autolink) ist entfallen (`LIESMICH.md`, Abschnitt „Bausteine“) |
| `03-resources/templates/setup-second-brain-kunde/HANDOUT.html` + `handout-bauen.py` | Einzige Handout-Vorlage (Single Source of Truth, seit 29.10.2026): beide Fassungen VS Code und Claude-App, Zeitstrahl, Inhaltsverzeichnis. Gebaut und veröffentlicht wird sie über den Skill `kunden-handout-hochladen` |
| `03-resources/templates/setup-second-brain-kunde/LIESMICH.md` | Architektur, Platzhalter („Personalisieren“), Zeiten, Reibungspunkte, Testauftrag, Prüfliste vor der Ausgabe |
| `03-resources/templates/setup-second-brain-kunde/wiki-pruefen-kunde.py` | Prüfskript für den Mac. Steht wortgleich als Codeblock in `SETUP.md`, wird nie einzeln ausgeliefert |
| `03-resources/templates/setup-second-brain-kunde/bilder/` | sieben Screenshots mit Markierungen für die Schritte 1 bis 5 (seit 02.10.2026) |
| `module.md` (dieser Ordner) | Welcher Kundenwunsch wohin gehört, mit Zeitbedarf |
| `kundenprofil-vorlage.md` (dieser Ordner) | Gerüst für Phase 1 |

Pfade relativ zu `<WORKSPACE>/`. Alles zum Kunden liegt in `02-areas/crm/leads/<Vorname Nachname>/`. Frühere Leadordner dienen nur als Anschauung, sie werden nie kopiert.

**Standard-Lieferung:** Kundenprofil, Setup-Datei, Handout, Use-Case-Plan, Testlauf, Upload. Trainingsleitfaden, Demo-Menü und Vorab-Mail entstehen nur, wenn Viktor sie ausdrücklich nennt. „Das übliche Paket“ meint die Standard-Lieferung, dafür fragst du nicht nach. Die drei Extras bietest du am Ende einmal an.

**Dateidatum:** `<JJJJ-MM-TT>` in Dateinamen ist immer das Termindatum.

**Der Haltepunkt nach Phase 2 gilt auch gegen die Workspace-Regel „nie nach Bestätigung fragen“.** Die Modulwahl ist Viktors Entscheidung und kein Vollzug eines Auftrags.

---

## Phase 1: Kundenprofil

Nichts bauen, bevor das Profil steht und Viktor es freigegeben hat.

1. **Vorhandenes suchen:** Leadordner, lokales CRM (Skill `crm-status`), Mail.app nach dem Namen. Dazu den Apple-Kalender rund um den Termin: Steht er schon drin, gibt es Überschneidungen?
2. **Viktor fragen, in einer einzigen Nachricht**, alles, was nach Schritt 1 fehlt. Die Punkte stehen in `kundenprofil-vorlage.md`. Frag dabei immer nach Website und Kanälen und, falls der Kunde geschrieben hat, nach dem Wortlaut seiner Mail. Liefert Schritt 1 schon Links, startest du Schritt 3 sofort und fragst parallel.
3. **Web-Recherche**, sobald Links oder Firmenname da sind: `recherche-agent` im Hintergrund zu Angebot, Ton (Kernsätze wörtlich), Kanälen und Vorgaben einer Dachmarke. Jede Aussage mit URL. Bis zur Bestätigung gilt alles als **Vermutung**. Neue Lücken aus der Recherche kommen als offene Fragen ins Profil, eine zweite Rückfrage an Viktor gibt es dafür nicht.
4. **Profil schreiben** nach `gespraechsvorbereitung/kundenprofil-<JJJJ-MM-TT>.md`, Gerüst aus der Vorlage. Wünsche und Kernproblem **wörtlich** übernehmen, sie landen später im Handout.

## Phase 2: Module wählen

1. Jeden Wunsch und jede Frage aus dem Profil **genau einem Ziel** zuordnen, nach `module.md`: Setup-Baustein, Handout-Zusatz, Use-Case-Plan oder Folgetermin. Kein Wunsch fällt still weg.
2. Zeit rechnen: Kern plus gewählte Bausteine plus Use Case gegen die Termindauer. Reicht sie nicht, Kürzung vorschlagen, nach der Reihenfolge in `module.md`. „Kern Wort für Wort“ betrifft den Text der Setup-Datei, im Termin darf der Kern trotzdem schneller laufen (Kundenmail in Etappe 2 einfügen lassen, `/interview` und `/pruefung` nur benennen).
3. **Haltepunkt:** Profil in fünf Zeilen, Zuordnungstabelle, Zeitsumme, offene Fragen. Auf Viktors Okay warten.

## Phase 3: Setup-Datei

Vorlage kopieren nach `materialien/handout-claude-setup/setup-<kunde>.md`. `<kunde>` ist der Vorname klein, ohne Umlaute.

Ändern darfst du nur das hier (genaue Anleitung: `LIESMICH.md`, Abschnitt „Personalisieren“):
- **Die fünf Kundenplatzhalter:** `{{VORNAME}}`, `{{BEKANNT}}` (was Viktor schon weiß und welche Interviewfragen damit entfallen), `{{ABLAGEN_VORSCHLAG}}`, `{{FRAGERUNDE}}` und `{{GITHUB_SICHERUNG}}`. Danach findet `grep -n '{{' setup-<kunde>.md` nichts mehr, sonst stoppt die Prüfung im Kopf das Setup.
- `{{GITHUB_SICHERUNG}}` ist `ja`, wenn die Sicherung auf GitHub gebucht ist (Signal in `module.md`), sonst `nein` (Standard). Etappe 7 bleibt in beiden Fällen stehen, bei `nein` überspringt Claude sie. Bei `ja` und Windows sagst du Viktor, dass die PowerShell-Fassung noch nicht erprobt ist (`LIESMICH.md`, Nachtrag 23.11.2026)
- **Pronomen und Anrede** bei einer Kundin: er/ihn/ihm/sein auf sie/ihr, „der Kunde“ und „dem Kunden“ auf „die Kundin“ und „der Kundin“. Jede Stelle von Hand prüfen, weil „er“ auch Claude, Ordner und Eingangskorb meint. Die Mehrzahl „Kunden“ bleibt, wo sie die Kundschaft meint
- **Die Datenschutzfrage in Etappe 3** an den Beruf anpassen: die heiklen Daten der Branche ergänzen, bei Selbstständigen den Teil über den Arbeitgeber streichen. Kennst du aus dem Profil einen Ordner mit solchen Daten auf dem Rechner, kommt er nach `{{BEKANNT}}`, dann sperrt Etappe 4 ihn mit
- **Masterseiten vorbereiten:** Stehen Preise, Angebote oder Termine im Profil, nenn sie in `{{BEKANNT}}`, damit Etappe 3 dafür je eine Seite vorschlägt
- **Zusatzbausteine** (A Marke, B Obsidian, D geteilter Ordner, „CI und Output“) nur, wenn sie gebucht sind. Quelle und Anpassung stehen in `LIESMICH.md`, Abschnitt „Bausteine“. A kommt zwischen Etappe 3 und 4, B und D zwischen Etappe 5 und 6. Trainer-Notizen aus der alten Fassung raus, dazu eine Zeile, wann der Baustein läuft und wie lange er dauert

`<PFAD>`, `<RESSOURCEN>`, `<ARCHIV>`, `<HOME>`, `<MASTERSEITEN>`, `BACKUP-AUFRUF`, `BACKUP-WOLKE`, `BACKUP-PROBE` und `PRUEF-AUFRUF` bleiben stehen. Claude ersetzt sie in der Session.

Der Kern, also Etappen 0 bis 6, bleibt Wort für Wort. Findest du eine Verbesserung, gehört sie in die Vorlage mit Nachtrag in `LIESMICH.md`, nie nur in die Kundendatei.

## Phase 4: Handout

Seit 29.10.2026 gibt es nur noch **eine** Handout-Vorlage (`HANDOUT.html` mit `handout-bauen.py`). Das Handout baust du mit dem Skill `kunden-handout-hochladen`, Schritt „Bauen“. Er wählt die Fassung nach dem Werkzeug des Kunden (VS Code oder Claude-App), füllt den Zeitstrahl und das Inhaltsverzeichnis und prüft Platzhalter, Em-Dashes und Anker.

Aus Phase 1 und 2 lieferst du ihm: Werkzeug und Betriebssystem, Vorwissen für „Dein Handbuch“ (belegt, wörtlich aus dem Profil), Beispielaufträge für den Spicker, die heiklen Daten der Branche und die Uhrzeit des Termins. Zusätze aus Phase 2, die nicht in der Vorlage stehen (zum Beispiel Werkzeuge verbinden, Memory in claude.ai), kommen als eigener Abschnitt vor „Wenn etwas hakt“ in die gebaute `index.html`, mit Primärquelle und Prüfdatum. Sprachniveau und Stil wie bisher: `_system/context/about-me/files/anti-ai-writing-style.md` lesen, Pre-Submit-Check auf jeden neuen Satz.

Zusätzlich prüfst du den Namen eines früheren Kunden: Die Vornamen von Personen liest du von Hand aus den Ordnernamen in `02-areas/crm/leads/`. Firmen- und Programmteile lässt du weg. Dann `grep -niwE 'name1|name2|…' index.html setup-<kunde>.md` und jeden Treffer lesen. CSS, Code und feste Begriffe wie „Command Line“ sind Fehlalarm.

## Phase 5: Use-Case-Plan

`gespraechsvorbereitung/use-case-plan-<JJJJ-MM-TT>.md`, sachlich formuliert, in dieser Reihenfolge:

1. **Was er will:** im Wortlaut aus dem Profil
2. **Oberflächen trennen**, wenn Fragen claude.ai statt Claude Code meinen (Memory, Projekte, Connectoren)
3. **Antworten auf seine Fragen:** je Antwort Klickpfad, Quelle, Prüfdatum. Nicht Belegtes steht als „nicht belegt“ drin. Die Recherche übernimmt `recherche-agent`, nur mit Primärquellen
4. **Der echte Use Case nach dem Setup:** zwei bis drei kopierfertige Prompts, jeweils mit Sätzen gegen erfundene Zahlen, gegen Versprechen und gegen Personendaten, dazu Wow-Moment und eine Korrektur per Satz
5. **Zeitrechnung und Kürzungsreihenfolge.** Nie gekürzt werden Datenschutz-Satz, Etappe 6 mit Neustart und der Use Case
6. **Folgetermin-Themen**

## Phase 6: Testlauf (Pflicht)

1. **Fable spielt die Setup-Datei durch:** Agent `general-purpose` mit `model: fable`, im Hintergrund. Der Testauftrag steht wörtlich in `LIESMICH.md`.
   - Szenario 1 nimmt Betriebssystem und Technikstand aus dem Profil, Szenario 2 die gewählten Bausteine oder das andere Betriebssystem
   - Im Prompt steht: Schreibpfade nur `/tmp/FAKE-HOME/`, echte Umlaute, die Datei nicht ändern
2. **Blocker einarbeiten.** Steckt einer in der Vorlage, dort beheben und in `LIESMICH.md` nachtragen.
3. **Nach Korrekturen ein zweiter Lauf.**

## Phase 7: Upload

Skill `webgo-upload`, Ziel `lehrconsult.de/<kunde>/`.

1. **Vorher prüfen, ob der Pfad frei ist:** `https://lehrconsult.de/<kunde>/` muss 404 liefern. Liefert er 200, Viktor fragen.
2. **Hochladen:** `index.html`, `setup-<kunde>.md`, die sieben PNGs nach `bilder/` (nur Fassung VS Code). **Nie eine `.py`**, der Server antwortet darauf mit 500. Das Prüfskript kommt nur als Codeblock in der Setup-Datei zum Kunden.
3. **Live prüfen:**
   - Handout über die Ordner-URL: 200 und byte-gleich. `index.html` direkt leitet nur mit 301 um
   - Setup-Datei: 200 und byte-gleich
   - Jedes Bild unter `bilder/`: 200 mit `image/png` und byte-gleich

## Phase 8: Übergabe

1. **`status.md` im Leadordner** anlegen oder aktualisieren: Termin, Link, Passwort, Module, Testergebnis, Offenes.
2. **Viktor melden:** Link und Passwort, Module mit Zeitsumme, Befunde aus dem Testlauf, offene Punkte. Trainingsleitfaden, Demo-Menü und Vorab-Mail einmal anbieten.

## Phase 9: Nachbereitung (nach dem Termin, auf Viktors Zuruf)

Standard seit 26.10.2026: Transkript, Zusammenfassung als PDF und Mail-Entwurf.

1. **Aufnahme:** `~/Documents/Zoom/<Datum Titel>/audio*.m4a`. Mit `ffmpeg -i <audio> -vn -ac 1 -ar 16000 -b:a 32k ton.mp3` verkleinern. Zerlegen ist nicht nötig.
2. **Nur lokal transkribieren** (seit 12.12.2026, nie über OpenAI, auch nicht als Ausweichweg): `curl -sS --max-time 3600 http://127.0.0.1:8177/v1/audio/transcriptions -F file=@ton.mp3 -F model=whisper-1 -F language=de -F response_format=verbose_json -F "timestamp_granularities[]=segment" -o transkript.json`. Rund 3 bis 4 Sekunden je Minute Ton, deshalb im Hintergrund. Aus den Segmenten Zeitmarken `[h:mm:ss]` bilden, nach `gespraechsvorbereitung/<Datum>_transkript-session-<N>.md`.
3. **Video** nur auf ausdrücklichen Auftrag und nur per `mv` in den Papierkorb. Audio und Chat bleiben.
4. **PDF im Viktor-CI** (Logo aus `03-resources/ci-assets/logo/`): kurz „Das haben wir geschafft“, „Deine nächsten Schritte“ zum Abhaken, die Session zum Nachlesen nach Themen, Befehle auf einen Blick. Nur Belegtes aus dem Transkript, Unsicheres als „laut …“. Rendern mit Headless-Chrome (`--print-to-pdf --no-pdf-header-footer`), Vorschau über `pdftoppm` (PIL fehlt). Danach Pre-Submit-Check, Text mit `pdftotext` prüfen.
5. **Mail-Entwurf** an den Kunden mit PDF und Transkript als `.txt`, Stil nach `feedback-mail-stil-locker-nummeriert`, danach Entwürfe auf Dubletten prüfen (`reference-apple-mail-applescript`).
6. **`status.md`** um Stand und offene Punkte des Kunden ergänzen.

---

## Häufige Fehler

| Fehler | Richtig |
|---|---|
| Setup-Datei oder Handout entstehen vor dem Profil | Phase 1 und der Haltepunkt nach Phase 2 zuerst |
| Paket des letzten Kunden als Basis | immer `SETUP.md` und `HANDOUT.html` |
| Ein Wunsch taucht nirgends auf, zum Beispiel Outlook | jeder Wunsch hat ein Ziel aus `module.md` |
| Trainingsleitfaden, Demo-Menü, Vorab-Mail ungefragt | nur auf Wunsch |
| Web-Recherche steht als Tatsache im Handout | im Profil als Vermutung, das Handout behauptet nur Bestätigtes |
| Kern-Etappen für den Kunden umformuliert | Kern bleibt, Verbesserungen gehen in die Vorlage |
| Klickpfade aus dem Gedächtnis | Primärquelle mit Prüfdatum |
| Nach Korrekturen kein zweiter Testlauf | zweiter Lauf ist Pflicht |
| `.py` auf den Server | Skripte stehen als Codeblock in der Setup-Datei |
| Eine Ordner-Sperre als sicheren Schutz verkaufen | Sie hält Claudes eigene Werkzeuge auf, ein gestartetes Programm kann die Dateien weiter lesen. Kundendaten gehören gar nicht erst in den Arbeitsordner |
| Prüfskript nur in `SETUP.md` geändert | `wiki-pruefen-kunde.py` ändern, testen, dann `skript-einbauen.py` aufrufen |
| Plugin oder `claude mcp add` im Termin, ohne dass `claude` im Terminal läuft | Handout-Schritt 5 zuerst: Installation, PATH-Befehl aus der Ausgabe, ein vollständiger `claude`-Start. Die Erweiterung legt `claude` nicht ins Terminal |
| Großer Import oder Ordner-Migration live im Termin | kleine Auswahl live, den Rest als Hausaufgabe mit Prompt. iCloud-Ordner vorher auf „Immer auf dem Rechner behalten“ |
| Mail-Agent oder Notizen-Zugriff ungefragt im Paket | vorher fragen, Notizen nur auf einen Ordner „Claude Inbox“ |
| Kein fester Ausgabeordner | `claude-output/` in Ressourcen, eine Mappe je Stück. Legt die Vorlage in Etappe 2 selbst an |
| Handout-Schritt 5 aus dem Kundenhandout gelöscht | bleibt stehen, auch wenn der Use Case ohne Terminal auskommt. Kunden wollen später fast immer ein Plugin oder eine Verbindung |
