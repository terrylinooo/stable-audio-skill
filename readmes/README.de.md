# stable-audio-skill

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · **Deutsch** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![stable-audio-skill](../assets/cover.webp)

Erstelle Soundeffekte und Hintergrundmusik für deine Spiele auf dem eigenen Rechner, indem du deinen Programmierassistenten darum bittest. Dieser Skill für **Claude Code** und **OpenAI Codex** führt die **Stable Audio 3**-Modelle von Stability AI mit offenen Modellgewichten lokal aus. Er installiert die Modelle, schreibt den Prompt, erzeugt mehrere Varianten und bereitet die Audiodateien auf.

> Inoffizieller Skill. Er wurde weder von Stability AI entwickelt noch von Stability AI unterstützt und steht in keiner Verbindung zum Unternehmen. Die Modellgewichte sind nicht enthalten. Du lädst sie selbst herunter und akzeptierst die Lizenz von Stability AI.

## Beispiele, mit diesem Skill erstellt

Beim Testen dieses Skills erzeugt, unverändert (Ton einschalten).

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · Intel-GPU

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · Intel-GPU

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · Bosskampf-Musik, 30 s · Intel-GPU

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## Praxistests und Hörbeispiele

Möchtest du vor der Installation hören, wie das klingt? Beide Artikel enthalten Testergebnisse und Hörbeispiele, die du direkt im Artikel abspielen kannst.

