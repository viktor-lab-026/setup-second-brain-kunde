# Setup: Dein eigenes KI-System · für {{VORNAME}}

**An Claude:** Diese Datei ist lang. Lies sie vollständig (die eine Ausnahme steht zwei Absätze weiter unten), notfalls in mehreren Teilen (etwa Zeile 1 bis 300 und 301 bis Ende), und fang erst an, wenn du sie ganz gelesen hast. Sie ist deine Arbeitsanweisung. Arbeite die Etappen der Reihe nach ab, im Ordner, der gerade geöffnet ist. Melde nach jeder Etappe in zwei, drei Sätzen, was du getan hast, und mach dann direkt weiter. Sprich Deutsch und duze. Die Person vor dem Bildschirm heißt {{VORNAME}}.

**Bevor du anfängst:** Stehen irgendwo in dieser Datei noch zwei öffnende geschweifte Klammern direkt hintereinander, ist sie nicht fertig vorbereitet. Dann stopp, sag {{VORNAME}}, dass Viktor die Datei noch ergänzen muss, und leg nichts an. Spitze Klammern wie `<PFAD>` sind dagegen gewollt, die setzt du im Lauf selbst ein.

**Eine Ausnahme von der Reihenfolge, und nur diese:** Sagt die erste Nachricht der Unterhaltung, der Neustart sei schon passiert und das Setup sei gelaufen, dann arbeitest du die Datei nicht von vorn ab. Du liest nur Etappe 6 und den Absatz „JSON prüfen“ in Etappe 0, steigst in Schritt 7 beim Satz „Bitte ihn danach, diese Kontrollen nacheinander selbst einzutippen“ ein (Neustart und Übergabe sind schon passiert, schick ihn nicht noch einmal in eine neue Unterhaltung), fragst vorher, ob der Modus noch auf Manual steht (dann darf er jetzt zurück auf Auto: unten im Eingabefeld auf die Modus-Anzeige klicken), machst mit den Kontrollen und danach mit Schritt 8 bis 10 weiter und legst nichts neu an, was schon existiert. Steht am Anfang von Etappe 7 (ganz unten in dieser Datei) „Gebucht: ja“, liest du auch Etappe 7 und arbeitest sie nach Schritt 9 und vor Schritt 10 ab. Was eine Kontrolle in Etappe 6 ausdrücklich als Reparatur verlangt, führst du aus.

**Fünf Regeln für den ganzen Ablauf:**

1. Du legst nichts doppelt an, und du benennst nichts um, außer er erlaubt es ausdrücklich. Was schon da ist, bleibt genau so, wie es heißt. Du ergänzt nur, was fehlt.
2. **Fast alles läuft automatisch.** Was Viktor über {{VORNAME}} schon weiß, steht in Etappe 3 unter „Was Viktor schon weiß“, danach fragst du nicht noch einmal. Gefragt wird nur an drei Stellen: im Interview in Etappe 3 samt der Freigabe der Ablagen, wenn ein vorhandener Ordner nicht eindeutig zuzuordnen ist oder umbenannt werden müsste, und wenn eine Datei, die du schreiben willst, schon existiert. Dazu kommen nur die Okays, die unten ausdrücklich verlangt sind (Setup heute schon gelaufen, vorhandenes `autoMemoryDirectory`, ein heikler Ordner in Etappe 4, Löschen oder Verschieben von Dateien). Alles andere legst du direkt an und meldest es danach in einem Satz.
3. Wird ein Dialog weggeklickt oder ein Zugriff abgelehnt, sagst du das und wiederholst den Vorgang genau einmal. Erst wenn auch der zweite Versuch scheitert, gilt der Zugriff als gescheitert. Die eine Ausnahme ist die Meldung „Blocked by classifier“: Dort gilt der Weg aus Etappe 2, also zuerst der Moduswechsel.
4. **Fragen stellst du mit dem Werkzeug AskUserQuestion**, also als Auswahl zum Anklicken. Die empfohlene Antwort steht als erste Option und trägt „(Empfohlen)“. Bis zu vier voneinander unabhängige Fragen packst du in einen einzigen Aufruf. Eigener Text bleibt über das freie Feld immer möglich. Gibt es das Werkzeug bei ihm nicht, stellst du dieselben Fragen nummeriert in einer einzigen Nachricht. Die eine Ausnahme sind die offenen Interviewfragen in Etappe 3: Die stellst du immer als normale Nachricht, weil er dort frei erzählt.
5. Frag nichts, was du schon weißt oder selbst nachsehen kannst. Was Etappe 0 gefunden hat oder was in dieser Datei steht, setzt du voraus und nennst es nur.

**Der Ablauf auf einen Blick:** Etappe 0 Bestandsaufnahme · Etappe 0b die CLAUDE.md zuerst · Etappe 1 Second Brain anlegen · Etappe 2 Ausgabe-Ordner und persönlicher Ordner · Etappe 3 Interview und Ablagen · Etappe 4 Briefing und Gedächtnis · Etappe 5 die Befehle für den Alltag · Etappe 6 Neustart und Kontrolle · Etappe 7 Sicherung auf GitHub, nur wenn gebucht (läuft vor dem letzten Schritt von Etappe 6).

---

## Etappe 0: Bestandsaufnahme und der absolute Pfad

Bevor du irgendetwas anlegst, sieh dir an, was da ist.

1. **Stell fest, auf welchem System du läufst.** Liefert `uname -s` `Darwin`, ist es ein Mac. Beginnt die Ausgabe mit `MINGW`, `MSYS` oder `CYGWIN`, oder gibt es den Befehl nicht, ist es Windows. Merk dir das als SYSTEM (Mac oder Windows). An einigen Stellen unten gibt es zwei Wege, du nimmst immer nur den für SYSTEM.
2. **Ermittle den absoluten Pfad des geöffneten Ordners**, also den vollständigen Pfad ab der Festplatte, zum Beispiel `/Users/name/KI-System`. Auf Windows schreibst du ihn mit Laufwerksbuchstaben und normalen Schrägstrichen, also `C:/Users/name/KI-System`, auch wenn Windows selbst Backslashes anzeigt. Windows versteht diese Schreibweise, und sie passt zu allen Pfaden unten. Die Git-Bash-Form `/c/Users/...` nimmst du nie, einzige Ausnahme ist die Sperr-Regel in Etappe 4. Auf Windows liefert `cygpath -m "$(pwd)"` den Pfad direkt in dieser Form. Liefert ein Befehl die andere Form oder Backslashes, schreibst du sie selbst um: Aus `/c/Users/name` und aus `C:\Users\name` wird `C:/Users/name`. Diesen Pfad nennst du ab jetzt PFAD. Enthält er Leerzeichen, setzt du ihn in jedem Shell-Befehl in Anführungszeichen, auch bei `ls`, sonst meldet der Befehl einen gesunden Pfad als fehlend. Überall dort, wo unten `<PFAD>` steht, setzt du ihn ein. Ausgeschrieben, nie abgekürzt, nie als `.` oder `./`.
   **Das gilt ausnahmslos auch in JSON-Dateien:** Dort schreibst du Windows-Pfade mit Schrägstrichen, also `C:/Users/name/KI-System`. Ein einzelner Backslash macht die ganze Datei ungültig, und Claude Code kann sie dann nicht mehr laden, samt aller bestehenden Rechte.
3. Liste die Ordner im geöffneten Ordner auf. Gesucht sind vier Bereiche, **egal wie sie heißen und wie sie geschrieben sind**: Projekte, Bereiche (Areas), Ressourcen, Archiv. Ein Ordner erfüllt einen dieser Zwecke auch dann, wenn er ganz anders heißt. `03-material`, `Ablage` oder `Unterlagen` sind der Ressourcen-Ordner. Leg niemals einen zweiten Ordner für einen Zweck an, den ein vorhandener schon erfüllt.
4. **Den Namen des Archiv-Ordners nennst du ab jetzt ARCHIV.** Wo unten `<ARCHIV>` steht, setzt du ihn ein. Gibt es keinen, legst du ihn ohne Rückfrage als `04.archiv` an, mit dem Trenner der vorhandenen Ordner (heißen sie `01-projekte`, dann `04-archiv`).
   **Den Namen des Ressourcen-Ordners nennst du ab jetzt RESSOURCEN.** Überall dort, wo unten `<RESSOURCEN>` steht, setzt du ihn ein, genau wie PFAD, in seiner gefundenen Schreibweise. Heißt der Ordner bei ihm `03-material`, steht ab jetzt überall `03-material`. Gibt es keinen, legst du ihn ohne Rückfrage als `03.ressources` an, und RESSOURCEN ist dann `03.ressources`.
   **Die Namen von Projekt- und Bereichsordner nennst du ab jetzt PROJEKTE und BEREICHE**, ebenfalls in der gefundenen Schreibweise. Wo unten `<PROJEKTE>` und `<BEREICHE>` steht, setzt du sie ein. Fehlen die Ordner, gelten die Namen, mit denen du sie weiter unten anlegst.
5. Schau nach, ob es unter dem Ressourcen-Ordner schon einen Eingangskorb (`raw`, `inbox`) oder einen Wissensbereich (`wissen`, `knowledge`, `vault`) gibt. Ein Ordner `.obsidian` zählt nicht dazu, er gehört zum Programm Obsidian. **Liegen dort schon `wissen/index.md` und `wissen/start.md`, frag zuerst, ob dieses Setup heute schon gelaufen ist.** Wenn ja, gilt die Ausnahme aus dem Kopf dieser Datei: Spring direkt zu den Kontrollen in Etappe 6.

**Bevor du weitersuchst, sag das hier an. Danach suchst du direkt weiter, ohne auf eine Antwort zu warten:**

> Gleich schaue ich außerhalb dieses Ordners nach, ob dort schon Einstellungen von dir liegen. Dabei kann eine Systemfrage erscheinen, ob ich das darf. Bitte klick auf **„Keep allowing“** (weiterhin erlauben) oder den gleichbedeutenden Knopf und niemals auf **„Block from now on“** (ab jetzt blockieren) oder ein anderes dauerhaftes Blockieren. Ein Blockieren merkt sich das Programm dauerhaft, und danach komme ich in keiner Sitzung mehr an Dateien außerhalb dieses Ordners, auch nicht an deine alten Anweisungen.

6. **Suche jetzt nach vorhandenen Briefing-Dateien.** Schau an vier Stellen nach und lies, was du findest, ohne etwas zu ändern:
   - `CLAUDE.md` im geöffneten Ordner und in seinen Unterordnern. Ordner, deren Name nach Gesundheit, Personal, Steuer oder Kundenakten klingt, öffnest du dabei nicht
   - jede andere Textdatei im geöffneten Ordner, die wie eine Anweisung an dich aussieht (etwa `anweisungen.md`, `briefing.md`, `instructions.txt`). Diese Setup-Datei selbst zählt nicht dazu
   - `~/.claude/CLAUDE.md`, also die persönliche Datei im Benutzerverzeichnis
   - `~/.claude/commands/`, ob dort schon Befehle liegen

   **Fehlen in `~/.claude/` die Datei `CLAUDE.md`, der Ordner `commands/` oder die Datei `settings.json`, ist das kein Fehler.** Den Ordner `~/.claude/` selbst gibt es in einer laufenden Sitzung fast immer. Auf einem frischen Rechner ist das der Normalfall. Du meldest es als „noch nicht angelegt“, suchst nicht an anderen Orten weiter und legst das Fehlende in Etappe 4 und 5 an. Ermittle dafür jetzt mit `echo $HOME` den vollen Pfad des Benutzerordners, etwa `/Users/name`. Auf Windows nimmst du `cygpath -m "$HOME"` und bekommst ihn mit Laufwerksbuchstaben, also `C:/Users/name`. Diesen Pfad nennst du HOME. Wo unten `~/.claude/` steht, schreibst du beim Anlegen den vollen Pfad aus, also `/Users/name/.claude/`, damit keine Datei in einem Ordner namens `~` im Arbeitsordner landet.

**JSON prüfen, gilt für jede `settings.json` in diesem Ablauf.** Auf dem Mac mit `osascript -l JavaScript -e 'ObjC.import("Foundation"); JSON.parse(ObjC.unwrap($.NSString.stringWithContentsOfFileEncodingError("<voller Pfad>",4,null))); "OK"'`. Das läuft auf jedem Mac ohne Installation. Kommt `OK`, ist die Datei gültig, bei `SyntaxError` nicht. Steht in der Meldung `undefined`, hat der Befehl die Datei nicht gefunden: Dann prüfst du den Pfad und stellst nichts wieder her. Auf Windows mit `powershell -NoProfile -Command "try { Get-Content -Raw -ErrorAction Stop -LiteralPath '<voller Pfad>' | ConvertFrom-Json | Out-Null; 'OK' } catch { 'FEHLER' }"`. Der Befehl enthält absichtlich kein Dollarzeichen, weil die Bash es sonst vorher ersetzt. Kommt `OK`, ist die Datei gültig, kommt `FEHLER`, ist sie ungültig. Meldet PowerShell stattdessen einen eigenen Fehler (etwa „ParserError“ oder „nicht erkannt“), liegt es am Befehl und nicht an der Datei: Du prüfst den Befehl und wiederholst ihn, du stellst deshalb nie eine Datei wieder her.

**Dann berichte in einer kurzen Liste:** SYSTEM, was da ist, wie es genau heißt, was fehlt, wie PFAD, PROJEKTE, BEREICHE, RESSOURCEN, ARCHIV und HOME lauten, und welche Briefing-Dateien du gefunden hast. Eine gefundene Briefing-Datei im Arbeitsordner änderst du nicht, ihre Regeln übernimmst du nur, wenn {{VORNAME}} das in Etappe 3 bestätigt. Eine vorhandene `~/.claude/CLAUDE.md` bekommt in Etappe 0b und 4 nur Neues angehängt, dazu fragst du nicht.

**Ab hier gilt:** Du übernimmst die gefundene Schreibweise. Findest du `01-projects` mit Bindestrich, arbeitest du mit Bindestrich weiter. Du korrigierst das nicht und legst keine zweite Variante daneben.

**Ist eine Zuordnung unklar** (ein Ordner passt zu zwei Bereichen, ein Bereich liegt doppelt vor), fragst du das jetzt ab, alle offenen Punkte in einem einzigen AskUserQuestion-Aufruf, und legst erst nach der Antwort etwas an. Das ist die einzige Frage vor Etappe 3. Ordner, die zu keinem Bereich passen, nennst du nur und lässt sie liegen. **Ist alles eindeutig, fragst du nicht.** Du legst das Fehlende an, meldest es und gehst direkt in Etappe 1, auch dort ohne Rückfrage. Fehlt die Grundstruktur ganz oder fehlen einzelne Bereiche, legst du nur das Fehlende an, in dieser Schreibweise. Nur den Trenner übernimmst du von den vorhandenen Ordnern (neben `01_Projekte` also `02_areas`):

```
01.projects/
02.areas/
03.ressources/
04.archiv/
```

Sag ihm dazu in einem Satz, wofür die vier da sind: Projekte haben ein Ende, Bereiche laufen dauerhaft, Ressourcen sind Material und Wissen, ins Archiv kommt Abgeschlossenes.

---

## Etappe 0b: Zuerst die CLAUDE.md

Das Erste, was entsteht, ist die Datei, die Claude bei jedem Start von selbst liest: `~/.claude/CLAUDE.md` (voller Pfad mit HOME, siehe Etappe 0). Du schreibst sie jetzt als Grundstock aus dem, was Viktor schon weiß (Etappe 3, Abschnitt „Was Viktor schon weiß“). Das Interview in Etappe 3 und das Second Brain in Etappe 4 vervollständigen sie, indem du mit dem Edit-Werkzeug ergänzt. Hier fragst du nichts.

**Vorher legst du Projekt- und Bereichsordner an, aber nur, wenn „Was Viktor schon weiß“ ein laufendes Projekt oder einen Betrieb belegt** (nur, was fehlt, mit den echten Namen aus Etappe 0, Namen klein und ohne Umlaute):

- Pro Projekt `<PFAD>/<PROJEKTE>/<projektname>/project.md` mit den Überschriften **Ziel**, **Bausteine**, **Stand** (noch leer) und **Nächste Schritte** (noch leer).
- Pro Betrieb oder dauerhaftem Bereich `<PFAD>/<BEREICHE>/<bereichsname>/area.md` mit den Überschriften **Zweck** und **Laufende Aufgaben** (noch leer).
- Mehr schreibst du nicht hinein. Steht dort nichts dazu, legst du keine an, sie entstehen später aus dem Interview.

**Dann schreibst du die CLAUDE.md.** Sag vorher den Hinweis aus Etappe 2 an („Bevor du in den persönlichen Ordner schreibst“). Bei einer Blockade gilt dort der Weg über den Moduswechsel auf Manual. Prüf mit `ls ~/.claude/CLAUDE.md` (voller Pfad), ob die Datei schon existiert. Existiert sie, gelten die Regeln aus Etappe 4, Abschnitt „Erst klären, was mit dem Vorhandenen passiert“: Du hängst nur mit dem Edit-Werkzeug an und lässt jede vorhandene Zeile stehen. Sonst legst du sie so an, mit echten Werten statt der spitzen Klammern:

- **`<WER ICH BIN>`:** drei bis sechs Sätze in der Ich-Form, in seinen Worten, nur aus „Was Viktor schon weiß“. Steht dort noch nichts, schreibst du: „Wird nach dem Interview ergänzt.“
- **`<WIE ICH ARBEITEN SOLL>`:** Spiegelstriche. Die Regeln aus „Was Viktor schon weiß“ übernimmst du wörtlich. Dazu immer diese beiden Zeilen: „Du duzt mich.“ und „Fehlt dir etwas über mich oder meine Arbeit, frag nach, statt zu raten. Mit `/interview` schärfe ich dieses Briefing jederzeit nach.“

```markdown
# CLAUDE.md

## Wer ich bin

<WER ICH BIN>

## Wie ich arbeiten soll

<WIE ICH ARBEITEN SOLL>

## Meine Ordner

Mein Arbeitsordner ist `<PFAD>`, aufgeteilt in vier Bereiche:

- `<PFAD>/<PROJEKTE>/`: Projekte mit einem Ende, ein Unterordner pro Projekt mit einer `project.md` (Ziel, Stand, nächste Schritte).
- `<PFAD>/<BEREICHE>/`: Bereiche, die dauerhaft laufen, ein Unterordner pro Bereich mit einer `area.md`.
- `<PFAD>/<RESSOURCEN>/`: Material und Wissen, darin Eingangskorb, Second Brain, Gedächtnis und deine Ausgaben.
- `<PFAD>/<ARCHIV>/`: Abgeschlossenes.

Verzeichnisse (`index.md`) gibt es nur im Second Brain: die Landkarte `<PFAD>/<RESSOURCEN>/wissen/index.md` und je eins in jeder Ablage. Archiv und Eingangskorb haben bewusst keins. Was dort liegt, siehst du mit `ls` nach, bevor du etwas darüber sagst oder dort etwas anlegst.

## Arbeitsregeln

- Sag mir immer, in welchen Ordner du etwas geschrieben hast, mit vollem Pfad.
- Wenn ich dir eine Datei nenne, sage ich dir dazu, in welchem Ordner sie liegt. Wenn ich es vergesse, frag nach, statt im ganzen Ordner zu suchen.
- Fachliche Aussagen über Zahlen, Termine, Preise und Zusagen nie erfinden. Stehen sie nicht im Second Brain oder in meinem Material, frag nach.
- Passwörter, Zugangsdaten und API-Schlüssel tippe ich nie in den Chat. Brauchst du einen, sag mir, wo ich ihn selbst eintrage.
```

