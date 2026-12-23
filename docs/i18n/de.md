<!-- Made by scripts/build.py from packaging/i18n/de.txt: edit that file -->
<p align="center"><img src="../../assets/cover-en.png" alt="taskoutfit" width="100%"></p>

<h1 align="center">taskoutfit</h1>

<p align="center"><b>Eine Qualitätsebene für KI-Assistenten. Sie klärt die Aufgabe, wendet die Regeln des passenden Berufs an und prüft das Ergebnis, bevor es als fertig gemeldet wird.</b></p>

<p align="center" id="languages">
<a href="../../README.md">English</a> · <a href="../../docs/i18n/uk.md">Українська</a> · <a href="../../README.ru.md">Русский</a> · <a href="../../docs/i18n/zh.md">简体中文</a> · <a href="../../docs/i18n/es.md">Español</a> · <a href="../../docs/i18n/pt.md">Português (Brasil)</a> · <a href="../../docs/i18n/fr.md">Français</a> · <b>Deutsch</b> · <a href="../../docs/i18n/ja.md">日本語</a> · <a href="../../docs/i18n/ko.md">한국어</a> · <a href="../../docs/i18n/hi.md">हिन्दी</a> · <a href="../../docs/i18n/it.md">Italiano</a>
</p>

<p align="center"><sub>Übersetzung des Wesentlichen. Die vollständige und aktuelle Fassung: <a href="../../README.md">English</a></sub></p>

## Installation

**Eine Nachricht an Ihre KI.** Kopieren Sie diesen Text und senden Sie ihn an das KI-Programm, das Sie verwenden. Es erkennt, in welchem Programm es läuft, installiert das Plugin und richtet es ein. Das Programm kann Sie bitten, seine Befehle zu genehmigen.

```text
Installiere taskoutfit für mich und richte es ein: https://github.com/rettargatted/taskoutfit
Lies https://raw.githubusercontent.com/rettargatted/taskoutfit/main/INSTALL.md und folge dem Abschnitt für das Programm, in dem du läufst.
Führe alle Schritte selbst aus, wähle die empfohlenen Einstellungen und prüfe das Ergebnis. Wende dich nur an mich, wenn es ohne mich nicht geht.
Lass meine Einstellungen, Dateien und anderen Plugins unverändert.
Wenn du keinen Zugriff auf meinen Computer hast, lässt sich nichts installieren. Sage das in einem Satz, nenne Claude Code, Codex und Gemini CLI als Programme, in denen diese Nachricht alles installiert, und befolge ab jetzt in diesem Chat die Regeln von dieser Seite.
Wenn sich auch die Seite nicht öffnen lässt, befolge ab jetzt in diesem Chat diese Regeln: Beurteile eine Anfrage nach ihrem Ziel, prüfe Fakten, berechne Zahlen, vergleiche das Ergebnis mit der Anfrage und nenne, was nicht geprüft wurde.
```

Ein Chat auf einer Website kann keine Programme installieren. Dort wendet derselbe Text die Regeln auf den aktuellen Chat an.

## Manuelle Installation

Für die eigene Installation öffnen Sie den passenden Abschnitt. Öffnen Sie danach einen neuen Chat.

<details>
<summary><b>Claude Code</b></summary>

Führen Sie den Befehl in einem Terminal aus und öffnen Sie einen neuen Chat. Mit der ersten Nachricht beginnt eine kurze Einrichtung.

```bash
claude plugin install taskoutfit --marketplace rettargatted/taskoutfit
```

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

Im Terminal ausführen:

```bash
copilot plugin marketplace add rettargatted/taskoutfit
copilot plugin install taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>VS Code</b></summary>

Öffnen Sie die Befehlspalette, wählen Sie **Chat: Install Plugin from Source** und geben Sie diese Adresse ein:

```
https://github.com/rettargatted/taskoutfit
```

</details>

<details>
<summary><b>Codex</b></summary>

Im Terminal ausführen, dann in Codex `/hooks` eingeben und die Hooks von taskoutfit genehmigen:

```bash
codex plugin marketplace add rettargatted/taskoutfit
codex plugin add taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>Gemini CLI</b></summary>

Im Terminal ausführen und die Installation bestätigen, wenn das Programm danach fragt:

```bash
gemini extensions install https://github.com/rettargatted/taskoutfit --ref gemini
```

</details>

<details>
<summary><b>Cursor</b></summary>