- Soundeffekte – [Stable Audio 3 Small SFX im Praxistest](https://terryl.in/de/blog/stable-audio-3-small-sfx)
- Musik, Gesang und Liedtexte, Beschleunigung per Intel-GPU – [Musik mit Stable Audio 3 im Praxistest](https://terryl.in/de/blog/stable-audio-3-music)

## Funktionen

- Erzeugt Soundeffekte mit Small SFX und Musik mit Small oder, für längere und klanglich vielfältigere Stücke, mit Medium.
- Beschreibe den gewünschten Klang in einer beliebigen Sprache. Der Assistent schreibt den Prompt auf Englisch und zeigt ihn dir.
- Pro Anfrage entstehen standardmäßig 3 Varianten. Für jede wird der Seed gespeichert, damit du sie erneut erzeugen kannst.
- Bei Soundeffekten wird Stille abgeschnitten und das Ende kurz ausgeblendet. Musik wird auf -16 LUFS normalisiert. Du erhältst WAV- und MP3-Dateien (auf Wunsch auch OGG). Die unveränderte Modellausgabe bleibt erhalten.
- In jedem Ausgabeordner liegt eine kleine `index.html`, über die du die Varianten anhören und vergleichen kannst.
- Vor Änderungen zeigt dir die Einrichtung, was heruntergeladen wird, wie groß die Downloads sind und wo die Dateien landen. Anschließend fragt sie nach deiner Zustimmung. Die Generierung läuft offline.

## Installation

Für Claude Code
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

Für Codex
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

Oder bitte deinen Assistenten direkt um die Installation.
```
Installiere diesen Skill: https://github.com/terrylinooo/stable-audio-skill
```

Soll der Skill nur in einem Projekt verfügbar sein, klone das Repository innerhalb des Projekts nach `.claude/skills/stable-audio` (Claude Code) oder `.agents/skills/stable-audio` (Codex). Wenn der Skill nicht angezeigt wird, starte den Assistenten neu.

Voraussetzungen sind Linux x86-64 oder ein Mac mit Apple Silicon (unter Windows über WSL2), Python ab Version 3.9, `git`, [`uv`](https://docs.astral.sh/uv/) sowie `ffmpeg` für MP3, OGG und die Nachbearbeitung.

## Verwendung

Beim ersten Aufruf prüft der Skill dein System und bietet die Installation an. Installiert wird erst nach deiner Zustimmung.

In Claude Code
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx eine futuristische Schiebetür öffnet sich
/stable-audio sfx ein schwerer Stiefel tritt auf einen Metallboden, 5 Varianten
/stable-audio music ruhige Musik fürs Hauptmenü, 60 Sekunden
/stable-audio music epische Musik für einen Bosskampf, als OGG für Godot
```

In Codex (gib `$` statt `/` ein oder wähle den Skill mit `/skills` aus)
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx eine futuristische Schiebetür öffnet sich
$stable-audio music ruhige Musik fürs Hauptmenü, 60 Sekunden
```

### Oder einfach sagen

Kein Befehl nötig. Beschreibe den Sound in eigenen Worten, Claude Code und Codex wählen den Skill selbst.
```
Mach mir einen Laserpistolen-Schuss als Soundeffekt für mein Spiel
Ich brauche 60 Sekunden ruhige Musik fürs Hauptmenü
5 Varianten eines Münz-Sounds, als ogg für Godot
```

| Unterbefehl | Funktion |
|---|---|
| `doctor` | Prüft Hardware, Datenträger, Werkzeuge und vorhandene Installationen, ohne Änderungen vorzunehmen |
| `setup` | Zeigt den Installationsplan und installiert nach deiner Zustimmung |
| `sfx` | Erzeugt Soundeffekte (standardmäßig 3 s und 3 Varianten) |
| `music` | Erzeugt Musik (standardmäßig 30 s und 3 Varianten, auf Wunsch mit Medium) |

Die Ausgabedateien landen im Projekt unter `./stable-audio-output/<time>-<name>/`.

## Hardware

| Backend | Status | 30 s Musik mit Small |
|---|---|---|
| CPU (offizieller LiteRT-Build) | Unter Linux getestet | ~20 s |
| Intel-GPU (PyTorch XPU, fp16) | Experimentell, auf einem Laptop mit Intel Core Ultra 5 getestet | ~2 s |
| Mac mit Apple Silicon (offizieller MLX-Build) | Experimentell, mit diesem Skill noch nicht getestet | — |
| Windows (WSL2 + CPU) | Nicht getestet | — |
| NVIDIA | Noch nicht unterstützt | — |

Die Zeitangaben beziehen sich allein auf die Generierung auf einem einzelnen Laptop. Das Intel-GPU-Backend erfordert größere Downloads und Zugang zu den zugriffsbeschränkten PyTorch-Modellgewichten auf Hugging Face. Einzelheiten findest du unter [references/hardware.md](../references/hardware.md) (auf Englisch).

### Mac

Auf einem Mac mit Apple Silicon (ab M1) wählt `setup` das Backend `mlx` aus. Es führt den offiziellen MLX-Build von Stability AI auf der GPU des Macs aus. Installiere zuerst `git` und `uv` (zum Beispiel mit `brew install git uv ffmpeg`). Das Backend `mlx` wurde mit diesem Skill noch nicht getestet. Wenn es nicht funktioniert, nutze das CPU-Backend:
```
/stable-audio setup --backend cpu
```
Auf Intel-Macs kannst du das CPU-Backend ausprobieren (nicht getestet).

### Windows

Die native Ausführung unter Windows wird nicht unterstützt. Nutze WSL2 (nicht getestet):
1. Führe in PowerShell `wsl --install` aus und starte den Rechner neu. Der Befehl installiert Ubuntu.
2. Installiere in Ubuntu die benötigten Werkzeuge und deinen Agenten (Claude Code oder Codex):
```
sudo apt update && sudo apt install -y git ffmpeg python3
curl -LsSf https://astral.sh/uv/install.sh | sh
```
3. Installiere den Skill in Ubuntu mit dem obigen `git clone`-Befehl für Linux. Starte den Agenten ebenfalls in Ubuntu und nutze das CPU-Backend.

### Intel-GPU in Codex nutzen

Die Sandbox von Codex hat keinen Zugriff auf die GPU. Deshalb funktioniert das Intel-GPU-Backend dort standardmäßig nicht. Du kannst den Befehl auf Nachfrage außerhalb der Sandbox ausführen lassen oder ihn mit einer Codex-Regel dauerhaft erlauben, die nur für dieses Skript gilt. So gibst du die Regel aus:
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
Speichere die Ausgabe unter `~/.codex/rules/stable-audio.rules` und starte Codex neu. Für Claude Code ist diese Einstellung nicht nötig.

## Grenzen

- Vorgegebene Liedtexte kann das Modell nicht singen. Der Gesang klingt wie ein Klangteppich ohne verständliche Worte. Chinesische Liedtexte funktionieren nicht.
- Prompts in anderen Sprachen als Englisch versteht das Modell schlecht. Die Modelldokumentation verwendet englische Prompts, deshalb formuliert der Assistent sie für dich auf Englisch.
- Mit Small lassen sich höchstens 2 Minuten Musik erzeugen, mit Medium bis zu 6 min 20 s.
- Nahtlose Loops sind nicht garantiert. Prüfe den Übergang, bevor du dein Spiel veröffentlichst.

## Lizenz

- Dieser Skill steht unter der [MIT-Lizenz](../LICENSE).
- Für die Stable Audio 3-Modelle gilt die Stability AI Community License. Die Nutzung für Forschung und nichtkommerzielle Zwecke ist kostenlos. Das gilt auch für die kommerzielle Nutzung, wenn dein Jahresumsatz zusammen mit dem deiner verbundenen Unternehmen unter 1 Million US-Dollar liegt. Für die kommerzielle Nutzung musst du dich unter <https://stability.ai/community-license> registrieren. Im Verhältnis zwischen dir und Stability AI gehören dir die erzeugten Inhalte, soweit das Gesetz dies zulässt. Eine Zusammenfassung findest du unter [references/license.md](../references/license.md) (auf Englisch). Dies ist keine Rechtsberatung.

## Weitere Artikel des Autors

Artikel über KI-Werkzeuge für die Spieleentwicklung findest du in 15 Sprachen unter <https://terryl.in/de/blog>.