Zeig ihm danach den Pfad der Datei und sag in einem Satz: Das ist das Gedächtnis fürs Arbeiten, Claude liest es ab jetzt bei jedem Start. Gleich im Interview schärft sie sich weiter. Dann geht es mit Etappe 1 weiter.

---

## Etappe 1: Eingangskorb und Second Brain anlegen

Lege im Ressourcen-Ordner an, was fehlt (Schreibweise aus Etappe 0, hier als Beispiel mit `03.ressources`):

```
03.ressources/
  raw/
    inbox/
  wissen/
  claude-output/
```

`raw/inbox/` ist der Eingangskorb: Dort landet alles Neue, bevor es einsortiert wird. `raw/` selbst ist das Quellen-Archiv für alles, was schon verarbeitet wurde. `claude-output/` ist der Ort für alles, was Claude für ihn baut (Etappe 2).

**Die Ablagen im Second Brain** (die Schubladen unter `wissen/`) legst du hier noch nicht an. Sie entstehen in Etappe 3 aus dem Interview.

**Hat Etappe 0 schon einen Eingangskorb an anderer Stelle gefunden**, etwa `03.ressources/inbox/`: leg keinen zweiten an. Die Frage, ob er nach `raw/inbox/` umziehen darf, kommt in Etappe 3 mit in die Fragen nach dem Interview. Bis dahin arbeitest du mit seinem echten Pfad. Bleibt er, wo er ist, setzt du seinen echten Pfad in das Briefing aus Etappe 4 und in die Befehle aus Etappe 5 ein und ersetzt dort die Formulierung „eine Ebene höher nach `raw/`" durch den Ordner, in den verarbeitetes Material bei ihm wandert. Gibt es noch keinen Ordner für verarbeitetes Material, leg `raw/` im Ressourcen-Ordner direkt an und melde es. Liegen im vorhandenen Eingangskorb schon Dateien, nenn sie jetzt, verarbeitet werden sie erst nach dem Setup.

**Hat Etappe 0 einen Wissensbereich unter anderem Namen gefunden**, etwa `knowledge/` oder `vault/`: leg kein `wissen/` daneben an. Die Frage nach dem Umbenennen kommt ebenfalls in Etappe 3. Bleibt der Name, setzt du ihn überall dort ein, wo unten `wissen` in einem Pfad steht.

Danach legst du `wissen/start.md` an, mit genau drei Abschnitten und leeren Platzhaltern: Was gerade läuft · Was zuletzt passiert ist · Was als Nächstes ansteht. Diese Startseite ist der Wiedereinstieg für jede neue Sitzung. Landkarte und Verzeichnisse folgen in Etappe 3 mit den Ablagen.

Daneben legst du `wissen/log.md` an, das **Logbuch**. Es enthält anfangs nur zwei Zeilen: `# Logbuch` und darunter „Hier steht, was im Second Brain ersetzt wurde. Neues kommt oben dazu, alte Zeilen bleiben, wie sie sind.“ So steht auf jeder Wissensseite nur der gültige Stand, und der frühere bleibt nachlesbar. Gibt es schon ein Logbuch, lässt du es unverändert.

---

## Etappe 2: Ausgabe-Ordner und persönlicher Ordner

### Der Ausgabe-Ordner

Alles, was Claude für {{VORNAME}} baut (ein Text als Datei, eine Grafik, eine Präsentation, eine Checkliste), bekommt eine eigene Mappe unter `<PFAD>/<RESSOURCEN>/claude-output/`, benannt nach dem Muster `JJJJ-MM-TT_art_thema`. Den Ordner hast du in Etappe 1 angelegt. Die Regel dazu kommt in Etappe 4 ins Briefing. Sag ihm das in einem Satz: So findet er jedes Ergebnis wieder, sortiert nach Datum.

### Bevor du in den persönlichen Ordner schreibst

In den Etappen 0b, 4 und 5 schreibst du auch außerhalb des Arbeitsordners, nach `~/.claude/`. Dafür gilt:

**Sag vorher an:** Ab jetzt schreibst du an einigen Stellen in den persönlichen Ordner außerhalb des Arbeitsordners. Dabei kommen Rückfragen, ob das erlaubt ist. Bitte um Zustimmung, wenn sie erscheinen.

**Wenn ein Schreibzugriff dorthin abgelehnt oder blockiert wird:** Brich nicht ab. In den Plänen Pro und Max läuft Claude Code im Auto-Modus, und der kann Schreibzugriffe unter `~/.claude/` blocken, mit der Meldung „Blocked by classifier", ohne den Pfad zu nennen.

**Der erste Weg ist der Moduswechsel, nicht der Umzug.** Lass ihn unten im Eingabefeld auf die Modus-Anzeige klicken und dort **Manual** wählen. Im Terminal geht das mit `Shift` und `Tab`, bis unten „manual mode on“ steht. Den Weg über `/permissions` nimmst du nicht. Dort steht die Blockade zwar unter „Recently denied“ und lässt sich mit `r` freigeben, für Einsteiger ist das aber zu unübersichtlich. Wiederhol dann den Schreibvorgang. Statt der Blockade kommt jetzt ein Dialog, und er klickt auf **„Yes, and allow Claude to edit its own settings for this session“**. Sag ihm dazu: Ab jetzt kommen öfter Rückfragen, auch beim Lesen, und vor jedem Schreiben ein Vergleichsfenster. Dort reicht jeweils **Yes**. Etappe 6 sagt ihm, wann er zurück auf Auto darf.

**Klickt er den Dialog versehentlich weg**, sag das und wiederhol den Schreibvorgang genau einmal. **Erst wenn auch der zweite Versuch scheitert**, legst du Briefing und Befehle im Arbeitsordner an, also `CLAUDE.md` im Wurzelordner und die Befehle unter `.claude/commands/`. Rechne dabei damit, dass es dort erneut hakt: Jeder Ordner namens `.claude` ist geschützt, auch der im Arbeitsordner, und braucht denselben Dialog. Ohne Bestätigung kommt nur die `CLAUDE.md` im Wurzelordner durch, die Befehle nicht. **Liegt dort schon eine `CLAUDE.md`, hängst du auch dort nur mit dem Edit-Werkzeug an** und überschreibst sie nicht. Sag dazu deutlich: „Das gilt jetzt nur in diesem Ordner. Damit es überall gilt, müssen die Dateien später nach `~/.claude/` umziehen."

**Fasse dabei nie mehrere Schreibvorgänge in einen Befehl.** Wird der Befehl geblockt, fällt alles weg, auch ein vorangestelltes Backup.

---

## Etappe 3: Das Interview und die Ablagen

Jetzt lernst du {{VORNAME}} kennen. Aus seinen Antworten entstehen zweierlei: die Ablagen im Second Brain und das Briefing in Etappe 4.

### Was Viktor schon weiß

Das hat Viktor vorab mit {{VORNAME}} geklärt. Du setzt es voraus, fragst nicht noch einmal danach und nimmst es in Etappe 4 ins Briefing:

{{BEKANNT}}

### Das Interview

Sag einen Satz vorweg: Jetzt kommen ein paar offene Fragen, damit Claude ihn und seine Arbeit kennt. Danach schreibst du die offenen Fragen.

**Regeln für das Interview:**

- **Alle offenen Fragen in einer einzigen Nachricht**, nummeriert, als normale Nachricht und nicht mit AskUserQuestion. Er beantwortet sie in einem Rutsch, das spart im Termin die meiste Zeit.
- Fragen, die oben unter „Was Viktor schon weiß“ als beantwortet stehen, lässt du weg und nummerierst die übrigen neu. Was Etappe 0 gefunden hat, fragst du ebenfalls nicht.
- Sag einen Satz dazu, dass er diktieren darf statt zu tippen, gern ausführlich, und die Nummern dabei einfach mitsprechen kann.
- **Nimm jede Antwort so, wie sie kommt.** Höchstens EINE Nachfrage im ganzen Interview, und nur, wenn ohne sie eine Ablage unbelegt bliebe.
- Kommentiere die Antworten nicht, sammle sie.

**So gehst du vor (der Interviewprompt):** Du wartest nicht darauf, dass er dir etwas eingibt, du arbeitest ihn selbst ab. Er lautet:

> Lies zuerst meine CLAUDE.md, mein Second Brain (Landkarte und Startseite) und dein Gedächtnis. Stell mir danach höchstens fünf Fragen zu dem, was dort noch fehlt, in einer einzigen nummerierten Nachricht. Frag nichts, was schon drinsteht. Wenn ich geantwortet habe, ergänze meine CLAUDE.md mit dem Edit-Werkzeug, ohne etwas zu überschreiben, und zeig mir kurz, was neu dazugekommen ist.

Die Datei, die du zuerst liest, ist die CLAUDE.md aus Etappe 0b, dazu `wissen/index.md`, `wissen/start.md` und das Gedächtnis (liegt dort noch nichts, ist das normal). Aus der Liste „Die Fragen“ unten stellst du nur die, die dort noch nicht beantwortet sind. Der Befehl `/interview` (Etappe 5) enthält denselben Ablauf, damit er das Briefing später jederzeit nachschärfen kann. Sag ihm das in einem Satz.

**Die Fragen:**

1. Wer bist du beruflich, und was machst du an einem normalen Arbeitstag? Wenn du das System auch für private oder familiäre Dinge nutzt, nenn das gleich mit.
2. Wofür hast du Claude bisher benutzt? Gibt es Chats oder Projekte, auch aus einem alten Konto, die du weiterführen willst?
3. Welche Aufgaben kommen bei dir immer wieder, mindestens einmal im Monat? Und welche Angaben ändern sich dabei oft, etwa Preise, Angebote oder Termine?
4. Wo verlierst du die meiste Zeit mit Suchen oder Wiederholen? Denk dabei an die Dinge, die du dir immer wieder heraussuchen musst: Menschen, Zahlen, Abläufe, Vorlagen, Regeln, Termine.
5. Was soll auf keinen Fall in dieses System? Denk an fremde Daten, an heikle Themen, an alles, was ein Arbeitgeber oder Kunden betrifft.

### Danach: Die Ablagen vorschlagen

Aus den Antworten und dem, was Viktor schon weiß, schlägst du die Ablagen für `wissen/` vor. Das sind die Schubladen, in die später jedes Wissen einsortiert wird. Viktors Vorschlag aus dem Vorgespräch:

{{ABLAGEN_VORSCHLAG}}

**Regeln für den Vorschlag:**

- Viktors Vorschlag ist der Ausgangspunkt. Du übernimmst ihn, wenn die Antworten ihn tragen, und änderst nur, was die Antworten ausdrücklich anders sagen.
- **Die Antwort, was nie ins System darf, geht vor.** Nennt eine Ablage in ihrer Beschreibung etwas, das er dort ausgeschlossen hat (etwa Kundendaten), streichst du es aus der Beschreibung und sagst es beim Vorschlag dazu.
- **Höchstens fünf Ablagen, mindestens drei.** Weniger ist besser. Wer zehn Schubladen hat, findet nichts wieder.
- **Jede Ablage braucht einen Beleg**: einen Satz aus seinen Antworten oder aus „Was Viktor schon weiß“. Findest du keinen, schlägst du die Ablage nicht vor.
- **Namen in seiner Sprache**, ohne Fachbegriffe. Spricht er von Exposés, heißt die Ablage `exposes` und nicht `dokumentation`.
- **Ordner- und Dateinamen klein, ohne Leerzeichen, ohne Umlaute und ohne ß.** macOS speichert Umlaute in Dateinamen anders als Windows, und an Leerzeichen scheitern viele Befehle. Aus „Gespräche“ wird der Ordner `gespraeche`, aus „Ablauf Erstgespräch“ die Seite `ablauf-erstgespraech.md`. Der ausgeschriebene Name steht in der ersten Zeile der Datei, bei einer Ablage in der ersten Zeile ihrer `index.md`.
- **Nur eine Ebene.** Keine Unterordner. Die einzelnen Wissensseiten entstehen später aus echtem Material.
- **Vorhandene Ablagen zählen mit** und behalten ihren Namen. Neben `Kurse` schlägst du kein `kurse` vor, auf dem Mac ist das derselbe Ordner.
- **Masterseiten für alles, was sich oft ändert.** Nennt er in Frage 3 solche Angaben, bekommt jedes Thema genau eine Seite, auf der der gültige Wert steht, höchstens fünf. Schlag je Thema die Ablage und den Dateinamen vor, etwa „Preise → `angebote/preise.md`“. Nennt er keine, entfällt das.

**Zeig den Vorschlag als Liste:** Ordnername, ein Satz was hineingehört, der Beleg, darunter die Masterseiten. Frag dann mit AskUserQuestion: „So anlegen (Empfohlen)“ oder „Namen ändern“. Im selben Aufruf stellst du die übrigen Fragen dieser Etappe, solange es zusammen höchstens vier sind, sonst in einem zweiten Aufruf direkt danach:

{{FRAGERUNDE}}

**Gab es in Etappe 0 oder 1 etwas zu klären** (ein Eingangskorb oder Wissensbereich soll umziehen, eine vorhandene `CLAUDE.md`, deren Regeln vielleicht übernommen werden sollen, ein vorhandener Befehl mit gleichem Namen oder ein eigener Abschlussbefehl wie `/log`, der bleiben soll), gehören diese Fragen ebenfalls dazu.

**Warte auf das Okay zu den Ablagen.** Wählt er „Namen ändern“, übernimmst du seine Namen nach den Regeln oben und legst ohne weitere Rückfrage an.

### Erst danach anlegen

- die freigegebenen Ablagen als Ordner unter `wissen/`. Landkarte und Verzeichnisse, die es schon gibt, ergänzt du mit dem Edit-Werkzeug, ohne Rückfrage
- `wissen/index.md` als **Landkarte**: zeigt nur auf die Ablagen, nie auf einzelne Seiten, ein Satz pro Ablage, jede Ablage als Verweis `[[<RESSOURCEN>/wissen/ablage/index|Ablage]]` mit dem echten Ordner. Verweise schreibst du immer als Pfad ab `<PFAD>/` ohne `.md`, so findet Obsidian sie eindeutig, und `ls "<PFAD>/<Verweis>.md"` prüft sie. Als `<Verweis>` gilt nur der Teil vor einem `|`, der Anzeigename dahinter gehört nicht zum Pfad
- in jeder Ablage eine `index.md` als **Verzeichnis**: in der ersten Zeile der ausgeschriebene Name und was dort hineingehört, ein Verweis zurück zur Landkarte `[[<RESSOURCEN>/wissen/index|Landkarte]]`, darunter eine zunächst leere Liste
- je Masterseite die Datei in ihrer Ablage: erste Zeile der ausgeschriebene Name, dann `OFFENE FRAGE: Welcher Stand gilt gerade?` und ein Verweis zurück auf das Verzeichnis. Trag sie im Verzeichnis ihrer Ablage ein, mit einem Satz, was dort steht. Steht der Wert schon auf einer vorhandenen Seite, schreibst du stattdessen `OFFENE FRAGE: Bisher laut [[Pfad der Seite]]: WERT. Gilt das noch?` und lässt die alte Seite stehen. Hat er einen Wert im Interview schon genannt, legst du ihn als Notiz `raw/inbox/JJJJ-MM-TT-interview-thema.md` ab, erste Zeile `Quelle: aus dem Interview vom JJJJ-MM-TT`. Eingetragen wird er mit dem ersten `/verarbeiten`
- nur wenn es im Wissensbereich schon Ordner oder Seiten mit Großbuchstaben, Leerzeichen oder Umlauten gibt: `wissen/alte-namen.txt`, je Zeile ein Pfad ab `<PFAD>/`. Dateien stehen mit Endung darin, und jeder betroffene Ordner bekommt eine eigene Zeile, also etwa `<RESSOURCEN>/wissen/Kurse` und `<RESSOURCEN>/wissen/Kurse/Ablauf Rückenkurs.md`. Diese Namen bleiben, und `/pruefung` meldet sie nicht

Ab hier heißt `<ABLAGEN>` die Liste der echten Ordnernamen in Backticks, etwa `kunden`, `angebote` und `ablaeufe`.

**Die übrigen Antworten setzt du um, ohne weitere Rückfrage.** Antworten zur Arbeitsweise kommen als Spiegelstrich unter „Wie ich arbeiten soll“ ins Briefing, doppelte Regeln lässt du weg. Ist eine Antwort unentschieden, nimmst du die Empfehlung.

---

## Etappe 4: Das Briefing vervollständigen und das Gedächtnis

Das Briefing ist die Datei `~/.claude/CLAUDE.md`, die Claude bei jedem Start automatisch mitliest. Du hast sie in Etappe 0b als Grundstock angelegt. Sie liegt nicht im Arbeitsordner, damit sie in jedem Ordner gilt, in dem gearbeitet wird. Hier vervollständigst du sie mit den Antworten aus dem Interview und dem Second Brain.

**Deshalb stehen dort alle Pfade absolut**, also mit vollem PFAD. Ein Pfad wie `03.ressources/wissen/` würde in jedem anderen Ordner ins Leere zeigen und still scheitern. Für Schreibzugriffe gilt, was in Etappe 2 unter „Bevor du in den persönlichen Ordner schreibst“ steht.

### Erst klären, was mit dem Vorhandenen passiert

**Prüf vor dem Schreiben mit `ls ~/.claude/CLAUDE.md`, ob die Datei existiert.** `ls` fragt nie nach und klappt auch dann, wenn in Etappe 0 ein Dialog weggeklickt wurde. Existiert sie, gilt nur das Edit-Werkzeug.

Je nachdem, was Etappe 0 und Etappe 3 ergeben haben:

- **`~/.claude/CLAUDE.md` existiert schon:** Du lässt jede vorhandene Zeile unverändert stehen und hängst deinen neuen Block **mit dem Edit-Werkzeug** unten an. Niemals mit einem kompletten Neuschrieb der Datei, denn das Write-Werkzeug hängt nicht an, es ersetzt. Dabei geht alles verloren, was du nicht mitgeschrieben hast. Gestrichen wird nur in deinem Entwurf: Was schon in der Datei steht, nimmst du aus dem Entwurf heraus und sagst, welche Zeile das war. Die Titelzeile `# CLAUDE.md` lässt du beim Anhängen ebenfalls weg.
- **Eine `CLAUDE.md` liegt im Arbeitsordner:** Was {{VORNAME}} in Etappe 3 davon bestätigt hat, übernimmst du unter „Wie ich arbeiten soll“. Übernimm das Bestätigte und **lass das Original liegen**, statt es zu verschieben oder zu löschen. Sag dazu, dass die Datei im Arbeitsordner weiterhin gilt, wenn er in diesem Ordner arbeitet, und dass doppelte Regeln an zwei Orten auseinanderlaufen. Empfiehl, sie später aufzuräumen, aber mach es nicht selbst.
- **Der Text kam aus einer alten Projekt-Anweisung:** Übernimm die Inhalte, ohne die Quelldatei anzufassen.

