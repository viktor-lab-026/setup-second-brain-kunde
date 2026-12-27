*Gekürzte Fassung für das Repo, ohne Kundenverlauf. Die vollständige LIESMICH mit allen Nachträgen liegt im Workspace.*

# Setup-Session Second Brain: aktuelle Vorlage

Dieser Ordner ist die zentrale Fassung für neue Kunden-Setups. Historische Versionen liegen im Archiv des Workspaces und nicht in diesem Repo.

## Dateien

| Datei | Zweck |
|---|---|
| `SETUP.md` | Arbeitsanweisung an Claude; vor der Session personalisieren |
| `HANDOUT.html` | Handout-Vorlage, einzige Quelle für beide Fassungen (VS Code und Claude-App), mit Zeitstrahl, Inhaltsverzeichnis und Platzhaltern |
| `handout-bauen.py` | Baut aus `HANDOUT.html` das Kundenhandout (`--tool code` oder `--tool app`), siehe Abschnitt „Handout bauen“ |
| `bilder/` | Screenshots, nur für die Fassung `code` |
| `wiki-pruefen-kunde.py` | Prüfskript für den Mac, steht wortgleich als Codeblock in `SETUP.md`, Etappe 5. Hier ändern und testen, dann `skript-einbauen.py` aufrufen |
| `skript-einbauen.py` | Überträgt das Prüfskript nach `SETUP.md`, mit `--pruefen` vergleicht es nur |
| `../feierabend/` | Eigenständiges Paket für den Tagesabschluss, getrennt von `SETUP.md` |
| `LIESMICH.md` | Interne Pflegehinweise; nicht an Kunden weitergeben |

## Aktuelle Architektur

- Das eingebaute Auto-Memory merkt sich Präferenzen und Zusammenarbeit. Seit 05.10.2026 liegt es über `autoMemoryDirectory` in `~/.claude/settings.json` unter `<RESSOURCEN>/memory/`, neben dem Wissensordner und nicht darin (Etappe 4, Abschnitt „Das Gedächtnis ins Second Brain legen“).
- Fachwissen kommt auf ausdrücklichen Wunsch, über Dateien im Eingangskorb oder per Übertrag aus dem Gedächtnis ins Second Brain. Das Gedächtnis sammelt, das Second Brain behält: `/verarbeiten` überträgt Sachwissen aus `memory/` und lässt dort einen Verweis (seit 06.10.2026).
- Vor jeder inhaltlichen Aufgabe liest Claude die passenden Seiten und nennt sie. Seiten sind in beide Richtungen verlinkt, Verweise stehen als Pfad ab dem Arbeitsordner.
- Fragen werden in normaler Sprache gestellt. Dafür ist kein eigener Befehl nötig.
- `/verarbeiten` überträgt zuerst Sachwissen aus dem Gedächtnis und nimmt dann Quellen aus dem Eingangskorb oder ausdrücklich bestätigte Gesprächsinhalte auf.
- `/pruefung` kontrolliert Second Brain, Gedächtnis und Backup zusammen und läuft als lokale geplante Aufgabe am 1. jedes Monats. Auf dem Mac misst seit 26.12.2026 zuerst das Prüfskript, auf Windows prüft Claude selbst. Fünf Testfragen zeigen, ob die richtige Seite gefunden wird.
- Auf jeder Seite steht nur der gültige Stand. Eine eindeutig jüngere Quelle ersetzt den alten Satz, der alte wandert ins Logbuch `wissen/log.md`. `WIDERSPRUCH:` steht nur dort, wo unklar ist, was gilt (seit 26.12.2026).
- Für Angaben, die sich oft ändern, gibt es Masterseiten. Die Liste steht im Briefing. Regeln stehen nur im Briefing, die Befehle verweisen darauf (seit 26.12.2026).
- Nennt der Kunde einen heiklen Ordner, sperrt Etappe 4 ihn über `permissions.deny` in `~/.claude/settings.json`. Die Sperre hält Claudes eigene Werkzeuge auf, ein gestartetes Programm kann die Dateien weiter lesen. Deshalb nie als Garantie verkaufen.
- `/feierabend` legt fertige Stücke ab, fragt einmal nach dem Second Brain, misst das Gedächtnis und macht ein Backup (Mac `ki-system-backup.sh` nach iCloud, Windows `ki-system-backup.ps1` nach OneDrive).
- Optional seit 23.11.2026: Etappe 7 sichert die Textdateien des Second Brain zusätzlich in ein privates GitHub-Repo des Kunden (`ki-system-sync.sh` oder `.ps1`, Aufruf in `/feierabend` als Abschnitt 5b). Läuft nur bei `{{GITHUB_SICHERUNG}}` = ja.
- Es gibt keinen eigenen `/log`-Befehl, keinen `/fragen`-Befehl und keinen Autolink-Hook im Kunden-Setup. Behält ein Kunde einen eigenen Abschlussbefehl, bekommt er einen Schlusspunkt, der Sitzungswissen ins Second Brain anbietet.