Im Terminal ausführen, dann Cursor neu starten:

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
mkdir -p ~/.cursor/plugins/local
cp -R ~/taskoutfit/plugin ~/.cursor/plugins/local/taskoutfit
```

</details>

<details>
<summary><b>OpenCode</b></summary>

Im Terminal ausführen:

```bash
opencode plugin add 'github:rettargatted/taskoutfit::path:plugin'
```

</details>

<details>
<summary><b>Qwen Code</b></summary>

Im Terminal ausführen und die Installation bestätigen, wenn das Programm danach fragt:

```bash
git clone -b qwen https://github.com/rettargatted/taskoutfit ~/taskoutfit-qwen
qwen extensions install ~/taskoutfit-qwen
```

</details>

<details>
<summary><b>Factory Droid</b></summary>

Im Terminal ausführen:

```bash
droid plugin marketplace add https://github.com/rettargatted/taskoutfit
droid plugin install taskoutfit@taskoutfit --scope user
```

</details>

<details>
<summary><b>Google Antigravity</b></summary>

Im Terminal ausführen und die Installation bestätigen, wenn das Programm danach fragt:

```bash
git clone -b antigravity https://github.com/rettargatted/taskoutfit ~/taskoutfit-antigravity
agy plugin install ~/taskoutfit-antigravity
```

</details>

<details>
<summary><b>Mehrere Programme auf einmal, nur als Text</b></summary>

Das Installationsprogramm fügt die Regeln und Skills den gefundenen Programmen hinzu, ohne selbstständig laufenden Code. Es zeigt jede geplante Änderung und fährt erst nach Ihrer Bestätigung fort.

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/install.py
```

</details>

<details>
<summary><b>Chats auf Websites: ChatGPT, Gemini, Claude</b></summary>