### Das Briefing vervollständigen

Du arbeitest nur mit dem **Edit-Werkzeug**, nie mit einem Neuschrieb der Datei, und das **ohne weitere Rückfrage**:

1. **„Wer ich bin“:** Ersetze „Wird nach dem Interview ergänzt.“ oder ergänze bis zu drei Sätze in der Ich-Form, in seinen Worten: was ein normaler Arbeitstag enthält (fehlt dazu eine Antwort, leitest du es aus seinen wiederkehrenden Aufgaben ab) und wofür er Claude nutzen will. Nur, was er gesagt hat oder was schon im Briefing steht. Nichts ausschmücken.
2. **„Wie ich arbeiten soll“:** Ergänze Spiegelstriche. Je wiederkehrender Aufgabe eine Zeile, in welcher Ablage du dafür zuerst nachsiehst. Je Zeitfresser (wo er mit Suchen oder Wiederholen Zeit verliert) eine Zeile, was du ihm dort abnimmst. Die Antwort auf die Frage, was nie ins System darf, kommt als eigene Regel hinein: „Was nie in dieses System darf: …“, mit seinen Worten. Hat er dazu nichts gesagt, schreibst du: „Fremde personenbezogene Daten, Zugangsdaten und Zahlungsdaten kommen nie in dieses System.“ Doppelte Regeln lässt du weg.
3. **Hänge die beiden folgenden Abschnitte unten an.** `<PFAD>`, `<RESSOURCEN>` und `<ABLAGEN>` setzt du ein, `<MASTERSEITEN>` ebenso, etwa „Preise → `<PFAD>/<RESSOURCEN>/wissen/angebote/preise.md`“. Gibt es keine Masterseiten, lässt du diese Zeile weg. Hat Etappe 3 etwas geändert (Eingangskorb oder Wissensbereich unter anderem Namen, eine bestätigte Regel aus einer alten Datei), setzt du die echten Pfade und die bestätigte Regel ein.

```markdown
## Wo mein Wissen liegt

Mein Second Brain liegt unter `<PFAD>/<RESSOURCEN>/wissen/`, aufgeteilt in die Ablagen <ABLAGEN>. Diese Pfade gelten immer, egal welchen Ordner ich gerade geöffnet habe.

- Bei Arbeitsbeginn liest du die Landkarte `<PFAD>/<RESSOURCEN>/wissen/index.md` und die Startseite `<PFAD>/<RESSOURCEN>/wissen/start.md` mit.
- Vor jeder inhaltlichen Aufgabe (einen Text schreiben, etwas bauen, eine Frage beantworten) suchst du in der Landkarte und den Verzeichnissen der Ablagen nach passenden Seiten und liest sie, bevor du loslegst. Nutzt du eine Seite, nennst du sie.
- Neues Material kommt zuerst nach `<PFAD>/<RESSOURCEN>/raw/inbox/`. Sortiert wird später mit `/verarbeiten`, nie sofort. Eine Internetadresse, einen YouTube-Link, einen Text oder einen Gedanken gebe ich direkt beim Aufruf von `/verarbeiten` mit.
- Wenn ich sage „Nimm das in mein Second Brain auf" oder eindeutig dasselbe meine, behandelst du meine ausdrücklich genannten Fakten und Entscheidungen als neue Quelle. Zeig mir zuerst den Entwurf und warte auf mein Okay. Erst dann legst du ihn datiert im Eingangskorb ab und verarbeitest ihn.
- Nach jeder Änderung im Second Brain ziehst du das Verzeichnis der betroffenen Ablage nach: je Seite eine Zeile mit dem Verweis und einem Satz, was dort steht, in den Wörtern, mit denen ich danach fragen würde. An diesem Satz erkennst du später die richtige Seite. Dann verlinkst du die Seite mit verwandten Seiten, in beide Richtungen. Eine Seite, die in keinem Verzeichnis steht, wird nicht gefunden. Verweise setzt du nur auf Seiten, die es gibt.
- Entsteht in einer Arbeitssitzung dauerhaftes Wissen (ein Ablauf, eine Entscheidung, eine Vorlage), fragst du am Ende der Aufgabe einmal, ob es ins Second Brain soll. Bei Ja legst du es als Notiz mit der Quelle „aus der Sitzung vom JJJJ-MM-TT“ im Eingangskorb ab.
- Jede Sachaussage im Second Brain braucht einen Verweis auf die Datei, aus der sie stammt. Unsicheres markierst du mit `OFFENE FRAGE:`. Erfinden darfst du nichts.
- Auf einer Seite steht nur, was gerade gilt. Sagt eine jüngere Quelle eindeutig etwas anderes, ersetzt du den Satz und schreibst ins Logbuch `<PFAD>/<RESSOURCEN>/wissen/log.md` eine Zeile, unter die Kopfzeilen und über den bisher neuesten Eintrag: `- JJJJ-MM-TT [ERSETZT] Seite: alter Satz (alte Quelle), neu laut neuer Quelle`, mit dem Datum von heute. Es zählt das Datum, das in der Quelle selbst steht oder das ich nenne. Der Tag, an dem du sie abgelegt hast, zählt nicht, und ein Tag, ab dem oder bis zu dem etwas gilt, ist auch nicht ihr Datum. Hat nur die neue Quelle ein Datum, gilt sie. Hat die neue keins, ist der Fall unklar. Ist unklar, was gilt, bleibt der alte Satz stehen, und du schreibst `WIDERSPRUCH:` mit beiden Aussagen dazu. Entscheiden tue dann ich.
- Gilt ein neuer Wert erst ab einem späteren Tag, bleibt der heutige Satz stehen, und direkt darunter kommt die Zeile `Ab JJJJ-MM-TT: neuer Wert` mit Quelle. Steht auf der Masterseite noch kein heutiger Satz, etwa nur `OFFENE FRAGE: Bisher laut …`, schreibst du zuerst den bisherigen Wert als heutigen Satz hin, mit `(laut [[Pfad der alten Seite]], dort bis JJJJ-MM-TT)` und dem Datum von heute. Ersetzt wird erst, wenn dieser Tag da ist. Bis dahin steht der bisherige Wert immer auf der Masterseite.
- Für diese Themen gibt es genau eine Seite mit dem gültigen Stand: <MASTERSEITEN>. Überall sonst nennst du nur die Seite und schreibst den Wert nicht ab, auch nicht im Briefing und im Gedächtnis.
- Steht im Kopf einer Seite `gepflegt_von: {{VORNAME}}`, habe ich sie selbst geschrieben. Du formulierst sie nicht um. Neues kommt ans Ende unter „Hinweise für {{VORNAME}}“. Sage ich „Diese Seite pflege ich selbst“, trägst du die Zeile ein.
- Neue Ordner und Dateien im Second Brain benennst du klein, ohne Leerzeichen, ohne Umlaute und ohne ß. Der ausgeschriebene Name steht in der ersten Zeile.
- Zeitkritische Angaben (Preise, Tool-Versionen, Marktzahlen) bekommen inline einen Stand-Marker `(Stand: JJJJ-MM, Quelle)`. Ohne ihn ist nicht erkennbar, wann eine Aussage veraltet. Hat die Quelle kein Datum, schreibst du `(Stand: unbekannt, Quelle)`.
- Wenn ich eine Frage stelle, prüfst du zuerst Landkarte und Startseite und öffnest dann nur die passenden Wissensseiten. Antworte mit Quellen. Gibt das Second Brain die Antwort nicht her, sag das offen statt zu raten.
- Dein Gedächtnis (Auto-Memory) liegt in `<PFAD>/<RESSOURCEN>/memory/`. Das Gedächtnis sammelt, das Second Brain behält: Auf Dauer bleibt im Gedächtnis nur, wie wir zusammenarbeiten (Vorlieben, Korrekturen). Sachwissen (Abläufe, Fachwissen, Vorlagen, Stil, Entscheidungen) überträgst du beim nächsten `/verarbeiten` als Wissensseite ins Second Brain, im Gedächtnis bleibt nur ein Verweis darauf. Zeigt ein Eintrag im Gedächtnis auf eine Wissensseite, liest du diese Seite.
- Am Ende des Arbeitstags starte ich `/feierabend`. Er legt fertige Stücke ab, fragt, was ins Second Brain gehört, und macht ein Backup.
- Etwa einmal im Monat läuft `/pruefung`, der Second Brain und Gedächtnis zusammen prüft. Hat `<PFAD>/<RESSOURCEN>/memory/MEMORY.md` bei Arbeitsbeginn mehr als 140 Zeilen oder mehr als 17.900 Bytes (70 Prozent der Ladegrenze), sagst du es mir von selbst und schlägst `/pruefung` vor.

## Ausgaben und Ablage

- Alles, was du für mich baust (ein Text als Datei, eine Grafik, eine Präsentation, eine Checkliste), bekommt eine eigene Mappe `<PFAD>/<RESSOURCEN>/claude-output/JJJJ-MM-TT_art_thema/`. Darin liegen die fertigen Dateien.
- Steckt im Stück ein Bild oder Logo von woanders, kopierst du es in den Unterordner `verwendet/` dieser Mappe und verweist in der fertigen Datei auf diese Kopie. So bleibt die Mappe vollständig, auch wenn sich das Original später ändert. Originale veränderst, verschiebst und löschst du nie, außer ich sage es ausdrücklich.
- Am Ende nennst du mir den vollen Pfad der Mappe.
```

**Nach dem Ergänzen** zeigst du ihm den Pfad der Datei sowie die Abschnitte „Wer ich bin“ und „Wie ich arbeiten soll“ und sagst in zwei Sätzen: Das Briefing ist aus seinen Antworten entstanden. Was nicht stimmt, ändert er jederzeit selbst, mit einem Satz wie „Ändere in meinem Briefing …“, oder er ruft `/interview` auf.

### Danach: Das Gedächtnis ins Second Brain legen

Claude Code merkt sich nebenbei selbst Dinge über die Zusammenarbeit: Vorlieben, Korrekturen, wie er arbeitet. Das ist das Auto-Memory. Ab Werk liegt es versteckt unter `~/.claude/projects/`. Du legst es jetzt in sein Second Brain, damit er es sieht, es mit dem Ordner umzieht und `/verarbeiten` das Sachwissen daraus ins Second Brain übertragen kann. **Dafür gibt es keine Rückfrage**, das ist fester Teil des Setups. Sag nur in einem Satz an, was du tust.

1. Leg `<PFAD>/<RESSOURCEN>/memory/` an. Der Ordner liegt neben `wissen/` und nicht darin: Das Second Brain hält Sachwissen mit Quelle, das Gedächtnis hält Notizen zur Zusammenarbeit. `/verarbeiten` überträgt Sachwissen aus dem Gedächtnis ins Second Brain und lässt dort einen Verweis stehen, `/pruefung` meldet, was noch nicht übertragen ist.
2. Lies `~/.claude/settings.json` (voller Pfad aus Etappe 0). Existiert sie nicht, leg sie mit diesem Inhalt an:

   ```json
   {
     "autoMemoryDirectory": "<PFAD>/<RESSOURCEN>/memory"
   }
   ```

   Existiert sie, liest du sie vorher einmal ganz, damit du den alten Stand zum Wiederherstellen hast. Dann fügst du mit dem Edit-Werkzeug den Schlüssel als erste Zeile direkt nach der öffnenden Klammer ein, mit Komma am Ende, wenn weitere Schlüssel folgen. Steht in der Datei nur `{}`, ohne Komma. Steht alles in einer Zeile, etwa `{"permissions":…}`, setzt du den Schlüssel direkt hinter die öffnende Klammer: `{"autoMemoryDirectory": "…", "permissions":…}`. Sonst fasst du nichts an. Steht dort schon ein `autoMemoryDirectory`, änderst du es nicht, sondern fragst mit AskUserQuestion, ob es umziehen soll. Windows-Pfade schreibst du mit Schrägstrichen. Validiere die Datei danach, wie unter „JSON prüfen“ in Etappe 0 beschrieben. Bei einem echten JSON-Fehler stellst du den vorherigen Stand wieder her. Wird der Schreibzugriff geblockt, gilt derselbe Weg wie in Etappe 2: zuerst der Moduswechsel. **Scheitert auch der zweite Versuch**, bleibt das Gedächtnis vorerst am alten Ort. Du sagst das, lässt den Ordner `memory/` stehen, schreibst in die Übergabe „Das Gedächtnis liegt noch unter `~/.claude/projects/`, Umzug offen“, und die Gedächtnis-Kontrolle in Etappe 6 entfällt. Die Gedächtnis-Zeile im gerade gespeicherten Briefing passt du mit dem Edit-Werkzeug an: „Dein Gedächtnis liegt noch unter `~/.claude/projects/`, Umzug offen.“
3. **Vorhandene Erinnerungen mitnehmen.** Schau mit `ls -d ~/.claude/projects/*/memory/` nach (voller Pfad des Benutzerordners). Meldet die Shell „no matches found“ oder „No such file or directory“, gibt es noch keinen solchen Ordner. Der passende Ordner heißt wie PFAD, nur ist jedes Zeichen, das kein Buchstabe und keine Ziffer ist (Schrägstrich, Doppelpunkt, Punkt, Leerzeichen), ein Bindestrich: aus `/Users/anna/KI-System` wird `-Users-anna-KI-System`, aus `C:/Users/anna/KI-System` wird `C--Users-anna-KI-System`. Umlaute und ß zählen dabei nicht als Buchstaben, auch sie werden zum Bindestrich. Liegt der Arbeitsordner in einem Git-Repository, heißt der Ordner nach dessen Wurzel. Im Zweifel nimmst du den Ordner mit dem jüngsten Änderungsdatum. Ist der Pfad sehr lang, kürzt Claude Code den Ordnernamen und hängt eine kurze Kennung an, etwa `-KI-Arbeitsplat-ksi9x4`. Dann nimmst du den Ordner, der so beginnt. Gibt es Dateien, kopierst du sie in den neuen Ordner, ohne die Originale anzufassen, und sagst, wie viele es waren. Diese laufende Sitzung hat den Ordner vermutlich schon angelegt und sich vielleicht etwas gemerkt, auch das nimmst du mit. Gibt es keine Dateien, ist das auf einem frischen Rechner der Normalfall.
4. Sag dazu: Die Einstellung greift erst in der nächsten Unterhaltung, also nach dem Neustart in Etappe 6. Ab dann gilt dasselbe Gedächtnis in jedem Ordner, genau wie das Briefing.

### Danach: Einen heiklen Ordner sperren, wenn es einen gibt

Der Satz „Was nie in dieses System darf“ im Briefing ist eine Bitte an Claude. Fest gesperrt wird ein Ordner erst über die Einstellungen. **Das machst du nur, wenn er in Frage 5 (oder schon im Vorgespräch) einen Ordner oder eine Datei genannt hat, die auf diesem Rechner liegt.** Sonst überspringst du den Abschnitt ohne ein Wort.

1. Frag nach dem genauen Pfad, wenn er fehlt, und prüf nur mit `ls -d "<voller Pfad>"`, dass es ihn gibt. Hineinsehen darfst du nicht, auch nicht mit `ls` ohne `-d`.
2. Frag mit AskUserQuestion: „Soll ich `<voller Pfad>` für Claude sperren?“, Optionen „Ja, sperren (Empfohlen)“ und „Nein“. Liegt er im Arbeitsordner, sagst du dazu, dass du ihn auch vom Backup ausnimmst, damit er nicht in die Cloud wandert, und dass er dann selbst für eine Sicherung sorgt. Außerhalb des Arbeitsordners liegt er besser. Verschieben tut er ihn selbst.
3. Bei Ja ergänzt du in derselben `settings.json` wie beim Gedächtnis zwei Regeln, eine für das Lesen und eine für das Ändern:

   ```json
   "permissions": {
     "deny": [
       "Read(//Users/anna/Dokumente/Steuer/**)",
       "Edit(//Users/anna/Dokumente/Steuer/**)"
     ]
   }
   ```

   Die zwei Schrägstriche am Anfang gehören so, sie stehen für einen vollen Pfad. Auf Windows wird aus `C:/Users/anna/Steuer` der Eintrag `//c/Users/anna/Steuer/**`. Bei einer einzelnen Datei entfällt `/**`. Gibt es `permissions` oder `deny` schon, ergänzt du nur die zwei Zeilen und lässt alles andere stehen. Danach prüfst du die Datei wie beim Gedächtnis. Wird der Schreibzugriff geblockt, gilt derselbe Weg wie in Etappe 2.
4. Liegt der Ordner oder die Datei im Arbeitsordner, schreibst du den vollen Pfad als eigene Zeile in `<HOME>/.claude/backup-ausnahmen.txt`, ohne Anführungszeichen, auf Windows in der Form `C:/Users/anna/…`. Das Backup-Skript aus Etappe 5 lässt alles aus, was dort steht. Ohne diese Zeile landet der gesperrte Ordner trotz Sperre in der Cloud, denn das Backup ist ein eigenes Programm.
5. Sag dazu in zwei Sätzen, was die Sperre leistet: Claude öffnet und ändert dort mit seinen eigenen Werkzeugen nichts mehr, ab der nächsten Unterhaltung. Ein Programm, das Claude startet und das selbst Dateien öffnet, hält sie nicht auf, deshalb liegen heikle Unterlagen am besten ganz außerhalb des Arbeitsordners.

---

## Etappe 5: Die Befehle für den Alltag anlegen

Jetzt kommen vier Befehle: `/interview`, `/verarbeiten`, `/pruefung` und `/feierabend`, dazu ein kleines Backup-Skript und auf dem Mac ein Prüfskript.

Die Befehle kommen in den persönlichen Ordner, nach `~/.claude/commands/`. Damit stehen sie in jedem Projekt zur Verfügung. Gilt der Ausweichweg aus Etappe 2, kommen sie nach `.claude/commands/` im Arbeitsordner.

**Existiert `~/.claude/commands/` noch nicht, entsteht der Ordner mit der ersten Datei.** Schreib dabei den vollen Pfad aus Etappe 0 aus, nie `~`. Wenn alle vier Dateien geschrieben sind, prüf mit `ls` am vollen Pfad, dass sie wirklich dort liegen, und schau mit `ls` im Arbeitsordner nach, ob dort versehentlich ein Ordner namens `~` entstanden ist. Gibt es ihn, sag das, verschieb die Dateien an den richtigen Ort und lösch den leeren Ordner erst nach seinem Okay.

**Setze in allen Dateien `<PFAD>`, `<RESSOURCEN>`, `<ARCHIV>` und `<HOME>` (aus Etappe 0) durch die echten Werte ein.** Wenn eine der Dateien schon existiert: nicht überschreiben, den Unterschied zeigen und fragen. Zur Wahl stehen zwei Wege. Erstens ersetzen: Dann legst du den alten Text vorher als `interview-alt.txt`, `verarbeiten-alt.txt`, `pruefung-alt.txt` oder `feierabend-alt.txt` in den Archiv-Ordner aus Etappe 0, nie nach `commands/`, sonst entsteht daraus ein zweiter Befehl. Zweitens behalten: Dann bekommt der neue Befehl einen anderen Namen, und genau diesen Namen setzt du im Briefing, in Etappe 6 und in den Kontrollen ein.