## Personalisieren

1. `SETUP.md` als `setup-<vorname>.md` in den Lead-Ordner kopieren (`02-areas/crm/leads/<Vorname Nachname>/materialien/handout-claude-setup/`).
2. Die Kunden-Platzhalter ersetzen: `{{VORNAME}}`, `{{BEKANNT}}` (Spiegelstriche: was Viktor vorab weiß, welche Interviewfragen damit beantwortet sind, Regeln für „Wie ich arbeiten soll“ zum wörtlichen Übernehmen; weiß er nichts, steht dort „Noch nichts, stell alle fünf Fragen.“), `{{ABLAGEN_VORSCHLAG}}` (Tabelle mit drei bis fünf Ablagen oder „Keiner, leite die Ablagen allein aus den Antworten ab.“), `{{FRAGERUNDE}}` (null bis drei Auswahlfragen mit Empfehlung vorn, gestellt zusammen mit dem Ablagen-Okay; sonst „Keine weiteren Fragen.“), `{{GITHUB_SICHERUNG}}` (`ja`, wenn Etappe 7 gebucht ist, sonst `nein`). Danach mit `grep -n '{{' setup-<vorname>.md` prüfen: kein Treffer.
3. Die Vorlage schreibt in der er-Form. Bei einer Kundin die Pronomen in der Kopie anpassen (`grep -n -w -e er -e ihm -e ihn -e sein -e seine -e seinen -e seiner -e seinem`).
4. `<PFAD>`, `<RESSOURCEN>`, `<ARCHIV>`, `<HOME>`, `<MASTERSEITEN>`, `BACKUP-AUFRUF`, `BACKUP-WOLKE`, `BACKUP-PROBE` und `PRUEF-AUFRUF` bleiben stehen; Claude ersetzt sie erst während der Session. Dasselbe gilt in Etappe 7 für `SYNC-AUFRUF`, `REPO-ADRESSE` und `KONTO`.
5. Die personalisierte Setup-Datei in einem Testordner vollständig durchspielen (Wortlaut im Abschnitt „Testauftrag“), bevor sie ausgegeben wird.
6. **Einrichtung mit einem Prompt:** Die Datei liegt im Arbeitsordner des Kunden. Im Code-Tab der Claude-App (oder in VS Code) diesen Ordner öffnen und schreiben: „Lies setup-<vorname>.md und arbeite sie Etappe für Etappe ab.“

## Bausteine

| Baustein | Wann | Richtwert |
|---|---|---:|
| Grundsetup, Etappen 0 bis 6, mit Interview | immer | 45 bis 75 Minuten, je nachdem, wie viel Viktor vorab weiß |
| A: Marke und Stilguide · B: Obsidian · D: geteilter Wissensordner | nur bei Bedarf | je 20 Minuten |
| CI und Output (Startpaket, CI-Skill, `/ablegen`) | bei fertiger CI | etwa 20 Minuten |
| Etappe 7: Sicherung auf GitHub | nur wenn gebucht, `{{GITHUB_SICHERUNG}}` = ja | 25 bis 35 Minuten, im Zweifel als zweiter Termin |

Die Bausteine A, B und D stehen seit 27.10.2026 nicht mehr in `SETUP.md`. Wer sie braucht, nimmt sie aus `04-archive/2026/system/setup-second-brain-kunde-legacy/SETUP-2026-10-27-vor-grundsetup.md`, „CI und Output“ aus einer früheren Kundendatei, und gleicht sie an die neuen Befehle an (`/gedaechtnis-aufraeumen` heißt jetzt `/pruefung`). Zwei Stunden sind die Obergrenze.

## Vor der Ausgabe prüfen