Die Befehle legen den Ordner `taskoutfit-for-chats` an, mit knappen Regeln für die Einstellungen des Chats und Skills zum Hochladen, sofern der Dienst dies unterstützt.

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/scripts/setup.py chat ~
```

</details>

Umfang und Status jedes Plugins: [PLUGINS](../PLUGINS.md)

Voraussetzung: Python 3.9 oder neuer. Keine weiteren Abhängigkeiten.

## Der Unterschied in der Praxis

| Anfrage | Häufiges Ergebnis ohne Regeln | Mit taskoutfit |
|---|---|---|
| „Mach eine Seite für unser Café“ | Die Seite entsteht sofort, mit erfundenen Preisen und ohne Prüfung auf dem Handy | Zuerst werden Zielgruppe, Inhalt und Abnahmekriterien festgelegt. Die Seite wird in Handy- und Computerbreite geprüft, fehlende Angaben werden aufgelistet |
| „Geht immer noch nicht“ | Die nächste Vermutung wird ausprobiert | Der Fehler wird nachgestellt, die Ursache ermittelt und behoben und der ursprüngliche Ablauf wiederholt |
| „Preise in Euro, wie schon gesagt“ | Die Vorgabe geht im nächsten Chat verloren | Die Vorgabe wird gespeichert und in späteren Chats angewendet |
| „Was ist der Unterschied zwischen TCP und UDP?“ | Eine Antwort | Eine Antwort, ohne zusätzliche Schritte |

## So funktioniert es

<p align="center"><img src="../../assets/demo-en.gif" alt="So funktioniert es" width="100%"></p>

Jede Anfrage erhält eine von fünf Stufen, je nach Arbeitsumfang und Folgen eines Fehlers. Die Auswahl erfolgt automatisch und braucht keine Befehle. Eine Frage erhält keine zusätzlichen Schritte; eine wichtige Aufgabe erhält Fachregeln und eine unabhängige Prüfung; ein kritisches Projekt erhält ein Pflichtenheft, getrennte Agenten für Ausführung, Prüfung und Test sowie einen dreiköpfigen Rat.

<p align="center"><img src="../../assets/levels-en.png" alt="Fünf Stufen, von der Frage bis zum kritischen Projekt" width="100%"></p>

In Claude Code gibt das Programm die Arbeit zurück, solange eine vorgeschriebene Prüfung fehlt. Die Zahl der Rückgaben ist begrenzt, und nicht erfolgte Prüfungen werden in der Antwort genannt. [HOW-IT-WORKS](../HOW-IT-WORKS.md)

## Berufe und Aufgaben

Regeln für 142 Berufe und Aufgaben, 426 Arbeitsmethoden und 13 ausführliche Standards. Die passenden Regeln werden für jede Anfrage ausgewählt, und nur diese werden geladen; alle anderen belegen keinen Platz im Chat.

<p align="center"><a href="../PROFESSIONS.md"><img src="../../assets/professions-en.png" alt="Berufe und Aufgaben" width="100%"></a></p>

Die Karten zu Gesundheit, Recht, Finanzen und Bau enthalten allgemeine Arbeitsregeln. Sie ersetzen keine zugelassene Fachperson.

## Komponenten

| Komponente | Funktion |
|---|---|
| **checks** | Bestimmt die Prüftiefe für jede Anfrage |
| **briefs** | Baut eine kurze Anfrage zu einem Pflichtenheft aus |
| **professional rules** | Wendet die Standards des passenden Berufs an |
| **corrections** | Speichert Korrekturen des Nutzers und wendet sie später an |
| **working rules** | Verlangt Prüfen statt Vermuten und keine Änderungen über die Anfrage hinaus |
| **planner** | Führt große Projekte über mehrere Chats |
| **prompt writer** | Erstellt Prompts für andere KI-Werkzeuge: Bilder, Video, Stimme und Code |
| **strict check** | Erweiterte Prüfung bei Gesundheit, Geld, Recht und unwiderruflichem Löschen |
| **tool offers** | Empfiehlt ein Werkzeug aus einer geprüften Liste. Installation nur mit Zustimmung |
| **my skills** | Berücksichtigt bereits installierte Skills |
| **model choice** | Weist in Claude Code jeder Anfrage ein passendes Modell zu, nie ein höheres als das für den Chat gewählte |
| **command guard** | Hält einen Befehl, der Arbeit zerstören würde, zurück, bis Sie zustimmen |
| **short output** | Kürzt lange Ausgaben von Tests und Builds. Fehler bleiben vollständig, der ganze Text wird in einer Datei aufbewahrt |
| **continuation** | Hält fest, wo ein Chat aufgehört hat, damit der nächste im selben Ordner weitermachen kann |
| **backups** | Legt wöchentlich eine lokale Kopie der Claude-Einstellungen an |

Schreiben Sie Ihre Anfragen auf Deutsch; die Antworten kommen ebenfalls auf Deutsch. Die Befehle sind in allen Sprachen gleich:

| Nachricht | Wirkung |
|---|---|
| `taskoutfit off briefs` / `taskoutfit on briefs` | Schaltet eine Komponente aus oder ein |
| `taskoutfit off` / `taskoutfit off everywhere` | Setzt taskoutfit in diesem Chat oder in allen Chats aus |
| `taskoutfit 1: …` | Legt die Stufe von Hand fest, von 0 bis 4 |
| `remember: …` | Speichert eine Regel für alle späteren Chats |
| `continue the last chat` | Macht dort weiter, wo der vorige Chat in diesem Ordner aufgehört hat |
| `taskoutfit usage` | Zeigt den Verbrauch der letzten Tage nach Modell und Projekt |
| `taskoutfit status` | Führt einen Selbsttest ohne Modellaufrufe aus |

## Vorhandene Konfiguration

taskoutfit arbeitet mit der vorhandenen Konfiguration zusammen. Auf Wunsch prüft es CLAUDE.md, Regeln und Skills und schlägt Verbesserungen vor. Jede Änderung wird vollständig gezeigt und nur nach Zustimmung vorgenommen; frühere Fassungen bleiben erhalten und lassen sich wiederherstellen.

Für den Umstieg von einem anderen Projekt zeigt eine Tabelle zu zwölf bekannten Projekten, was wodurch ersetzt wird. [SWITCHING](../SWITCHING.md)

## Kompatibilität

| Programm | Status | Modell |
|---|---|---|
| Claude Code | **geprüft** | taskoutfit wählt es für jede Anfrage |
| Gemini CLI | **geprüft** | taskoutfit leitet einfache Fragen von Pro an Flash (experimentell) |
| OpenCode | **geprüft** | taskoutfit leitet einfache Fragen an ein günstigeres Modell desselben Anbieters (experimentell) |
| GitHub Copilot CLI, Codex | **geprüft** | das von Ihnen gewählte Modell |
| VS Code, Cursor, Qwen Code, Google Antigravity, Factory Droid | experimentell | das von Ihnen gewählte Modell |

*Geprüft*: installiert, und das Laden durch das Programm ist bestätigt. *Experimentell*: nach der offiziellen Dokumentation des Programms erstellt und dort noch nicht bestätigt. Erlaubt ein Programm einem Plugin nicht, das Modell zu wechseln, entfällt nur diese Funktion.

## Sicherheit und Datenschutz

- Kein Server, kein Konto, keine Telemetrie, kein Hintergrunddienst
- Es werden keine Passwörter oder Schlüssel verlangt
- Alle Daten liegen lokal und lassen sich vollständig entfernen

[SECURITY](../../SECURITY.md)

## Was kostet es?

taskoutfit ist kostenlos. In einem Claude-Code-Chat mit Opus verbrauchte eine gewöhnliche Anfrage 45 bis 61 % weniger als ohne taskoutfit, weil Sonnet sie beantwortet; eine wichtige verbrauchte 10 bis 14 % mehr, weil eine Prüfung folgt. In einem Chat mit Sonnet verbrauchte eine einfache Frage 82 bis 88 % weniger, weil Haiku sie beantwortet; andere Anfragen sind dort nicht günstiger. [MEASUREMENTS](../MEASUREMENTS.md#cost-since-080)

## Aktualisieren und entfernen

| | Claude Code | Andere Programme |
|---|---|---|
| Aktualisieren | `claude plugin update taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |
| Entfernen | `remove taskoutfit completely`, `claude plugin uninstall taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |

<sub>Ein unabhängiges Projekt ohne Verbindung zu Anthropic oder den Herstellern der anderen Programme. [MIT](../../LICENSE)</sub>