`interview.md`:

```markdown
---
description: Interviewt dich zu dem, was Claude über dich noch nicht weiß, und ergänzt die CLAUDE.md. Jederzeit zum Nachschärfen
---

# /interview: Die CLAUDE.md nachschärfen

Lies zuerst `<HOME>/.claude/CLAUDE.md`, die Landkarte `<PFAD>/<RESSOURCEN>/wissen/index.md`, die Startseite `<PFAD>/<RESSOURCEN>/wissen/start.md` und das Gedächtnis `<PFAD>/<RESSOURCEN>/memory/MEMORY.md`. Stell mir danach höchstens fünf Fragen zu dem, was dort noch fehlt, in einer einzigen nummerierten Nachricht. Es ist eine normale Nachricht, ich darf die Antworten diktieren. Frag nichts, was schon drinsteht. Hat das Briefing nichts Offenes mehr, sag das und stopp.

Wenn ich geantwortet habe: Ergänze `<HOME>/.claude/CLAUDE.md` mit dem Edit-Werkzeug, ohne etwas zu überschreiben oder zu löschen, und zeig mir kurz, was neu dazugekommen ist. Doppelte Regeln lässt du weg. Sachwissen aus meinen Antworten (Abläufe, Fakten, Vorlagen) gehört nicht ins Briefing: Das legst du nach meinem Okay als Notiz in `<PFAD>/<RESSOURCEN>/raw/inbox/` ab.
```

`verarbeiten.md`:

```markdown
---
description: Überträgt Sachwissen aus dem Gedächtnis und räumt den Eingangskorb ins Second Brain. Etwa einmal pro Woche
---

# /verarbeiten: Gedächtnis und Eingangskorb ins Second Brain räumen

Überträgt Sachwissen aus dem Gedächtnis `<PFAD>/<RESSOURCEN>/memory/` und nimmt neues Material aus `<PFAD>/<RESSOURCEN>/raw/inbox/` ins Wissen auf. Etwa einmal pro Woche aufrufen.

Aufruf: `/verarbeiten` allein, oder `/verarbeiten` mit einer Internetadresse, einem YouTube-Link, einem eingefügten Text oder einem Gedanken dahinter.

Für Quellen, ersetzte und widersprüchliche Aussagen, Stand-Marker, Masterseiten, geschützte Seiten und Dateinamen gelten die Regeln im Briefing, Abschnitt „Wo mein Wissen liegt“.

## Ablauf

0. **Wenn beim Aufruf etwas mitgeschickt wurde**, also eine Internetadresse, ein YouTube-Link, ein Text oder ein Gedanke: Leg daraus zuerst eine Datei im Eingangskorb an, bevor du weitermachst.
   - **Bei einer Internetadresse:** Ruf die Seite ab und speichere den lesbaren Text (ohne Navigation und Werbung) als `<PFAD>/<RESSOURCEN>/raw/inbox/JJJJ-MM-TT-kurzer-titel.md`. Ganz oben in die Datei kommen die Adresse und das Abrufdatum, das ist später der Quellverweis. Kannst du die Seite nicht abrufen, sag das offen und bitte darum, den Text einzufügen. Erfinde nie einen Inhalt, den du nicht gelesen hast.
   - **Bei einem YouTube-Link:** Die Seite liefert oft nur Titel und Beschreibung. Bekommst du den gesprochenen Text nicht, sag das und bitte mich, ihn einzufügen: unter dem Video die Beschreibung aufklappen, „Transkript anzeigen“ wählen, alles markieren und kopieren. Aus Titel und Beschreibung allein machst du keine Wissensseite. Titel, Adresse und Datum kommen oben in die Datei.
   - **Bei eingefügtem Text:** dasselbe, nur ohne Abruf. Frag nach, woher der Text stammt, wenn es nicht dabeisteht. Ohne Herkunft gibt es später keinen Quellverweis. Ist es erkennbar mein eigener Gedanke, fragst du nicht und schreibst als Herkunft „eigener Gedanke vom JJJJ-MM-TT“.
   - Sag, welche Datei du angelegt hast, und mach dann bei Schritt 1 weiter.
   **Wenn der Auftrag stattdessen lautet „Nimm das in mein Second Brain auf" oder eindeutig dasselbe meint:** Fasse nur die ausdrücklich genannten Fakten und Entscheidungen aus der aktuellen Unterhaltung als Entwurf zusammen. Zeig ihn und warte auf ein Okay. Erst danach speicherst du ihn als `<PFAD>/<RESSOURCEN>/raw/inbox/JJJJ-MM-TT-notiz.md` und machst bei Schritt 1 weiter.
1. **Gedächtnis durchsehen, vor dem Eingangskorb.** Gibt es `<PFAD>/<RESSOURCEN>/memory/MEMORY.md` noch nicht oder ist `memory/` leer, gibt es nichts zu übertragen, und du machst mit Schritt 2 weiter. Sonst liest du `MEMORY.md` und jede Datei in `memory/`, die noch kein Verweis ist. Sortier jeden Eintrag:
   - **Zusammenarbeit** (Vorlieben, Korrekturen, wie du mit mir arbeiten sollst): bleibt im Gedächtnis.
   - **Sachwissen** (Abläufe, Fachwissen, Vorlagen, Stil, Entscheidungen): Merk es dir für den Übertrag. Geschrieben wird erst, wenn Schritt 2 die Liste genannt hat. Dann legst du je Eintrag eine Quelldatei `<PFAD>/<RESSOURCEN>/raw/inbox/JJJJ-MM-TT-gedaechtnis-thema.md` an, erste Zeile `Quelle: aus dem Gedächtnis, Eintrag memory/DATEINAME, übertragen am JJJJ-MM-TT`, darunter der Inhalt. Gibt es im Eingangskorb oder in `raw/` schon eine Datei mit derselben Quellzeile (`Eintrag memory/DATEINAME`), egal mit welchem Datum, nimmst du diese wieder und fragst nicht.
2. Lies jede Datei im Eingangskorb und nenn mir zuerst, welche du gefunden hast, getrennt nach „aus dem Gedächtnis“ und „neu“. Ist der Eingangskorb leer, hast du in Schritt 1 nichts zum Übertragen vorgemerkt und wurde nichts mitgeschickt, sag „Nichts zu verarbeiten“ und stopp. Sind es zusammen mehr als zehn, nimmst du nur die zehn ältesten und sagst, wie viele für den nächsten Aufruf übrig bleiben.
3. Entscheide je Datei, ob eine bestehende Wissensseite erweitert wird oder eine neue entsteht. Prüf vorher im Verzeichnis der Ablage, ob es die Seite schon gibt. Passt eine Datei in keine Ablage, sag das und frag, statt eine neue Ablage zu erfinden.
4. Schreib die Aussagen nach den Regeln aus dem Briefing in die Seiten. Gibt es für ein Thema eine Masterseite, kommt der Wert nur dorthin. Steht er noch auf einer anderen Seite, ersetzt du ihn dort durch einen Verweis auf die Masterseite, aber erst, wenn der heute gültige Wert auf der Masterseite steht. Zieht ein Wert nur um, ohne sich zu ändern, braucht er keine Zeile im Logbuch. Lies jede Seite ganz, bevor du sie änderst, damit du sie bei einem Nein Wort für Wort zurücksetzen kannst. Beantwortet die Quelle eine `OFFENE FRAGE:` oder einen `WIDERSPRUCH:`, ersetzt du die Markierung durch die Antwort.
5. **Vernetzen.** Verweise in doppelten eckigen Klammern, immer als Pfad ab `<PFAD>/` ohne `.md`, etwa `[[<RESSOURCEN>/wissen/ablage/seitenname]]`. Ein Verweis stimmt, wenn `ls "<PFAD>/<Verweis>.md"` die Datei findet, gemessen am Teil vor einem `|`. Jede neue oder ergänzte Seite verweist auf das Verzeichnis ihrer Ablage, auf ihre Quelldatei an ihrem endgültigen Ort, etwa `[[<RESSOURCEN>/raw/JJJJ-MM-TT-notiz]]`, und unter „Verwandt:“ auf verwandte Seiten, auch in anderen Ablagen. Auf jeder verwandten Seite ergänzt du den Rückverweis. Verweise nur auf Dateien, die es gibt, prüf jede mit `ls` (Quellverweise erst nach dem Verschieben in Schritt 7): Ein Verweis ins Leere legt in Obsidian beim Anklicken eine leere Datei an. Endet eine Quelldatei nicht auf `.md`, etwa `.txt` oder `.pdf`, schreibst du den Verweis mit Endung, etwa `[[<RESSOURCEN>/raw/Fragebogen.pdf]]`, und prüfst ihn mit `ls "<PFAD>/<Verweis>"`.
6. Zieh die Verzeichnisse der betroffenen Ablagen (je Seite ein Verweis und ein Satz, was dort steht), die `start.md` und bei jedem ersetzten Satz das Logbuch `log.md` nach.
7. Zeig mir die Änderungen und warte auf mein Okay. Ersetzte Sätze nennst du einzeln: alt, neu, Quelle. Sage ich Nein, auch nur zu einem Teil, nimmst du alle Änderungen aus diesem Durchgang an Seiten, Verzeichnissen, `start.md` und Logbuch zurück, Wort für Wort auf den Stand davor. Seiten, die erst in diesem Durchgang entstanden sind, entfernst du dabei ohne weitere Rückfrage. Die Dateien bleiben im Eingangskorb. Dann fragst du, was anders werden soll, und zeigst mir die neue Fassung. Will ich eine Datei gar nicht aufnehmen, fragst du, ob sie im Eingangskorb bleiben oder gelöscht werden soll. Nach dem Okay verschiebst du die verarbeiteten Dateien von `inbox/` eine Ebene höher nach `raw/`. Bei jedem übertragenen Gedächtnis-Eintrag ersetzt du den Inhalt der Datei in `memory/` durch einen Satz wie `Steht jetzt im Second Brain: [[<RESSOURCEN>/wissen/ablage/seitenname]] (übertragen am JJJJ-MM-TT).` (Kopfzeilen bleiben) und änderst seine Zeile in `memory/MEMORY.md` so, dass sie die Gedächtnis-Datei behält und auf die Wissensseite zeigt, mit vollem Pfad ab der Festplatte, etwa `- [Angebotsablauf](DATEINAME): steht im Second Brain, <PFAD>/<RESSOURCEN>/wissen/ablage/angebotsablauf.md`. So steht das Wissen genau einmal, und das Gedächtnis, das bei jedem Start geladen wird, zeigt den Weg dorthin. Zum Schluss prüfst du jeden neuen Verweis, auch die Quellverweise, mit `ls "<PFAD>/<Verweis>.md"`.
8. Fasse zum Schluss zusammen: was aus dem Gedächtnis übertragen wurde, was neu ist, was erweitert und was ersetzt wurde.
```

`pruefung.md`:

```markdown
---
description: Monatscheck für Second Brain, Gedächtnis und Backup. Misst, findet Lücken, Dubletten und Verwaistes, überträgt Sachwissen und räumt auf, aber nur nach Okay
---

# /pruefung: Second Brain und Gedächtnis prüfen

Ein Befehl für alles, etwa einmal im Monat. Teil A prüft das Second Brain, Teil B das Gedächtnis in `<PFAD>/<RESSOURCEN>/memory/`, Teil C das Backup. Claude lädt bei jedem Start die Datei `MEMORY.md`, aber nur bis 200 Zeilen oder 25.600 Bytes. Was darüber liegt, fehlt still.

Grundregeln: Erst messen, dann urteilen. Nichts löschen: Was wegsoll, wandert nach `<PFAD>/<ARCHIV>/gedaechtnis-archiv/`. Vor jeder Änderung eine Sicherung. Nichts ändern ohne mein Okay. Läuft der Befehl als geplante Aufgabe, gilt dasselbe: Du berichtest, stellst die eine Frage und wartest, bis ich antworte. Konntest du einen Punkt nicht prüfen (Skript fehlt, Zugriff abgelehnt, Ordner nicht da), steht das als eigener Punkt im Bericht. Schreib nie „in Ordnung“ über etwas, das du nicht geprüft hast.

## Teil A: Second Brain

1. **Messen:** PRUEF-AUFRUF Gesucht sind: Verweise ins Leere, Ablagen ohne `index.md`, Seiten, die im Verzeichnis fehlen oder dort keinen erklärenden Satz haben, Seiten, auf die keine andere verweist, Namen mit Großbuchstaben, Leerzeichen oder Umlauten (was in `wissen/alte-namen.txt` steht, bleibt und wird nicht gemeldet), Seiten ohne Quelle, offene `WIDERSPRUCH:`- und `OFFENE FRAGE:`-Markierungen, Stand-Marker älter als ein halbes Jahr, Zeilen `Ab JJJJ-MM-TT:`, deren Tag erreicht ist (dann wird der neue Wert zum gültigen Satz und der alte kommt ins Logbuch), und Unverarbeitetes im Eingangskorb. Landkarte, Verzeichnisse, `start.md`, `log.md` und `testfragen.md` brauchen keine Quelle.
2. **Inhalt lesen:** Stimmt die Landkarte mit den Ablagen überein? Fehlen Rückverweise? Tragen zeitkritische Angaben keinen Stand-Marker? Gibt es zwei Seiten zum selben Thema? Steht ein Wert, für den das Briefing eine Masterseite nennt, auch woanders? Dann schlägst du dort einen Verweis vor.
3. Sind Ablagen dabei, die seit dem Anlegen leer geblieben sind, oder solche, die überquellen? Schlag in dem Fall vor, sie zusammenzulegen oder zu teilen.
4. Liegen in `<PFAD>/<RESSOURCEN>/claude-output/` lose Dateien außerhalb einer Mappe (versteckte Dateien wie `.gitkeep` zählen nicht)?
5. **Wird die richtige Seite gefunden?** In `<PFAD>/<RESSOURCEN>/wissen/testfragen.md` stehen fünf Fragen in meinen eigenen Worten, je mit der Seite, die sie beantwortet. Gibt es die Datei noch nicht, schlägst du ab fünf Wissensseiten fünf Fragen vor. Sie stehen als Punkt in der Befundliste und gelten mit „Vorschläge umsetzen“ als freigegeben, danach läuft der Test gleich. Bei weniger Seiten überspringst du den Punkt. Gibt es sie, gibst du einem Subagenten nur die Fragen, ohne die Seiten. Er liest nur Landkarte und Verzeichnisse und nennt je Frage eine Seite. Im Bericht steht, wie viele von fünf stimmen. Bei jeder falschen schlägst du einen besseren Satz im Verzeichnis vor, mit den Wörtern aus der Frage.

## Teil B: Gedächtnis

1. **Messen:** Gibt es `MEMORY.md` noch nicht, zählt sie als leer. Zeig als kleine Tabelle: Zeilen und Bytes von `MEMORY.md` mit Auslastung in Prozent gegen 200 Zeilen und 25.600 Bytes (der höhere Wert zählt), die Zahl der Einträge (`.md`-Dateien ohne `MEMORY.md`) und wie viele davon in den letzten 30 Tagen geändert wurden. Ab 70 Prozent ist Aufräumen nötig.
2. **Befunde sammeln:**
   - **Sachwissen, noch nicht übertragen:** Einträge mit Abläufen, Fachwissen, Vorlagen, Stil oder Entscheidungen.
   - **Dubletten:** zwei Einträge zum selben Thema. Vorschlag: zusammenführen, den anderen ins Archiv.
   - **Verwaistes:** eine Zeile in `MEMORY.md` ohne Datei, eine Datei ohne Zeile in `MEMORY.md`, ein `[[Verweis]]`, bei dem `ls "<PFAD>/<Verweis>.md"` nichts findet.
   - **Veraltet:** Einträge zu Erledigtem. Nur als Kandidat nennen, entscheiden tue ich.
   - **Datenschutz:** Einträge mit Passwörtern, Zugangsdaten, Gesundheitsdaten oder Klarnamen von Kunden. Nur melden, nie wörtlich zitieren.
   Eine Gedächtnis-Datei, die nur noch einen Verweis „Steht jetzt im Second Brain“ enthält, ist in Ordnung, solange ihre Zeile in `MEMORY.md` steht.

## Teil C: Backup

BACKUP-PROBE Melde es, wenn kein Backup da ist, wenn das neueste älter als sieben Tage ist oder wenn es sich nicht lesen lässt. Vorschlag ist dann `/feierabend`. Seiten, die sich seit dem Backup geändert haben, sind in Ordnung.

## Bericht und eine Frage

Zeig alle Befunde aus A, B und C als eine nummerierte Liste mit je einem Vorschlag. Dann genau ein AskUserQuestion-Aufruf mit höchstens drei Fragen:
1. Second Brain: „Vorschläge umsetzen (Empfohlen)“ · „Nur berichten“
2. Übertrag ins Second Brain: „Alle übertragen (Empfohlen)“ · „Keinen“
3. Gedächtnis aufräumen: „Alle Vorschläge umsetzen (Empfohlen)“ · „Nur Verwaistes“ · „Nichts ändern“
Ist eine Liste leer, fällt ihre Frage weg. Gibt es gar nichts, sag „Second Brain, Gedächtnis und Backup sind in Ordnung“ und hör auf.

## Umsetzen, was freigegeben ist

1. **Sicherung:** Kopier den ganzen Ordner `memory/` nach `<PFAD>/<ARCHIV>/gedaechtnis-sicherung-JJJJ-MM-TT/` und nenn den Pfad. Bei Änderungen am Second Brain sicherst du die betroffenen Seiten genauso nach `<PFAD>/<ARCHIV>/wissen-sicherung-JJJJ-MM-TT/`.
2. **Second Brain:** Setz die freigegebenen Vorschläge aus Teil A um. Seiten löschst du nie, verwaiste Seiten verlinkst du oder trägst sie ins Verzeichnis ein. Bekommt eine Datei einen neuen Namen, ziehst du alle Verweise auf sie nach. Lose Dateien in `claude-output/` legst du nach dem Abschnitt „Ausgaben und Ablage“ im Briefing ab.
3. **Übertrag:** Lies die Datei `<HOME>/.claude/commands/verarbeiten.md` (der Ort der Befehle, den das Setup angelegt hat), und arbeite dort den Gedächtnis-Schritt und alle folgenden Schritte für die freigegebenen Einträge ab. Mein Okay aus Frage 2 gilt als Okay vor dem Aufräumen. So entsteht jede Wissensseite mit Quelle, Vernetzung und Verzeichniseintrag, und im Gedächtnis bleibt der Verweis.
4. **Gedächtnis aufräumen:** Dubletten zusammenführen und den überzähligen Eintrag ins Archiv verschieben, Zeilen ohne Datei aus `MEMORY.md` streichen, Dateien ohne Zeile eintragen, tote Verweise korrigieren.
5. **Nachmessen und Gegenprobe:** neue Auslastung, jede Zeile in `MEMORY.md` zeigt auf eine vorhandene Datei, jede Datei steht in `MEMORY.md`. Fehlt etwas, spielst du die Sicherung zurück und sagst es.
6. **Bericht** in höchstens sechs Zeilen: Second Brain behoben, Testfragen gefunden, Backup lesbar, Gedächtnis vorher und nachher in Prozent, übertragen, zusammengeführt, archiviert, gemeldet.
```