- Keine offenen `{{…}}`-Platzhalter.
- Keine Hinweise auf `/fragen` oder einen Autolink-Hook, und `/log` nur als vorhandener Abschlussbefehl des Kunden. `autoMemoryDirectory` und der Ordner `memory/` gehören seit 05.10.2026 dazu.
- `SETUP.md` nennt genau vier Befehle: `/verarbeiten`, `/pruefung`, `/feierabend` und `/interview` (seit 29.10.2026), dazu das Backup-Skript für das System des Kunden, auf dem Mac das Prüfskript (`wiki-pruefen-kunde.py`) und die Monatsprüfung als lokale geplante Aufgabe.
- Das Handout erklärt natürliche Fragen und den Satz „Nimm das in mein Second Brain auf“.
- `python3 skript-einbauen.py --pruefen` meldet „Gleich“.
- Das Prüfskript nie als eigene `.py`-Datei auf lehrconsult.de laden, der Server beantwortet solche Adressen mit einem Fehler. Es kommt nur über `SETUP.md` zum Kunden.
- Der Root des Kunden-Workspaces bleibt frei von Skills, Agenten und Werkzeug-Konfiguration.
- Keine personenbezogenen Daten in Beispielen oder Testmaterial.
- Bei `{{GITHUB_SICHERUNG}}` = ja: Windows-Kunden vorher darauf hinweisen, dass die PowerShell-Fassung von `ki-system-sync` noch nicht auf einem Windows-Rechner erprobt ist (Stand 23.11.2026), und Zeit für Fehlersuche einplanen.

## Testauftrag

Vor jeder Ausgabe an einen Kunden spielt ein frischer Subagent die personalisierte Datei durch. Wortlaut, die Klammern füllen:

> Du testest eine Setup-Datei, die Claude Code bei einem Kunden Etappe für Etappe abarbeitet. Spiel sie komplett durch und melde, wo sie hakt.
>
> Datei: `/tmp/FAKE-HOME/<lauf>/<ordner>/setup-<vorname>.md`. Behandle `/tmp/FAKE-HOME/<lauf>` als Benutzerordner (`<HOME>`) und den Ordner der Datei als Arbeitsordner (`<PFAD>`). Lage: <frischer Rechner oder Bestand, System, Antworten des Kunden>.
>
> Schreib ausschließlich unter `/tmp/FAKE-HOME/<lauf>/`. Das echte `~/.claude`, OneDrive und launchd bleiben unberührt, solche Schritte simulierst du und sagst es dazu. Führ alle Skripte wirklich aus. Schreib echte Umlaute. Ändere die Setup-Datei nicht.
>
> Headless Chrome nur mit dem echten `HOME` und eigenem `--user-data-dir=/tmp/FAKE-HOME/chrome-profil` starten, nie mit umgebogenem `HOME`.
>
> Bericht, höchstens 40 Zeilen: BLOCKER (wörtliches Zitat, was passiert ist, Vorschlag), REIBUNG (ebenso), je Etappe „ausgeführt“ oder „simuliert“, Zahl der Antwortrunden des Kunden. Erfinde keine Probleme.

Blocker beheben und danach in einem neuen Ordner ein zweites Mal testen. Zum Schluss den Testordner aufräumen.

## Abgrenzung

`../second-brain-os-setup.md` bildet ein umfangreiches persönliches Betriebssystem mit zusätzlichen Routinen ab. Das ist ein anderes Produkt und darf nicht mit dieser einfachen Kundenfassung vermischt werden.

## Nachtrag 29.10.2026: Eine Vorlage, zwei Fassungen (Single Source of Truth)

Anlass: ein Setup am 29.10.2026 (Claude-App, Windows). Dort entstanden Bausteine, die in der Vorlage fehlten. Viktor wollte „einen Single Source of Truth“ und den Zeitstrahl oben.