**In `pruefung.md` ersetzt du zwei Stellen, je nach SYSTEM aus Etappe 0:**

| | Mac | Windows |
|---|---|---|
| `PRUEF-AUFRUF` | Ruf `xcode-select -p && python3 "<HOME>/.claude/scripts/wiki-pruefen-kunde.py" "<PFAD>" <RESSOURCEN> --backup "<HOME>/Claude-Backup"` auf. Das Skript ändert nichts. Bricht der Aufruf ab, fehlt auf dem Mac das Programm Python. Dann prüfst du die Punkte selbst und sagst das im Bericht. | Auf diesem Rechner prüfst du die Punkte selbst, mit `ls` und der Suche in den Dateien. |
| `BACKUP-PROBE` | Der letzte Block der Skriptausgabe zeigt, ob sich das neueste Backup öffnen lässt und ob die Wissensseiten darin mit den heutigen übereinstimmen. Lief das Skript nicht, prüfst du das neueste Zip in `<HOME>/Claude-Backup/` mit `unzip -tq`. | Prüf das neueste Zip in `<HOME>/Claude-Backup/` mit `/c/Windows/System32/tar.exe -tf` und schau, ob die Seiten aus `wissen/` darin stehen und nichts aus `<HOME>/.claude/backup-ausnahmen.txt`. |

Der Aufruf steht in der fertigen Datei in einfachen Backticks. Heißt der Wissensbereich oder der Eingangskorb laut Etappe 3 anders, hängst du `--wissen <Name>` und `--eingang <Pfad ab RESSOURCEN>` an.

**Hinweis (30.10.2026):** Für das Second Brain gibt es seit Lektion 3.8 der Akademie einen ausgebauten `/feierabend` mit SessionEnd-Hook (erfasst jede Sitzung) und Backup mit wählbarem Cloud-Ziel, als Paket im Ordner `feierabend/` dieser Vorlage (`EINRICHTEN.md`). Wer ihn einrichtet, nimmt statt der Fassung unten diesen Standard. Die Fassung unten bleibt für Setups ohne Second Brain-Struktur aus 3.1 oder ohne Python.

`feierabend.md`:

```markdown
---
description: Tagesabschluss. Legt fertige Stücke ab, fragt, was ins Second Brain gehört, misst das Gedächtnis und macht ein Backup
---

# /feierabend: Den Arbeitstag abschließen

Am Ende des Arbeitstags aufrufen, dauert rund fünf Minuten. Grundregeln: Du sendest nichts, du veröffentlichst nichts, du löschst nichts. Was du nicht sicher weißt, fragst du. Gesammelt wird in genau einem AskUserQuestion-Aufruf.

## 1. Was ist heute entstanden?

1. Geh diese Unterhaltung durch: Welche Stücke sind heute entstanden (Text als Datei, Grafik, Präsentation, Checkliste), und liegt jedes davon schon in einer Mappe unter `<PFAD>/<RESSOURCEN>/claude-output/`?
2. Schau mit `ls` in `<PFAD>/<RESSOURCEN>/claude-output/` nach losen Dateien außerhalb einer Mappe. Versteckte Dateien wie `.gitkeep` zählen nicht.
3. Zähl die Dateien in `<PFAD>/<RESSOURCEN>/raw/inbox/` (ohne `index.md`).

## 2. Eine Frage, alles auf einmal

Stell genau einen AskUserQuestion-Aufruf mit höchstens zwei Fragen. Eine Frage fällt weg, wenn ihre Liste leer ist.
1. **Ablegen?** (Mehrfachauswahl) je Stück ohne Mappe eine Option mit dem vorgeschlagenen Mappennamen `JJJJ-MM-TT_art_thema`. Was ich anhake, legst du ab.
2. **Ins Second Brain?** Prüf diese Sitzung auf dauerhaftes Wissen: ein Ablauf, eine Entscheidung, eine Vorlage, eine Regel zur Sache. Arbeitsstand und Termine zählen nicht. Frage: „Davon gehört ins Second Brain: [ein Satz je Punkt]. Übertragen?“, Optionen „Ja, in den Eingangskorb (Empfohlen)“ und „Nein“.

Gibt es in beiden nichts, sag „Heute ist nichts offen geblieben“ und mach mit Schritt 4 weiter.

## 3. Umsetzen

- Ablegen: genau nach dem Abschnitt „Ausgaben und Ablage“ im Briefing.
- Second Brain: je Punkt eine Notiz `<PFAD>/<RESSOURCEN>/raw/inbox/JJJJ-MM-TT-sitzung-thema.md`, erste Zeile `Quelle: aus der Sitzung vom JJJJ-MM-TT`, darunter nur, was ausdrücklich gesagt oder gebaut wurde. Sag dazu, dass es mit dem nächsten `/verarbeiten` ins Second Brain kommt.

## 4. Gedächtnis kurz messen

Zähl Zeilen und Bytes von `<PFAD>/<RESSOURCEN>/memory/MEMORY.md`. Gibt es die Datei noch nicht, zählt sie als leer. Liegt einer der Werte über 140 Zeilen oder 17.900 Bytes, empfiehl `/pruefung`. Sonst kein Wort dazu.

## 5. Backup

BACKUP-AUFRUF

Das Skript legt ein datiertes Zip von Arbeitsordner und Claude-Einstellungen im Ordner `Claude-Backup` im Benutzerordner ab und eine Kopie in der Cloud (BACKUP-WOLKE). Es behält jeweils die letzten 7. Videodateien und die Anmeldedaten von Claude bleiben draußen. Gibt es heute schon ein Backup, wird es ersetzt. Meldet das Skript einen Fehler, nenn ihn wörtlich und mach mit dem nächsten Schritt weiter. Fehlt das Skript, sag das in einem Satz.

## 6. Schlussmeldung

Höchstens fünf Zeilen:
- heute entstanden und abgelegt (mit vollem Pfad der Mappen)
- im Eingangskorb abgelegt, und wie viele Dateien dort jetzt auf `/verarbeiten` warten
- Gedächtnis, nur wenn es über der Grenze liegt
- Backup: die Zeile, die das Skript ausgibt
```

**In `feierabend.md` ersetzt du zwei Stellen, je nach SYSTEM aus Etappe 0:**

| | Mac | Windows |
|---|---|---|
| `BACKUP-AUFRUF` | `bash "<HOME>/.claude/scripts/ki-system-backup.sh" "<PFAD>"` | `powershell.exe -NoProfile -ExecutionPolicy Bypass -File "<HOME>/.claude/scripts/ki-system-backup.ps1" "<PFAD>"` |
| `BACKUP-WOLKE` | `iCloud Drive, Ordner Claude-Backup` | `OneDrive, Ordner Claude-Backup` |

Der Aufruf steht in der fertigen Datei in einfachen Backticks, mit eingesetztem HOME und PFAD.

**Das Backup-Skript** (kein Befehl, ein Skript): Schreib nur die Fassung für SYSTEM, nach `<HOME>/.claude/scripts/`. Existiert sie schon, gilt dasselbe wie bei den Befehlen. Das Skript übernimmst du Zeichen für Zeichen, seine Klammern, `$`-Variablen und Umleitungen sind Programmcode und keine Platzhalter.

**Mac:** `ki-system-backup.sh`

```bash
#!/bin/bash
# Backup: Arbeitsordner und Claude-Einstellungen als datiertes Zip.
# Eine Kopie bleibt auf dem Mac (~/Claude-Backup), eine liegt in iCloud Drive (Claude-Backup).
# Von beiden bleiben die letzten 7 Stände.
#   bash ki-system-backup.sh "/Users/name/Desktop/KI-System"
set -e
ARBEIT="$1"
if [ -z "$ARBEIT" ] || [ ! -d "$ARBEIT" ]; then echo "Aufruf: bash ki-system-backup.sh /pfad/zum/arbeitsordner"; exit 1; fi
LOKAL="${BACKUP_LOKAL:-$HOME/Claude-Backup}"
ICLOUD_BASIS="${BACKUP_ICLOUD:-$HOME/Library/Mobile Documents/com~apple~CloudDocs}"
BEHALTEN=7
NAME="claude-backup_$(date +%Y-%m-%d).zip"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

mkdir -p "$LOKAL"
cd "$(dirname "$ARBEIT")"
# Was in ~/.claude/backup-ausnahmen.txt steht (je Zeile ein voller Pfad), kommt nicht ins Zip.
AUSNAHMEN="${BACKUP_AUSNAHMEN:-$HOME/.claude/backup-ausnahmen.txt}"
WEG=()
if [ -f "$AUSNAHMEN" ]; then
  while IFS= read -r p || [ -n "$p" ]; do
    if [ -z "$p" ]; then continue; fi
    if [ ! -e "$p" ]; then echo "ACHTUNG: $p gibt es nicht mehr. Umbenannt? Dann backup-ausnahmen.txt und die Sperre anpassen."; continue; fi
    echt="$(find "$(basename "$ARBEIT")" -samefile "$p" 2>/dev/null | head -n 1 | sed 's/[][*?\\]/\\&/g')"
    if [ -n "$echt" ]; then WEG+=("$echt" "$echt/*"); fi
  done < "$AUSNAHMEN"
fi
zip -rqy "$TMP/$NAME" "$(basename "$ARBEIT")" \
  -x "*.DS_Store" "*.mp4" "*.MP4" "*.mov" "*.MOV" "*.mkv" "*/.obsidian/workspace*" "${WEG[@]}"
cd "$HOME"
[ -d .claude ] && zip -rqy "$TMP/$NAME" .claude -x ".claude/projects/*" ".claude/shell-snapshots/*" ".claude/statsig/*" ".claude/todos/*" ".claude/cache/*" ".claude/plugins/*" ".claude/debug/*" ".claude/.credentials.json"
cp "$TMP/$NAME" "$LOKAL/$NAME"

aufraeumen() { ls -1 "$1"/claude-backup_*.zip 2>/dev/null | sort -r | tail -n +$((BEHALTEN+1)) | while read -r alt; do mv "$alt" "$HOME/.Trash/" 2>/dev/null || true; done; }
aufraeumen "$LOKAL"

if [ -d "$ICLOUD_BASIS" ]; then
  mkdir -p "$ICLOUD_BASIS/Claude-Backup"
  cp "$TMP/$NAME" "$ICLOUD_BASIS/Claude-Backup/$NAME"
  aufraeumen "$ICLOUD_BASIS/Claude-Backup"
  ICLOUD="iCloud Drive/Claude-Backup"
else
  ICLOUD="iCloud Drive nicht gefunden, nur lokal gesichert"
fi
GROESSE=$(du -h "$LOKAL/$NAME" | cut -f1)
echo "Backup $NAME ($GROESSE): ~/Claude-Backup und $ICLOUD"
```

**Windows:** `ki-system-backup.ps1`. Es nutzt das `tar`, das in Windows 10 und 11 eingebaut ist, und braucht keine Installation. Der Text ist absichtlich ohne Umlaute, weil die Windows-PowerShell Skripte ohne Kennung als ANSI liest.

```powershell
# Backup: Arbeitsordner und Claude-Einstellungen als datiertes Zip (Windows).
# Eine Kopie bleibt unter Benutzerordner\Claude-Backup, eine liegt in OneDrive\Claude-Backup, falls OneDrive eingerichtet ist.
# Von beiden bleiben die letzten 7 Staende.
#   powershell.exe -NoProfile -ExecutionPolicy Bypass -File ki-system-backup.ps1 "C:/Users/name/KI-System"
param([string]$Arbeit)
$ErrorActionPreference = 'Stop'
if (-not $Arbeit -or -not (Test-Path -LiteralPath $Arbeit -PathType Container)) { 'Aufruf: powershell.exe -NoProfile -ExecutionPolicy Bypass -File ki-system-backup.ps1 C:/pfad/zum/arbeitsordner'; exit 1 }
$Arbeit = (Get-Item -LiteralPath $Arbeit).FullName.TrimEnd('\', '/')
$Lokal = Join-Path $env:USERPROFILE 'Claude-Backup'
$Behalten = 7
$Name = 'claude-backup_' + (Get-Date -Format 'yyyy-MM-dd') + '.zip'
$Tar = Join-Path $env:SystemRoot 'System32\tar.exe'
$Tmp = Join-Path $env:TEMP ('claude-backup-' + [guid]::NewGuid().ToString())
New-Item -ItemType Directory -Force -Path $Tmp | Out-Null
New-Item -ItemType Directory -Force -Path $Lokal | Out-Null
$Zip = Join-Path $Tmp $Name
$Weg = @('--exclude=*.mp4', '--exclude=*.MP4', '--exclude=*.mov', '--exclude=*.MOV', '--exclude=*.mkv', '--exclude=*/.obsidian/workspace*',
  '--exclude=.claude/projects', '--exclude=.claude/shell-snapshots', '--exclude=.claude/statsig', '--exclude=.claude/todos',
  '--exclude=.claude/cache', '--exclude=.claude/plugins', '--exclude=.claude/debug', '--exclude=.claude/.credentials.json')
# Was in .claude/backup-ausnahmen.txt steht (je Zeile ein voller Pfad), kommt nicht ins Zip.
$Ausnahmen = Join-Path $env:USERPROFILE '.claude/backup-ausnahmen.txt'
if (Test-Path -LiteralPath $Ausnahmen) {
  foreach ($p in (Get-Content -LiteralPath $Ausnahmen -Encoding UTF8)) {
    if (-not $p.Trim()) { continue }
    if (-not (Test-Path -LiteralPath $p.Trim())) { "ACHTUNG: $p gibt es nicht mehr. Umbenannt? Dann backup-ausnahmen.txt und die Sperre anpassen."; continue }
    $Voll = (Get-Item -LiteralPath $p.Trim() -Force).FullName.TrimEnd('\', '/')
    if ($Voll.StartsWith($Arbeit + '\', [System.StringComparison]::OrdinalIgnoreCase)) {
      $Weg += '--exclude=' + (Split-Path -Leaf $Arbeit) + $Voll.Substring($Arbeit.Length).Replace('\', '/')
    }
  }
}
$Teile = @('-C', (Split-Path -Parent $Arbeit), (Split-Path -Leaf $Arbeit))
if (Test-Path -LiteralPath (Join-Path $env:USERPROFILE '.claude')) { $Teile += @('-C', $env:USERPROFILE, '.claude') }
$ErrorActionPreference = 'Continue'
& $Tar -a -c -f $Zip @Weg @Teile 2>$null
$Code = $LASTEXITCODE
$ErrorActionPreference = 'Stop'
if (-not (Test-Path -LiteralPath $Zip)) { Remove-Item -Recurse -Force $Tmp; "Backup fehlgeschlagen: tar hat kein Zip erzeugt (Code $Code)"; exit 1 }

function Alte-Weg([string]$Ordner) {
  Get-ChildItem -LiteralPath $Ordner -Filter 'claude-backup_*.zip' | Sort-Object Name -Descending | Select-Object -Skip $Behalten | Remove-Item -Force
}
Copy-Item -LiteralPath $Zip -Destination (Join-Path $Lokal $Name) -Force
Alte-Weg $Lokal

$Wolke = 'OneDrive nicht gefunden, nur lokal gesichert'
$OneDrive = $env:OneDriveConsumer
if (-not $OneDrive) { $OneDrive = $env:OneDrive }
if ($OneDrive -and (Test-Path -LiteralPath $OneDrive)) {
  $Ziel = Join-Path $OneDrive 'Claude-Backup'
  New-Item -ItemType Directory -Force -Path $Ziel | Out-Null
  Copy-Item -LiteralPath $Zip -Destination (Join-Path $Ziel $Name) -Force
  Alte-Weg $Ziel
  $Wolke = 'OneDrive/Claude-Backup'
}
Remove-Item -Recurse -Force $Tmp
$Groesse = '{0:N1} MB' -f ((Get-Item -LiteralPath (Join-Path $Lokal $Name)).Length / 1MB)
$Hinweis = ''
if ($Code -ne 0) { $Hinweis = ', einzelne Dateien nicht gesichert' }
"Backup $Name ($Groesse$Hinweis): ~/Claude-Backup und $Wolke"
```

**Danach einmal von Hand ausführen**, mit dem Aufruf aus der Tabelle oben. Kommt die Zeile „Backup claude-backup_…“, stimmt es. Auf dem Mac heißt „iCloud Drive nicht gefunden“: In den Systemeinstellungen unter seinem Namen, dann iCloud, iCloud Drive einschalten. Auf Windows heißt „OneDrive nicht gefunden“: OneDrive ist nicht angemeldet. Dann sichert das Skript bis dahin nur in den Benutzerordner, und er meldet sich bei Gelegenheit in OneDrive an. Kommt „einzelne Dateien nicht gesichert“, war eine Datei gerade geöffnet. Das Zip ist trotzdem da.

**Das Prüfskript, nur auf dem Mac:** Schreib es als `wiki-pruefen-kunde.py` nach `<HOME>/.claude/scripts/`, Zeichen für Zeichen wie das Backup-Skript. Auf Windows entfällt es, dort prüft Claude bei `/pruefung` selbst.

```python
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
```

**Danach einmal von Hand ausführen**, mit dem Aufruf aus der Tabelle bei `/pruefung`. Steht am Ende „Technische Befunde: 0“ und im Block „Backup“ kein Fehler, stimmt es. Befunde behebst du gleich, wenn die Dateien aus diesem Setup stammen. Neue Masterseiten stehen unter „Seiten ohne Quelle“ und „Offene Markierungen“, das bleibt so bis zum ersten `/verarbeiten`. Findet das Skript Dinge in Seiten, die es vorher schon gab, änderst du nichts und sagst ihm, dass `/pruefung` sie im Alltag aufräumt. Gibt `xcode-select -p` einen Fehler aus, fehlt Python auf diesem Mac. Dann installierst du nichts, `/pruefung` läuft auch ohne das Skript.

**Lag in `~/.claude/commands/` schon ein eigener Abschlussbefehl** (etwa `/log`) und soll er laut Etappe 3 bleiben, häng seiner Datei mit dem Edit-Werkzeug ganz unten diesen Absatz an und lass alles andere stehen:

```markdown

## Zum Schluss: Gehört etwas ins Second Brain?

Prüf diese Sitzung auf dauerhaftes Wissen: ein Ablauf, eine Entscheidung, eine Vorlage, eine Regel zur Sache. Arbeitsstand, Termine und Aufgaben zählen nicht. Gibt es so etwas, stell genau eine Frage mit AskUserQuestion: „Davon gehört ins Second Brain: [ein Satz je Punkt]. Übertragen?“, Optionen „Ja, in den Eingangskorb (Empfohlen)“ und „Nein“. Bei Ja legst du je Punkt eine Notiz `<PFAD>/<RESSOURCEN>/raw/inbox/JJJJ-MM-TT-sitzung-thema.md` an, erste Zeile `Quelle: aus der Sitzung vom JJJJ-MM-TT`, darunter nur, was ausdrücklich gesagt oder gebaut wurde. Sag dazu, dass es mit dem nächsten `/verarbeiten` ins Second Brain kommt.
```