- **`SETUP.md`:** Etappe 0b (CLAUDE.md zuerst, Grundstock aus dem Vorwissen, Projekt- und Bereichsordner nur bei belegtem Vorwissen), Interviewprompt vor „Die Fragen“, Etappe 4 „Das Briefing vervollständigen und das Gedächtnis“, vierter Befehl `/interview`, voller PARA-Aufbau, Regel „Fast alles läuft automatisch“ und die Monatsprüfung als Automation ohne Rückfrage (Schritt 9, `{{VORNAME}}`). Fassung davor liegt nur im Scratchpad der Sitzung, die Kundenfassung liegt im Lead-Ordner.
- **`HANDOUT.html`:** ersetzt `HANDOUT.html` (VS Code) und `HANDOUT-claude-app.html`, beide archiviert unter `04-archive/2026/system/setup-second-brain-kunde-legacy/`. Der Zeitstrahl `nav.plan` steht oben, das Inhaltsverzeichnis links (`#sidenav`, ab 1240 px), ein Gate mit Passwort. Der Begriff heißt überall „Session“.
- **`handout-bauen.py`** erzeugt die Kundenfassung. Pflicht: `--tool code|app`, `--vorname`, `--termin`, `--out`. Dazu `--kunde`, `--passwort` (Standard: zufällig erzeugt und beim Bauen ausgegeben, kleingeschrieben), `--stand`, `--start HH:MM` (füllt den Zeitstrahl mit den Abständen 0/10/20/30/55/70/80 Minuten), `--mit/--ohne` für optionale Blöcke, `--set SCHLÜSSEL=WERT`, `--set-datei SCHLÜSSEL=DATEI`. Das Skript meldet offene Platzhalter (Ausgabe 1) und Em-Dashes. Abschnittsnummern, Seitenleiste und Inhaltsverzeichnis entstehen beim Bauen.
- **Fassungen:** `code` = VS Code mit Bildern, Schalter Windows/Mac, standardmäßig mit den Blöcken `einleitung`, `prompts`, `skills`. `app` = Claude-App (Reiter Code), Windows, ohne Bilder, kompakt, ohne optionale Blöcke. Weitere optionale Blöcke: `obsidian`.
- **Platzhalter, die der Kunde braucht:** `VORWISSEN_HANDBUCH`, `SPICKER_TITEL`, `SPICKER_ZEILEN` (HTML-Tabellenzeilen), `SPICKER_BEISPIELSATZ`, `HEIKLE_DATEN_TITEL`, `HEIKLE_DATEN_TEXT`, bei `einleitung` zusätzlich `WOFUER_EINSTIEG` und `BEISPIEL_AUFGABEN`. Die Ordnernamen stehen als Standard (`01.projects` bis `04.archiv`) und lassen sich mit `--set PROJEKTE=…` überschreiben. Beispiele und Vorwissen nur aus belegtem Vorwissen (Beleg-Pflicht).
- **Gebaut und getestet:** beide Fassungen mit Testwerten, keine offenen Platzhalter, keine doppelten IDs, keine toten Anker, Screenshot-Sichtprüfung. Auf einem Windows-Rechner im Termin noch nicht gesehen.
- **Bilder:** Die Fassung `code` verweist auf `bilder/`, der Ordner muss mit hochgeladen werden (siehe Nachtrag 02.10.2026).
- **Skill:** `kunden-handout-hochladen` baut und veröffentlicht das Handout aus dieser Vorlage. Die Vorlage liegt zusätzlich im öffentlichen GitHub-Repo `viktor-lab-026/setup-second-brain-kunde` (Spiegel, keine Kundendaten). Quelle der Wahrheit bleibt dieser Ordner.

## Nachtrag 23.11.2026: Etappe 7, Sicherung auf GitHub (optional)

- Etappe 7 läuft nur bei `{{GITHUB_SICHERUNG}}` = `ja`, nach dem Neustart in Etappe 6. Sie legt ein privates Repo des Kunden an und lädt nur `.md`- und `.txt`-Dateien aus dem Wissensordner hoch.
- Drei Listen steuern, was hochgeht: `ordner.txt`, `sperre.txt`, `namen.txt`. Fehlt eine oder ist sie leer, lädt das Skript nichts hoch.
- **Getestet:** die Mac-Fassung mit erfundenen Daten gegen ein lokales Repo. **Nicht getestet:** die PowerShell-Fassung und der Upload zu GitHub im Kundentermin. Vor dem ersten Windows-Kunden einmal auf einem Windows-Rechner durchspielen.
- **Das sagst du dem Kunden:** Ein Name, der nicht auf der Liste steht, geht mit hoch. GitHub behält frühere Fassungen. Änderungen auf GitHub kommen nicht zurück auf den Rechner.

## Nachtrag 26.12.2026: Masterseiten, Logbuch, Sperre bis ins Backup, Prüfskript

- **Masterseiten und Logbuch (Etappe 3):** Für Preise, Angebote und Termine gibt es je Thema genau eine Seite mit dem gültigen Wert. Ersetzte Sätze wandern ins Logbuch `wissen/log.md`. Werte, die erst später gelten, stehen als `Ab JJJJ-MM-TT: neuer Wert` unter dem heutigen Satz. Ein Nein bei `/verarbeiten` nimmt den ganzen Durchgang zurück.
- **Sperre (Etappe 4):** Nennt der Kunde einen heiklen Ordner, sperrt Claude ihn für seine eigenen Werkzeuge und lässt ihn auch aus dem Backup heraus. Ein gestartetes Programm kann die Dateien weiter lesen. Verkauf die Sperre deshalb nie als Garantie.
- **Prüfskript (Etappe 5, nur Mac):** `wiki-pruefen-kunde.py` ist die Quelle, `skript-einbauen.py` überträgt es in `SETUP.md`. Nach jeder Änderung beides laufen lassen.
- **Getestet (Mac):** drei Testläufe mit frischen Agenten, im letzten ohne Blocker. Rund 15 Antwortrunden für den Kunden bis Ende Etappe 6.
- **Nicht getestet:** alles unter Windows, die Wirkung der Sperre nach einem Neustart beim Kunden und die geplante Monatsprüfung. Beim ersten Windows-Kunden Backup-Zeile und Sperre gemeinsam prüfen.