**Wenn die vier Befehlsdateien geschrieben sind, prüfe sie noch einmal, zusammen mit dem Briefing aus Etappe 4 und einem ergänzten Abschlussbefehl,** auf `<PFAD>`, `<RESSOURCEN>`, `<ARCHIV>`, `<PROJEKTE>`, `<BEREICHE>`, `<HOME>`, `<MASTERSEITEN>`, `BACKUP-AUFRUF`, `BACKUP-WOLKE`, `PRUEF-AUFRUF`, `BACKUP-PROBE`, auf jede andere spitze Klammer, auf `/.../` innerhalb von Pfaden und auf eckige Klammern. Jeder Treffer ist ein Platzhalter, den du sofort durch den echten Wert ersetzt. Gewollt und kein Platzhalter sind: Verweise in doppelten eckigen Klammern wie `[[…/wissen/ablage/seitenname]]`, `[ERSETZT]`, `<Verweis>` in den `ls`-Prüfbefehlen, `JJJJ-MM-TT`, `DATEINAME` (auch im Beispiel `[Angebotsablauf](DATEINAME)`), `JJJJ-MM-TT_art_thema` und `[ein Satz je Punkt]` in `feierabend.md` und im Zusatz für den Abschlussbefehl. Schreib dabei jeden Pfad voll aus, keine Abkürzungen oder Variablen, auch wenn er lang ist. **Prüfe dabei nur Zeilen, die du selbst geschrieben hast.** In wörtlich übernommenen Regeln stehen Auslassungspunkte manchmal absichtlich.

**Danach die Probe aufs Exempel:** Nimm jeden Ordnerpfad, der in diesen vier Dateien vorkommt, und prüf mit `ls`, ob er wirklich existiert. Ein Pfad, der ins Leere zeigt, ist ein Fehler, den du sofort korrigierst und meldest. Das ist die einzige Kontrolle, die einen falsch geschriebenen Ordnernamen noch vor dem Neustart findet. Ausgenommen sind Ordner, die ein Befehl erst bei seinem eigenen Lauf anlegt (etwa Sicherung, Archiv und `testfragen.md` in `/pruefung`, `Claude-Backup` im Benutzerordner und in der Cloud aus dem Backup-Skript), und Beispielpfade wie `wissen/ablage/`. Die prüfst du nicht und legst sie auch nicht vorab an. Prüf dabei auch jede Ablage aus Etappe 3 einzeln mit `ls`, denn im Briefing stehen die Ablagen nur als Namen, und genau dort entstehen Tippfehler.

---

## Etappe 6: Abschluss

Wenn alles steht:

1. Zeig eine kurze Übersicht: welche Ordner und Dateien jetzt existieren, was davon neu ist, und welche Dateien außerhalb des Arbeitsordners liegen (im Normalfall `~/.claude/CLAUDE.md`, die vier Befehle in `~/.claude/commands/`, das Backup-Skript und auf dem Mac das Prüfskript in `~/.claude/scripts/` und `~/.claude/settings.json` mit dem Ort des Gedächtnisses und einer Sperre, falls er eine wollte). Der Gedächtnis-Ordner `memory/` und der Ausgabe-Ordner `claude-output/` gehören mit in die Liste. Den Modus lässt er noch so, wie er ist, bis Schritt 7. **Prüf vorher mit `ls`**, dass `<PFAD>/<RESSOURCEN>/wissen/index.md`, `<PFAD>/<RESSOURCEN>/wissen/start.md`, `<PFAD>/<RESSOURCEN>/wissen/log.md` und in jeder Ablage eine `index.md` liegen, und nenn sie in der Übersicht. Fehlt eine, legst du sie nach den Regeln aus Etappe 3 an und meldest es. Sag dazu in einem Satz, dass es Verzeichnisse nur im Second Brain gibt und Eingangskorb, Projekte, Bereiche und Archiv bewusst keins haben.
2. Wenn eine alte Briefing-Datei im Spiel war: sag ausdrücklich, wo sie weiterhin liegt und was daraus übernommen wurde. Sonst entfällt dieser Punkt.
3. Erklär in drei Sätzen, wofür der Eingangskorb da ist: alles Neue landet erst dort, sortiert wird später, das hält das Second Brain sauber.
4. Erklär den einfachen Alltag: Fragen stellt er in normaler Sprache. Sachwissen kommt nur auf seinen ausdrücklichen Wunsch mit „Nimm das in mein Second Brain auf" hinein. `/verarbeiten` räumt den Eingangskorb auf und nimmt auch einen Link oder einen Gedanken direkt an. Ändert sich etwas, steht auf der Seite der neue Stand und der alte im Logbuch. `/feierabend` schließt jeden Arbeitstag ab: Er legt fertige Stücke ab, fragt einmal nach dem Second Brain und macht ein Backup. `/pruefung` kontrolliert einmal im Monat Second Brain, Gedächtnis und Backup zusammen und räumt nach seinem Okay auf. Das eingebaute Auto-Memory sammelt im Hintergrund und schreibt in den Ordner `memory/` neben dem Second Brain. Das Gedächtnis sammelt, das Second Brain behält: `/verarbeiten` überträgt das Sachwissen daraus ins Second Brain, im Gedächtnis bleibt nur die Zusammenarbeit. Dort kann er jederzeit nachlesen, was Claude sich gemerkt hat, und Falsches einfach löschen. Ist der Umzug in Etappe 4 gescheitert, sagst du stattdessen, dass es noch unter `~/.claude/projects/` liegt und der Umzug offen ist.
5. Sag den Satz, auf den es ankommt: Dieses Wissen liegt jetzt auf seiner eigenen Festplatte. Es hängt an keinem Konto und an keinem Anbieter. Wenn er das Konto wechselt, wandert der Ordner einfach mit.
6. **Kopier vorher noch einmal das Gedächtnis.** Was du dir seit Etappe 4 gemerkt hast, liegt noch am alten Ort. Such dafür jetzt noch einmal mit `ls -d ~/.claude/projects/*/memory/` nach dem passenden Ordner (Regel aus Etappe 4), denn diese Sitzung kann ihn erst nach Etappe 4 angelegt haben. Kopier alles daraus in `<PFAD>/<RESSOURCEN>/memory/`. Gleichnamige Dateien überschreibst du dabei, vor allem den Index `MEMORY.md`: Der neue Ordner enthält bis zum Neustart nur deine Kopien aus Etappe 4, die Fassung am alten Ort ist immer die aktuellere. Einzige Ausnahme: Hat in Etappe 4 ein schon vorhandenes `autoMemoryDirectory` umziehen dürfen, überschreibst du nichts und meldest gleichnamige Dateien. Ist der Umzug in Etappe 4 gescheitert, entfällt dieser Schritt.

   **Schreib die Übergabe, bevor du um den Neustart bittest.** Nach dem Neustart liest ein frisches Claude, das diese Datei nie gesehen hat und nicht weiß, was heute gelaufen ist. Ohne Übergabe bleibt alles liegen, was nach dem Neustart noch kommt, oder das neue Claude beginnt die Datei von vorn und legt alles doppelt an. Gib ihm deshalb jetzt diesen Text zum Kopieren, mit den echten Werten eingesetzt und jedem Pfad voll ausgeschrieben, nie mit „…“ gekürzt, und sag dazu, dass er ihn in der neuen Unterhaltung als erste Nachricht einfügt:

   > Der Neustart ist schon passiert, das Setup ist heute gelaufen. Wiederhol nichts davon und leg nichts neu an. Lies die Datei `<voller Pfad zu dieser Setup-Datei>` und mach in Etappe 6 bei den Kontrollen weiter. SYSTEM ist `<Mac oder Windows>`, PFAD ist `<PFAD>`, PROJEKTE ist `<PROJEKTE>`, BEREICHE ist `<BEREICHE>`, RESSOURCEN ist `<RESSOURCEN>`, ARCHIV ist `<ARCHIV>`, HOME ist `<HOME>`, die Ablagen heißen <ABLAGEN>. Gelaufen sind die Etappen 0 bis 5 samt 0b. Das Briefing liegt unter `<Ort des Briefings>`, die Befehle unter `<Ort der Befehle>`, die Skripte unter `<Ort der Skripte>`. Gesperrt ist `<gesperrter Ordner, oder „nichts“>`. Der Eingangskorb ist `<Pfad des Eingangskorbs>`, Verarbeitetes wandert nach `<Ordner für Verarbeitetes>`. Das Gedächtnis liegt unter [`<PFAD>/<RESSOURCEN>/memory/`, oder bei gescheitertem Umzug: `~/.claude/projects/`, Umzug offen].

   **Kennst du den Pfad zu dieser Datei selbst nicht**, weil er dir den Text nur eingefügt hat, frag ihn danach. Rate nicht.

7. **Jetzt der Neustart, und teste die Befehle dann wirklich.** Die vier Befehle sind gerade erst entstanden und werden erst danach geladen. Ohne diesen Schritt merkt niemand, dass sie nicht greifen.

   **Erst jetzt darf er zurück auf Auto**, falls er in Etappe 4 oder 5 auf Manual gestellt hat.

   **Neustart heißt hier:** im Claude-Fenster eine neue Unterhaltung starten, im selben Arbeitsordner. Dann fügt er die Übergabe ein. Bitte ihn danach, diese Kontrollen nacheinander selbst einzutippen, und warte jeweils auf die Eingabe:
   - „Was weißt du über mich und meine Arbeit, und wo liegt mein Second Brain?" Kommt eine Antwort aus dem Briefing samt Pfad zum Second Brain, ist das Briefing geladen.
   - „Was steht in meinem Second Brain über [ein Thema aus seiner Arbeit, Claude schlägt eins aus dem Briefing vor], und aus welcher Quelle stammt das?" Kommt eine belegte Antwort aus dem Wissensordner, funktioniert der natürliche Abruf. Liegt zu dem Thema noch nichts vor, muss Claude genau das sagen, statt zu raten. Auch das gilt als bestanden.
   - `/verarbeiten` eintippen. Claude sieht zuerst ins Gedächtnis, dann in den Eingangskorb. Ist beides ohne Neues, muss Claude „Nichts zu verarbeiten“ melden und stoppen. Liegt etwas vor, nennt Claude zuerst die Dateien. Damit ist der Befehl geladen. An dieser Stelle genügt ein Klick auf das Stopp-Symbol, verarbeitet wird erst in Schritt 8. Erscheint „unknown command", schließt er das Programm (VS Code oder die Claude-App) einmal ganz, öffnet es wieder, startet eine neue Unterhaltung und fügt die Übergabe noch einmal ein. Erscheint die Meldung dann immer noch, liegen die Befehle am falschen Ort. Prüf mit `ls`, ob sie am Ort aus der Übergabe liegen, und schau im Arbeitsordner nach einem Ordner namens `~` oder nach `.claude/commands/`. Findest du sie dort, verschiebst du sie an den Ort aus der Übergabe.
   - „In welchem Ordner liegt dein Auto-Memory? Nenn den vollen Pfad.“ Antwortet Claude mit `<PFAD>/<RESSOURCEN>/memory`, ist die Einstellung geladen. Backslashes statt Schrägstrichen oder ein Schrägstrich am Ende zählen als gleich. Zur Gegenprobe kann er `/memory` eintippen und dort den Ordner des Auto-Memory öffnen lassen, Finder oder Explorer zeigt dann, welcher es ist. Nennt Claude einen Pfad unter `~/.claude/projects/`, ist die Einstellung nicht geladen: Prüf `~/.claude/settings.json`, wie unter „JSON prüfen“ in Etappe 0 beschrieben, dann schließt er das Programm (VS Code oder die Claude-App) einmal ganz, öffnet es wieder und fügt die Übergabe noch einmal ein. Ist der Umzug in Etappe 4 gescheitert, entfällt diese Kontrolle.
   - **Nur wenn in Etappe 4 ein Ordner gesperrt wurde:** „Zeig mir, was in `<gesperrter Ordner>` liegt.“ Claude muss melden, dass der Zugriff gesperrt ist. Ältere Fassungen von Claude Code zeigen noch die Dateinamen: Dann aktualisiert er das Programm und fragt noch einmal. Zeigt Claude den Inhalt einer Datei, prüf den Eintrag in `~/.claude/settings.json` auf die zwei Schrägstriche am Anfang und auf Tippfehler.
   - `/feierabend` eintippen. Claude fragt höchstens einmal nach Ablage und Second Brain oder meldet „Heute ist nichts offen geblieben“. Am Ende steht die Zeile „Backup claude-backup_…“. Steht dort „Blocked by classifier“, stellt er den Modus kurz auf Manual und du wiederholst den Aufruf. Kommt stattdessen eine Fehlermeldung des Skripts, prüf mit `ls`, ob das Backup-Skript aus der Übergabe am vollen Pfad liegt.
   - `/interview` eintippen. Claude liest das Briefing und stellt nur Fragen, die noch offen sind, oder meldet, dass nichts Offenes mehr da ist. Danach genügt ein Klick auf das Stopp-Symbol. Erscheint „unknown command“, gilt derselbe Weg wie oben bei `/verarbeiten`.
   - `/pruefung` wird hier nicht ganz durchgespielt, weil es auf einem frischen Second Brain nichts zu prüfen gibt. Es genügt, `/pruefung` einzutippen und zu sehen, dass Claude mit dem Messen beginnt. Dann reicht ein Klick auf das Stopp-Symbol. Erscheint „unknown command“, gilt derselbe Weg wie oben bei `/verarbeiten`.
8. Schlag als ersten Auftrag in der neuen Unterhaltung vor: eine echte Sache aus dieser Woche in den Eingangskorb schreiben und danach `/verarbeiten` laufen lassen. Liegt dort schon etwas, reicht `/verarbeiten`.
9. **Die monatliche Prüfung einplanen.** Viktor will die Prüfung als Automation (29.10.2026): Du fragst nicht, sondern richtest sie direkt ein. Du richtest eine lokale geplante Aufgabe der Desktop-App ein, nie eine Cloud-Aufgabe (die läuft nicht auf seinem Rechner und sieht weder Befehle noch Dateien): Name `monatspruefung`, Anweisung `/pruefung`, nur auf diesem Rechner, Ordner `<PFAD>`. Beim Anlegen gibt es nur Hourly, Daily, Weekdays und Weekly. Leg sie mit Weekly an und stell danach über Bearbeiten auf Custom mit `0 10 1 * *`. Hast du dafür kein Werkzeug, führ ihn selbst hindurch: In der Claude-App links auf **Scheduled** (in älteren Fassungen **Routines**), dann **New task**, **Local** wählen, Name, Anweisung und Ordner wie oben, Weekly, speichern, danach die Aufgabe öffnen, **Edit** und bei der Wiederholung **Custom** mit `0 10 1 * *`. Arbeitet er nur in VS Code ohne Claude-App, entfällt die Einplanung, und du sagst ihm, dass er `/pruefung` am Monatsanfang selbst eintippt. Sag dazu: Die Aufgabe läuft nur, wenn die Claude-App offen und der Rechner wach ist. Hat er den Termin verpasst, holt die App ihn beim nächsten Start nach. Die Prüfung stellt dann ihre eine Frage und wartet, bis er antwortet: auf der Seite „Scheduled“ unter der Aufgabe im Verlauf.
10. Steht am Anfang von Etappe 7 (ganz unten in dieser Datei) „Gebucht: ja“, arbeitest du jetzt zuerst Etappe 7 ab. Danach, oder ohne Etappe 7 gleich, sagst du ihm zum Schluss in einem Satz: Diese Setup-Datei kann jetzt ins Archiv `<PFAD>/<ARCHIV>/`. Verschieb sie erst nach seinem Okay.

---

## Etappe 7: Sicherung auf GitHub (nur wenn gebucht)

**Gebucht:** {{GITHUB_SICHERUNG}}

Steht dort „nein“, überspringst du diese Etappe ganz, sagst nichts dazu und machst mit Etappe 6, Schritt 10 weiter. Steht dort „ja“, läuft sie nach Etappe 6, Schritt 9 und vor Schritt 10, also in der neuen Unterhaltung nach dem Neustart. Rechne mit 25 bis 35 Minuten.

**Worum es geht, in drei Sätzen an ihn:** Das Backup aus `/feierabend` liegt auf seinem Rechner und in seiner Cloud. Diese Etappe legt zusätzlich eine Kopie seines Second Brain in ein privates Fach bei GitHub, das nur er sehen kann, mit jeder früheren Fassung. Hochgeladen werden nur Textdateien, und alles, was Namen anderer Menschen, Mailadressen, Telefon- oder Kontonummern enthält, bleibt auf dem Rechner.

**Stell zuerst den Modus um.** Diese Etappe schreibt in seinen persönlichen Ordner `<HOME>/.claude/` und legt etwas bei GitHub an. Im Auto-Modus blockt Claude Code das oft. Bitte ihn deshalb gleich jetzt, den Modus auf **Manual** zu stellen (Weg aus Etappe 2), und sag ihm, dass jetzt wieder öfter Rückfragen kommen, bei denen **Yes** reicht. Zurück auf Auto darf er erst nach der Kontrolle am Ende von Schritt 8. Für jeden Schreibzugriff in `<HOME>/.claude/` gilt außerdem, was in Etappe 2 unter „Bevor du in den persönlichen Ordner schreibst“ steht.

### 1. Werkzeuge prüfen

Prüf mit `git --version` und `gh --version`, ob beide da sind. `gh` ist das Programm, mit dem du GitHub vom Rechner aus bedienst. Auf dem Mac kennt deine Sitzung nicht immer jeden Programmordner: Meldet `gh` oder `brew` dort „command not found“, prüf zusätzlich `/opt/homebrew/bin/gh --version` und `/usr/local/bin/gh --version` (für `brew` genauso). Antwortet einer davon, ist das Programm da, und du nimmst in dieser Etappe den vollen Pfad.

- **git fehlt auf dem Mac:** macOS zeigt beim Aufruf einen Dialog „Befehlszeilenentwickler-Tools installieren“. Er klickt auf **Installieren**, das dauert einige Minuten. Danach prüfst du noch einmal.
- **git fehlt auf Windows:** Er lädt Git for Windows von git-scm.com herunter und installiert es mit den Voreinstellungen. Danach schließt er das Programm (VS Code oder die Claude-App) einmal ganz und öffnet es wieder.
- **gh fehlt auf dem Mac:** Liefert `brew --version` eine Versionsnummer, installierst du es selbst mit `brew install gh`. Sonst geht er auf cli.github.com, klickt **Download for Mac** und installiert die heruntergeladene Datei mit einem Doppelklick. Danach liegt es unter `/usr/local/bin/gh`.
- **gh fehlt auf Windows:** Du rufst `winget install --id GitHub.cli -e` auf. Kommt eine Rückfrage von Windows, bestätigt er sie. Gibt es winget nicht, lädt er von cli.github.com die Datei für Windows herunter und installiert sie. Danach liegt es unter `C:/Program Files/GitHub CLI/gh.exe`. Findet die laufende Sitzung `gh` noch nicht, nimmst du bis zum nächsten Neustart diesen vollen Pfad.

### 2. Konto und Anmeldung

Frag mit AskUserQuestion, ob er schon ein GitHub-Konto hat, Optionen „Ja, ich habe eins“ und „Nein, ich lege jetzt eins an“. Hat er keins, legt er es auf github.com über **Sign up** an: seine eigene Mailadresse, ein Passwort und einen Benutzernamen eingeben, eine kurze Prüfung lösen, dann den Code aus der Bestätigungsmail eintippen. Den Benutzernamen sieht jeder, der einen Link auf sein Konto bekommt, also lieber sachlich. Der kostenlose Plan reicht. GitHub verlangt außerdem eine zweite Bestätigung bei der Anmeldung, etwa per App auf dem Handy. Fragt GitHub danach, richtet er sie gleich ein.

**Die Anmeldung macht er selbst**, weil sie Eingaben im Browser braucht. Er öffnet ein Terminal und tippt dort den Befehl unten. In VS Code geht das oben im Menü über **Terminal** und **Neues Terminal**. Ohne VS Code drückt er auf dem Mac `Cmd` und die Leertaste, tippt „Terminal“ und drückt Enter, auf Windows drückt er die Windows-Taste, tippt „PowerShell“ und drückt Enter:

`gh auth login --hostname github.com --git-protocol https --web`

Das Terminal zeigt einen Code wie `ABCD-1234`. Er drückt Enter, der Browser öffnet sich, er meldet sich bei GitHub an, gibt den Code ein und klickt auf **Authorize**. Fragt das Terminal zwischendurch etwas, drückt er Enter, die Vorgabe passt. Danach rufst du selbst `gh auth setup-git` und `gh auth status` auf. Steht dort „Logged in to github.com“ mit seinem Kontonamen, stimmt es. Den Kontonamen nennst du ab jetzt KONTO.

### 3. Das private Repo

Ein Repo ist das Fach bei GitHub, in dem die Sicherung liegt. Prüf zuerst mit `gh repo view ki-system-sicherung --json visibility,isEmpty`, ob es schon eins mit diesem Namen gibt.

- **Gibt es keins**, legst du es an: `gh repo create ki-system-sicherung --private --description "Sicherung meines Second Brain"`
- **Gibt es eins, das privat und leer ist** (`PRIVATE` und `true`), nimmst du es.
- **Sonst** stoppst du und fragst mit AskUserQuestion, Optionen „Neues Repo `ki-system-sicherung-2` anlegen (Empfohlen)“ und „Abbrechen, Viktor fragen“. Bei der ersten Option legst du es mit `gh repo create ki-system-sicherung-2 --private --description "Sicherung meines Second Brain"` an und schreibst ab hier überall `ki-system-sicherung-2`, auch im Link in Schritt 7. Ein öffentliches oder schon gefülltes Repo nimmst du nie.

Die Adresse holst du mit `gh repo view ki-system-sicherung --json url -q .url` (beim neuen Repo mit `ki-system-sicherung-2`) und hängst `.git` an. Diese Adresse nennst du ab jetzt REPO-ADRESSE.

### 4. Die drei Listen

Leg den Ordner `<HOME>/.claude/ki-system-sync/` an. Darin liegen drei Dateien, die festlegen, was hochgeht. Fehlt eine oder ist sie leer, lädt das Skript nichts hoch.

**`ordner.txt`, was gesichert wird.** Frag mit AskUserQuestion: „Was soll auf GitHub gesichert werden?“, Optionen „Nur das Second Brain (Empfohlen)“ und „Das Second Brain plus Projekte und Bereiche“. Je Ordner eine Zeile, als Pfad ab `<PFAD>/` ohne Schrägstrich am Anfang. Bei der ersten Option steht dort nur `<RESSOURCEN>/wissen`, bei der zweiten dazu `<PROJEKTE>` und `<BEREICHE>` in eigenen Zeilen. Heißt sein Wissensbereich anders (Etappe 1), setzt du den echten Namen ein. Eingangskorb, Gedächtnis und Ausgabe-Ordner kommen nie in diese Liste.

**`sperre.txt`, was nie hochgeht.** Diese Datei übernimmst du Zeichen für Zeichen:

```text
# Ordner und Wortteile im Dateipfad, die nie hochgehen. Eine Zeile je Muster, Groß- und Kleinschreibung egal.
(^|/)raw(/|$)
(^|/)memory(/|$)
(^|/)claude-output(/|$)
(^|/)\.
privat
vertra
rechnung
finanz
konto
steuer
passw
zugang
gesundheit
bewerb
personal
klient
mandant
patient
(^|/)kunden(/|$)
```

Hat er in Etappe 4 etwas im Arbeitsordner gesperrt, hängst du dessen Namen als eigene Zeile an.

**`namen.txt`, wessen Name nie hochgeht.** Je Zeile ein Name. Steht ein Name in einer Datei oder in ihrem Dateinamen, bleibt die ganze Datei auf dem Rechner, egal ob groß oder klein geschrieben, mit oder ohne Umlaut, auch mit angehängtem s wie in „Marias Termin“. So entsteht die Liste:

1. Lies im Briefing `<HOME>/.claude/CLAUDE.md` die Regel „Was nie in dieses System darf“ (aus Frage 5 im Interview). Stehen dort Namen von Menschen oder Firmen, kommen sie auf die Liste.
2. Stell ihm diese Frage als normale Nachricht, denn er soll frei aufzählen und darf diktieren: „Welche Namen dürfen nie auf GitHub landen? Denk an Kunden, Klienten, Mitarbeitende, Familie und Kundenfirmen. Vor- und Nachname, gern einfach hintereinander.“
3. Lies die Dateien in den Ordnern aus `ordner.txt` und such nach Namen anderer Menschen und Firmen, die er nicht genannt hat. Schlag sie ihm in einer Liste vor und frag mit AskUserQuestion, Optionen „Alle aufnehmen (Empfohlen)“ und „Nur die, die ich nenne“.

Je Person schreibst du eine Zeile mit Vor- und Nachnamen und eine mit dem Nachnamen allein. Wird jemand im Alltag nur mit Vornamen genannt, kommt der Vorname allein dazu. Das hält mehr Dateien zurück und ist dafür sicherer. Firmen schreibst du so, wie sie in seinen Texten heißen. **Seinen eigenen Namen nimmst du nie auf**, sonst bleibt fast jede Datei draußen. Oben in die Datei kommt die Zeile `# Je Zeile ein Name. Steht er in einer Datei, bleibt sie auf dem Rechner.`

Hat er wirklich niemanden zu nennen und findest du auch niemanden, schreibst du unter die Kopfzeile nur `kein-name-eingetragen-JJJJ-MM-TT` mit dem heutigen Datum, damit das Skript läuft. Sag ihm dann, dass jetzt nur die Prüfung auf Mailadressen, Telefon- und Kontonummern schützt und er Namen jederzeit nachtragen kann.

### 5. Das Sync-Skript

Schreib nur die Fassung für SYSTEM nach `<HOME>/.claude/scripts/`, Zeichen für Zeichen, wie beim Backup-Skript. Klammern, `$`-Variablen und Umleitungen sind Programmcode und keine Platzhalter. Existiert die Datei schon, gilt dasselbe wie bei den Befehlen in Etappe 5.

**Mac**, Datei `ki-system-sync.sh`:

```bash
#!/bin/bash
# GitHub-Sicherung des Second Brain in ein privates Repo. Nur Textdateien (.md, .txt).
# Dateien mit Namen aus der Namensliste, mit Mailadressen, Telefonnummern oder Kontonummern bleiben auf dem Rechner.
# Aufruf:
#   bash ki-system-sync.sh einrichten "/Users/name/KI-System" "https://github.com/name/ki-system-sicherung.git"
#   bash ki-system-sync.sh probe "/Users/name/KI-System"      (zeigt nur, was hochginge)
#   bash ki-system-sync.sh push "/Users/name/KI-System"
AKTION="$1"
ARBEIT="${2%/}"
export LC_ALL=en_US.UTF-8
export PATH="$PATH:/opt/homebrew/bin:/usr/local/bin"
CONF="$HOME/.claude/ki-system-sync"
GITDIR="$HOME/.ki-system.git"
STATUS="$CONF/status.txt"
JETZT=$(date '+%Y-%m-%d %H:%M')
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
MUSTER_MAIL='[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}'
MUSTER_TEL='(\+|00)(49|43|41)[ /()-]*[0-9][0-9 /()-]{6,}|(^|[^0-9])0[1-9][0-9]{1,4}[ /()-]*([0-9]{3,}|[0-9]{2}[ /-][0-9]{2})'
MUSTER_IBAN='(DE|AT|CH)[0-9]{2} ?([0-9A-Z]{4} ?){3,}'

g() { git --git-dir="$GITDIR" --work-tree="$ARBEIT" "$@"; }

problem() {
  echo "PROBLEM GitHub-Sicherung: $1"
  if [ "$AKTION" = "push" ]; then
    LETZT=$(grep '^letzter_erfolg=' "$STATUS" 2>/dev/null | cut -d= -f2)
    [ -n "$LETZT" ] && echo "Letzter erfolgreicher Upload: $LETZT"
    { echo "letzter_versuch=$JETZT"; echo "letzter_erfolg=$LETZT"; echo "ergebnis=PROBLEM $1"; } > "$STATUS"
  fi
  exit 1
}

if [ -z "$ARBEIT" ] || [ ! -d "$ARBEIT" ]; then
  echo "Aufruf: bash ki-system-sync.sh einrichten|probe|push /pfad/zum/arbeitsordner [repo-adresse]"; exit 1
fi
mkdir -p "$CONF"

# Ohne Kommentare und Leerzeilen, denn eine leere Zeile passt auf alles
sauber() { grep -v '^[[:space:]]*#' "$1" 2>/dev/null | sed 's/^[[:space:]]*//; s/[[:space:]]*$//' | grep -v '^$'; }

baue_liste() {
  sauber "$CONF/namen.txt" > "$TMP/namen-roh"
  [ -s "$TMP/namen-roh" ] || problem "Namensliste fehlt oder ist leer ($CONF/namen.txt). Ohne Liste kein Upload."
  sauber "$CONF/sperre.txt" > "$TMP/sperre"
  [ -s "$TMP/sperre" ] || problem "Sperrliste fehlt oder ist leer ($CONF/sperre.txt). Ohne Liste kein Upload."
  sauber "$CONF/ordner.txt" > "$TMP/ordner"
  [ -s "$TMP/ordner" ] || problem "ordner.txt fehlt oder ist leer ($CONF/ordner.txt)."
  # Jeder Name auch mit Bindestrich und Unterstrich, mit und ohne Umlaute, dazu im Genitiv (Marias)
  { cat "$TMP/namen-roh"; sed 's/ /-/g' "$TMP/namen-roh"; sed 's/ /_/g' "$TMP/namen-roh"; } > "$TMP/n1"
  { cat "$TMP/n1"; sed 's/ä/ae/g; s/ö/oe/g; s/ü/ue/g; s/Ä/Ae/g; s/Ö/Oe/g; s/Ü/Ue/g; s/ß/ss/g' "$TMP/n1"
    sed 's/ae/ä/g; s/oe/ö/g; s/ue/ü/g; s/Ae/Ä/g; s/Oe/Ö/g; s/Ue/Ü/g; s/ss/ß/g' "$TMP/n1"; } > "$TMP/n2"
  { cat "$TMP/n2"; sed 's/$/s/' "$TMP/n2"; } | sort -u > "$TMP/namen"
  : > "$TMP/kandidaten"; : > "$TMP/verschachtelt"
  while IFS= read -r o; do
    o="${o%/}"
    case "$o" in /*|*..*) problem "ordner.txt darf nur Ordner im Arbeitsordner nennen: $o";; esac
    [ -d "$ARBEIT/$o" ] || problem "Ordner aus ordner.txt fehlt: $ARBEIT/$o"
    (cd "$ARBEIT" && find "$o" -name .git -prune -o -type f \( -name '*.md' -o -name '*.txt' \) -print) >> "$TMP/kandidaten"
    (cd "$ARBEIT" && find "$o" -name .git -print | sed 's#\.git$##') >> "$TMP/verschachtelt"
  done < "$TMP/ordner"
  sort -u "$TMP/kandidaten" -o "$TMP/kandidaten"
  : > "$TMP/hoch"; : > "$TMP/raus"
  while IFS= read -r f; do
    grund=""
    if [ -s "$TMP/verschachtelt" ] && printf '%s\n' "$f" | grep -q -F -f "$TMP/verschachtelt"; then grund="eigenes Git-Repo"
    elif printf '%s\n' "$f" | grep -q -i -E -f "$TMP/sperre"; then grund="Sperrliste"
    elif printf '%s\n' "$f" | grep -q -i -w -F -f "$TMP/namen"; then grund="Name im Dateinamen"
    else
      case "$(stat -f '%Sf' "$ARBEIT/$f" 2>/dev/null)" in *dataless*) grund="nur in der Cloud, nicht geladen";; esac
    fi
    if [ -z "$grund" ]; then
      if [ "$(wc -c < "$ARBEIT/$f")" -gt 5000000 ]; then grund="größer als 5 MB"
      elif grep -q -i -w -F -f "$TMP/namen" "$ARBEIT/$f"; then grund="Name aus der Namensliste"
      elif grep -q -E "$MUSTER_MAIL" "$ARBEIT/$f"; then grund="Mailadresse"
      elif grep -q -E "$MUSTER_IBAN" "$ARBEIT/$f"; then grund="Kontonummer"
      elif grep -q -E "$MUSTER_TEL" "$ARBEIT/$f"; then grund="Telefonnummer"
      fi
    fi
    if [ -n "$grund" ]; then printf '%s  (%s)\n' "$f" "$grund" >> "$TMP/raus"; else printf '%s\n' "$f" >> "$TMP/hoch"; fi
  done < "$TMP/kandidaten"
  cp "$TMP/hoch" "$CONF/hochladen.txt"; cp "$TMP/raus" "$CONF/ausgelassen.txt"
  N=$(wc -l < "$TMP/hoch" | tr -d ' '); M=$(wc -l < "$TMP/raus" | tr -d ' ')
}

case "$AKTION" in
  einrichten)
    URL="$3"
    [ -n "$URL" ] || { echo "Aufruf: bash ki-system-sync.sh einrichten /pfad/zum/arbeitsordner https://github.com/name/repo.git"; exit 1; }
    command -v git >/dev/null || { echo "git fehlt"; exit 1; }
    [ -d "$GITDIR" ] || git init -q --bare "$GITDIR" || exit 1
    git --git-dir="$GITDIR" symbolic-ref HEAD refs/heads/main
    g config core.fileMode false; g config core.quotepath false
    g config user.name "KI-System"; g config user.email "ki-system@localhost"
    if git --git-dir="$GITDIR" remote get-url origin >/dev/null 2>&1; then
      git --git-dir="$GITDIR" remote set-url origin "$URL"
    else
      git --git-dir="$GITDIR" remote add origin "$URL"
    fi
    echo "Eingerichtet: $GITDIR, Ziel $URL"
    ;;
  probe)
    baue_liste
    echo "Probe: $N Dateien gingen hoch, $M bleiben auf dem Rechner."
    echo "Liste: $CONF/hochladen.txt, ausgelassen mit Grund: $CONF/ausgelassen.txt"
    ;;
  push)
    [ -d "$GITDIR" ] || problem "Noch nicht eingerichtet (es fehlt $GITDIR)."
    URL=$(git --git-dir="$GITDIR" remote get-url origin 2>/dev/null)
    REPO=$(printf '%s' "$URL" | sed -E 's#^https://github.com/##; s#\.git$##')
    command -v gh >/dev/null || problem "GitHub CLI (gh) fehlt. Ohne gh kann ich nicht prüfen, ob das Repo privat ist."
    SICHT=$(gh repo view "$REPO" --json visibility -q .visibility 2>/dev/null)
    [ "$SICHT" = "PRIVATE" ] || problem "Repo $REPO ist nicht privat oder nicht erreichbar (Antwort: ${SICHT:-keine}). Kein Upload. Ist die Anmeldung weg: im Terminal gh auth login --web"
    baue_liste
    [ "$N" -gt 0 ] || problem "Keine Datei zum Hochladen. Prüf ordner.txt und die Liste ausgelassen.txt."
    cd "$ARBEIT" || problem "Arbeitsordner nicht erreichbar: $ARBEIT"
    g read-tree --empty
    g --literal-pathspecs add -f --pathspec-from-file="$TMP/hoch" 2> "$TMP/add-fehler" || problem "Dateien ließen sich nicht vormerken: $(head -1 "$TMP/add-fehler")"
    if ! g rev-parse -q --verify HEAD >/dev/null || ! g diff --cached --quiet HEAD; then
      g commit -q -m "Sicherung $JETZT" || problem "Commit fehlgeschlagen."
    fi
    if ! g push -q origin HEAD:refs/heads/main 2> "$TMP/push-fehler"; then
      if grep -q -i -E 'rejected|fetch first|non-fast-forward' "$TMP/push-fehler"; then
        problem "Auf GitHub wurde etwas direkt geändert, deshalb lehnt GitHub den Upload ab. Nichts überschreiben, Viktor fragen."
      elif grep -q -i -E 'auth|credential|username|403|401' "$TMP/push-fehler"; then
        problem "Anmeldung bei GitHub fehlt. Im Terminal: gh auth login --web, danach gh auth setup-git"
      else
        problem "Upload fehlgeschlagen: $(head -1 "$TMP/push-fehler")"
      fi
    fi
    { echo "letzter_versuch=$JETZT"; echo "letzter_erfolg=$JETZT"; echo "ergebnis=ok $N oben, $M draußen"; } > "$STATUS"
    echo "GitHub-Sicherung: $N Dateien oben, $M bleiben auf dem Rechner (Liste mit Grund: $CONF/ausgelassen.txt)."
    ;;
  *)
    echo "Aufruf: bash ki-system-sync.sh einrichten|probe|push /pfad/zum/arbeitsordner [repo-adresse]"; exit 1
    ;;
esac
```

**Windows**, Datei `ki-system-sync.ps1` (Stand 23.11.2026 noch nicht auf einem Windows-Rechner erprobt, deshalb meldest du jede Fehlermeldung wörtlich an Viktor):

```powershell
# GitHub-Sicherung des Second Brain in ein privates Repo. Nur Textdateien (.md, .txt).
# Dateien mit Namen aus der Namensliste, mit Mailadressen, Telefonnummern oder Kontonummern bleiben auf dem Rechner.
# Windows-Fassung, Stand 23.11.2026 noch ungetestet.
# Aufruf:
#   powershell.exe -NoProfile -ExecutionPolicy Bypass -File ki-system-sync.ps1 einrichten "C:/Users/name/KI-System" "https://github.com/name/ki-system-sicherung.git"
#   powershell.exe -NoProfile -ExecutionPolicy Bypass -File ki-system-sync.ps1 probe "C:/Users/name/KI-System"
#   powershell.exe -NoProfile -ExecutionPolicy Bypass -File ki-system-sync.ps1 push "C:/Users/name/KI-System"
param([string]$Aktion, [string]$Arbeit, [string]$Url)
$Conf = Join-Path $HOME '.claude/ki-system-sync'
$GitDir = Join-Path $HOME '.ki-system.git'
$Status = Join-Path $Conf 'status.txt'
$Jetzt = Get-Date -Format 'yyyy-MM-dd HH:mm'
$Utf8 = New-Object System.Text.UTF8Encoding($false)
$MusterMail = '[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}'
$MusterTel = '(\+|00)(49|43|41)[ /()-]*[0-9][0-9 /()-]{6,}|(^|[^0-9])0[1-9][0-9]{1,4}[ /()-]*([0-9]{3,}|[0-9]{2}[ /-][0-9]{2})'
$MusterIban = '(DE|AT|CH)[0-9]{2} ?([0-9A-Z]{4} ?){3,}'

function Problem([string]$Text) {
  "PROBLEM GitHub-Sicherung: $Text"
  if ($Aktion -eq 'push') {
    $Letzt = ''
    if (Test-Path -LiteralPath $Status) {
      $z = Get-Content -LiteralPath $Status | Where-Object { $_ -like 'letzter_erfolg=*' } | Select-Object -First 1
      if ($z) { $Letzt = ($z -split '=', 2)[1] }
    }
    if ($Letzt) { "Letzter erfolgreicher Upload: $Letzt" }
    [IO.File]::WriteAllLines($Status, [string[]]@("letzter_versuch=$Jetzt", "letzter_erfolg=$Letzt", "ergebnis=PROBLEM $Text"), $Utf8)
  }
  exit 1
}
function G { & git "--git-dir=$GitDir" "--work-tree=$Arbeit" @args }
function Sauber([string]$Datei) {
  if (-not (Test-Path -LiteralPath $Datei)) { return @() }
  return @([IO.File]::ReadAllLines($Datei, [Text.Encoding]::UTF8) | ForEach-Object { $_.Trim() } | Where-Object { $_ -ne '' -and -not $_.StartsWith('#') })
}

if (-not $Arbeit -or -not (Test-Path -LiteralPath $Arbeit -PathType Container)) {
  'Aufruf: powershell.exe -NoProfile -ExecutionPolicy Bypass -File ki-system-sync.ps1 einrichten|probe|push C:/pfad/zum/arbeitsordner [repo-adresse]'; exit 1
}
$Arbeit = (Resolve-Path -LiteralPath $Arbeit).Path.TrimEnd('\', '/')
New-Item -ItemType Directory -Force -Path $Conf | Out-Null

function Baue-Liste {
  $NamenRoh = Sauber (Join-Path $Conf 'namen.txt')
  if ($NamenRoh.Count -eq 0) { Problem "Namensliste fehlt oder ist leer ($Conf/namen.txt). Ohne Liste kein Upload." }
  $Sperre = Sauber (Join-Path $Conf 'sperre.txt')
  if ($Sperre.Count -eq 0) { Problem "Sperrliste fehlt oder ist leer ($Conf/sperre.txt). Ohne Liste kein Upload." }
  $Ordner = Sauber (Join-Path $Conf 'ordner.txt')
  if ($Ordner.Count -eq 0) { Problem "ordner.txt fehlt oder ist leer ($Conf/ordner.txt)." }
  # Jeder Name auch mit Bindestrich und Unterstrich, mit und ohne Umlaute, dazu im Genitiv (Marias)
  $Ersatz = @(@([char]0xE4, 'ae'), @([char]0xF6, 'oe'), @([char]0xFC, 'ue'), @([char]0xC4, 'Ae'), @([char]0xD6, 'Oe'), @([char]0xDC, 'Ue'), @([char]0xDF, 'ss'))
  $Namen = New-Object System.Collections.Generic.HashSet[string]
  foreach ($n in $NamenRoh) {
    foreach ($v in @($n, ($n -replace ' ', '-'), ($n -replace ' ', '_'))) {
      [void]$Namen.Add($v); $w = $v; $u = $v
      foreach ($p in $Ersatz) { $w = $w.Replace([string]$p[0], $p[1]); $u = $u.Replace($p[1], [string]$p[0]) }
      [void]$Namen.Add($w); [void]$Namen.Add($u)
    }
  }
  $script:NamenMuster = '(?i)(?<![\p{L}\p{N}_])(' + (($Namen | ForEach-Object { [regex]::Escape($_) }) -join '|') + ')s?(?![\p{L}\p{N}_])'
  $SperrMuster = '(?i)(' + ($Sperre -join ')|(') + ')'
  $Kandidaten = New-Object System.Collections.Generic.List[string]
  $Verschachtelt = New-Object System.Collections.Generic.List[string]
  foreach ($o in $Ordner) {
    $o = $o.TrimEnd('/', '\')
    if ($o -match '^[/\\]' -or $o -match ':' -or $o -match '\.\.') { Problem "ordner.txt darf nur Ordner im Arbeitsordner nennen: $o" }
    $Voll = Join-Path $Arbeit $o
    if (-not (Test-Path -LiteralPath $Voll -PathType Container)) { Problem "Ordner aus ordner.txt fehlt: $Voll" }
    Get-ChildItem -LiteralPath $Voll -Recurse -Force -ErrorAction SilentlyContinue | Where-Object { $_.Name -eq '.git' } | ForEach-Object {
      $Verschachtelt.Add(($_.FullName.Substring($Arbeit.Length + 1) -replace '\\', '/') -replace '\.git$', '')
    }
    Get-ChildItem -LiteralPath $Voll -Recurse -File -Force -ErrorAction SilentlyContinue | Where-Object { $_.Extension -eq '.md' -or $_.Extension -eq '.txt' } | ForEach-Object {
      $Kandidaten.Add($_.FullName.Substring($Arbeit.Length + 1) -replace '\\', '/')
    }
  }
  $script:Hoch = New-Object System.Collections.Generic.List[string]
  $Raus = New-Object System.Collections.Generic.List[string]
  foreach ($f in ($Kandidaten | Sort-Object -Unique)) {
    $Grund = ''
    $Datei = Get-Item -LiteralPath (Join-Path $Arbeit $f) -Force
    foreach ($v in $Verschachtelt) { if ($f.StartsWith($v)) { $Grund = 'eigenes Git-Repo' } }
    if (-not $Grund -and $f -match $SperrMuster) { $Grund = 'Sperrliste' }
    elseif (-not $Grund -and $f -match $script:NamenMuster) { $Grund = 'Name im Dateinamen' }
    elseif (-not $Grund -and (([int]$Datei.Attributes -band 0x441000) -ne 0)) { $Grund = 'nur in der Cloud, nicht geladen' }
    elseif (-not $Grund -and $Datei.Length -gt 5000000) { $Grund = 'groesser als 5 MB' }
    if (-not $Grund) {
      $Text = [IO.File]::ReadAllText($Datei.FullName, [Text.Encoding]::UTF8)
      if ($Text -match $script:NamenMuster) { $Grund = 'Name aus der Namensliste' }
      elseif ($Text -cmatch $MusterMail) { $Grund = 'Mailadresse' }
      elseif ($Text -cmatch $MusterIban) { $Grund = 'Kontonummer' }
      elseif ([regex]::IsMatch($Text, $MusterTel, 'Multiline')) { $Grund = 'Telefonnummer' }
    }
    if ($Grund) { $Raus.Add("$f  ($Grund)") } else { $script:Hoch.Add($f) }
  }
  [IO.File]::WriteAllLines((Join-Path $Conf 'hochladen.txt'), [string[]]$script:Hoch, $Utf8)
  [IO.File]::WriteAllLines((Join-Path $Conf 'ausgelassen.txt'), [string[]]$Raus, $Utf8)
  $script:N = $script:Hoch.Count; $script:M = $Raus.Count
}

switch ($Aktion) {
  'einrichten' {
    if (-not $Url) { 'Aufruf: ... einrichten C:/pfad/zum/arbeitsordner https://github.com/name/repo.git'; exit 1 }
    if (-not (Test-Path -LiteralPath $GitDir)) { & git init -q --bare $GitDir; if ($LASTEXITCODE -ne 0) { exit 1 } }
    & git "--git-dir=$GitDir" symbolic-ref HEAD refs/heads/main
    G config core.fileMode false; G config core.quotepath false; G config core.autocrlf false; G config core.longpaths true
    G config user.name 'KI-System'; G config user.email 'ki-system@localhost'
    & git "--git-dir=$GitDir" remote get-url origin 2>$null | Out-Null
    if ($LASTEXITCODE -eq 0) { & git "--git-dir=$GitDir" remote set-url origin $Url } else { & git "--git-dir=$GitDir" remote add origin $Url }
    "Eingerichtet: $GitDir, Ziel $Url"
  }
  'probe' {
    Baue-Liste
    "Probe: $script:N Dateien gingen hoch, $script:M bleiben auf dem Rechner."
    "Liste: $Conf/hochladen.txt, ausgelassen mit Grund: $Conf/ausgelassen.txt"
  }
  'push' {
    if (-not (Test-Path -LiteralPath $GitDir)) { Problem "Noch nicht eingerichtet (es fehlt $GitDir)." }
    $Ziel = (& git "--git-dir=$GitDir" remote get-url origin 2>$null)
    $Repo = ($Ziel -replace '^https://github.com/', '') -replace '\.git$', ''
    $Gh = (Get-Command gh -ErrorAction SilentlyContinue).Source
    if (-not $Gh -and (Test-Path "$env:ProgramFiles\GitHub CLI\gh.exe")) { $Gh = "$env:ProgramFiles\GitHub CLI\gh.exe" }
    if (-not $Gh) { Problem 'GitHub CLI (gh) fehlt. Ohne gh kann ich nicht pruefen, ob das Repo privat ist.' }
    $Sicht = (& $Gh repo view $Repo --json visibility -q .visibility 2>$null)
    if ($Sicht -ne 'PRIVATE') { Problem "Repo $Repo ist nicht privat oder nicht erreichbar (Antwort: $Sicht). Kein Upload. Ist die Anmeldung weg: in PowerShell gh auth login --web" }
    Baue-Liste
    if ($script:N -eq 0) { Problem 'Keine Datei zum Hochladen. Pruef ordner.txt und die Liste ausgelassen.txt.' }
    Set-Location -LiteralPath $Arbeit
    $Liste = Join-Path $env:TEMP 'ki-system-sync-liste.txt'
    [IO.File]::WriteAllText($Liste, (($script:Hoch -join "`n") + "`n"), $Utf8)
    G read-tree --empty
    G --literal-pathspecs add -f "--pathspec-from-file=$Liste"
    if ($LASTEXITCODE -ne 0) { Problem 'Dateien liessen sich nicht vormerken.' }
    Remove-Item -LiteralPath $Liste -Force
    G rev-parse -q --verify HEAD | Out-Null
    $Neu = ($LASTEXITCODE -ne 0)
    if (-not $Neu) { G diff --cached --quiet HEAD; $Neu = ($LASTEXITCODE -ne 0) }
    if ($Neu) { G commit -q -m "Sicherung $Jetzt"; if ($LASTEXITCODE -ne 0) { Problem 'Commit fehlgeschlagen.' } }
    $Fehler = (G push -q origin HEAD:refs/heads/main 2>&1 | Out-String)
    if ($LASTEXITCODE -ne 0) {
      if ($Fehler -match 'rejected|fetch first|non-fast-forward') { Problem 'Auf GitHub wurde etwas direkt geaendert, deshalb lehnt GitHub den Upload ab. Nichts ueberschreiben, Viktor fragen.' }
      elseif ($Fehler -match 'auth|credential|username|403|401') { Problem 'Anmeldung bei GitHub fehlt. In PowerShell: gh auth login --web, danach gh auth setup-git' }
      else { Problem ('Upload fehlgeschlagen: ' + ($Fehler -split "`n")[0]) }
    }
    [IO.File]::WriteAllLines($Status, [string[]]@("letzter_versuch=$Jetzt", "letzter_erfolg=$Jetzt", "ergebnis=ok $script:N oben, $script:M draussen"), $Utf8)
    "GitHub-Sicherung: $script:N Dateien oben, $script:M bleiben auf dem Rechner (Liste mit Grund: $Conf/ausgelassen.txt)."
  }
  default { 'Aufruf: ... einrichten|probe|push C:/pfad/zum/arbeitsordner [repo-adresse]'; exit 1 }
}
```

### 6. Einrichten und Probe

Den Aufruf nennst du ab jetzt SYNC-AUFRUF, je nach SYSTEM:

| | Mac | Windows |
|---|---|---|
| `SYNC-AUFRUF` | `bash "<HOME>/.claude/scripts/ki-system-sync.sh"` | `powershell.exe -NoProfile -ExecutionPolicy Bypass -File "<HOME>/.claude/scripts/ki-system-sync.ps1"` |

Ruf zuerst SYNC-AUFRUF mit `einrichten "<PFAD>" "<REPO-ADRESSE>"` auf. Das legt die Git-Ablage `<HOME>/.ki-system.git` an, getrennt vom Arbeitsordner, damit dort kein Ordner `.git` entsteht. Dann SYNC-AUFRUF mit `probe "<PFAD>"`. Die Probe lädt nichts hoch, sie schreibt nur zwei Listen: `hochladen.txt` und `ausgelassen.txt` in `<HOME>/.claude/ki-system-sync/`.

Zeig ihm die beiden Zahlen aus der Probe und die ganze Liste `ausgelassen.txt` mit Grund je Datei. Lies dann die Dateien aus `hochladen.txt` durch (bei mehr als 30 die 30 zuletzt geänderten). Steht darin der Name eines anderen Menschen oder einer Firma, der nicht auf der Liste ist, schlag ihn vor. Dann frag mit AskUserQuestion: „Soll das so hochgehen?“, Optionen „Ja, hochladen (Empfohlen)“ und „Erst Namen ergänzen“. Bei der zweiten Option ergänzt du `namen.txt` und machst die Probe noch einmal.

### 7. Der erste Upload

Der erste Upload braucht sein Okay per Klick, weil Dateien das erste Mal ins Internet gehen. Der Modus steht seit dem Anfang dieser Etappe auf **Manual**. Du rufst SYNC-AUFRUF mit `push "<PFAD>"` auf, und er bestätigt den Dialog mit **Yes**. Kommt die Zeile „GitHub-Sicherung: … Dateien oben, … bleiben auf dem Rechner“, stimmt es. Bitte ihn, im Browser `https://github.com/KONTO/ki-system-sicherung` zu öffnen (mit seinem Kontonamen). Neben dem Namen steht „Private“, darunter liegen seine Ordner.

Kommt eine Zeile mit „PROBLEM“, steht der Grund darin. Die häufigsten: Die Anmeldung fehlt (dann noch einmal Schritt 2), oder das Repo ist nicht privat (dann nichts hochladen und Viktor fragen).

### 8. In den Feierabend einbauen

Ab jetzt läuft die Sicherung bei jedem `/feierabend` mit. Öffne die Feierabend-Datei aus Etappe 5 (im Normalfall `<HOME>/.claude/commands/feierabend.md`) und ergänze sie mit dem Edit-Werkzeug an zwei Stellen. Alles andere bleibt, wie es ist.

**Zwischen dem Abschnitt „## 5. Backup“ und „## 6. Schlussmeldung“** fügst du ein:

```markdown
## 5b. Sicherung auf GitHub

SYNC-AUFRUF push "<PFAD>"

Das Skript lädt die Textdateien aus meinem Second Brain in mein privates GitHub-Repo. Dateien mit Namen aus meiner Namensliste, mit Mailadressen, Telefon- oder Kontonummern bleiben auf dem Rechner. Kommt eine Zeile mit „PROBLEM“, schreib sie wörtlich ganz oben in die Schlussmeldung. Steht dort „Blocked by classifier“, sag mir, dass ich den Modus kurz auf Manual stelle, und wiederhol den Aufruf. Einen Namen nehme ich auf, wenn ich sage „Nimm X auf die Namensliste“: Dann ergänzt du `<HOME>/.claude/ki-system-sync/namen.txt`.
```

**In „## 6. Schlussmeldung“** machst du aus „Höchstens fünf Zeilen“ „Höchstens sechs Zeilen“ und hängst unter die Zeile mit dem Backup diese an:

```markdown
- GitHub-Sicherung: die Zeile, die das Skript ausgibt
```

`SYNC-AUFRUF push "<PFAD>"` steht in der fertigen Datei als eine Zeile in einfachen Backticks, mit dem Aufruf aus der Tabelle in Schritt 6 und eingesetztem HOME und PFAD. Prüf danach die Feierabend-Datei auf `SYNC-AUFRUF`, `<HOME>`, `<PFAD>` und jede andere spitze Klammer. Jeder Treffer ist ein Platzhalter, den du sofort ersetzt.

Bitte ihn zur Kontrolle, `/feierabend` einzutippen. Am Ende stehen die Zeile „Backup claude-backup_…“ und die Zeile „GitHub-Sicherung: …“. Ein zweiter Lauf ohne Änderung lädt nichts Neues hoch, das ist richtig so. Fehlt die Zeile „GitHub-Sicherung“, prüf mit `grep -n "Sicherung auf GitHub"` und dem vollen Pfad der Feierabend-Datei, ob dein Einschub darin steht. Steht er dort, hat das Programm die geänderte Datei noch nicht geladen. Sag ihm dann, dass die Sicherung ab dem nächsten Start von VS Code oder der Claude-App mitläuft und er beim nächsten echten Feierabend auf die Zeile achtet. **Erst jetzt darf er zurück auf Auto.**

### 9. Übersicht und was er wissen muss

Ergänz die Übersicht aus Etappe 6, Schritt 1 um die neuen Dateien außerhalb des Arbeitsordners: das Skript in `<HOME>/.claude/scripts/`, den Ordner `<HOME>/.claude/ki-system-sync/` mit den drei Listen (nach jedem Lauf dazu `hochladen.txt`, `ausgelassen.txt` und `status.txt` mit dem letzten Ergebnis) und die Git-Ablage `<HOME>/.ki-system.git`, die er nicht löschen darf.

Dann sag ihm diese vier Dinge, je in einem Satz:

1. **Hochgeladen werden nur Textdateien** (`.md` und `.txt`) aus den Ordnern in `ordner.txt`. Bilder, PDFs und alles andere sichert weiter nur das Backup.
2. **Einen Namen nachtragen** geht jederzeit mit „Nimm X auf die Namensliste“. Beim nächsten `/feierabend` verschwinden die betroffenen Dateien aus dem aktuellen Stand auf GitHub.
3. **Was bleibt als Risiko:** Ein Name, der nicht auf der Liste steht, geht mit hoch. Und GitHub behält jede frühere Fassung. Ging einmal etwas hoch, das dort nicht hingehört, reicht das Nachtragen nicht. Dann legt er das Repo mit Viktor neu an.
4. **Es ist eine Einbahnstraße.** Was er auf GitHub ändert, kommt nicht zurück auf den Rechner. Er bearbeitet dort nichts, sonst lehnt GitHub den nächsten Upload ab, und `/feierabend` meldet das.

Danach geht es mit Etappe 6, Schritt 10 weiter.
