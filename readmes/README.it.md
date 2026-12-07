# stable-audio-skill

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![stable-audio-skill](../assets/cover.webp)

Crea effetti sonori e musica di sottofondo per i tuoi giochi sul tuo computer. Ti basta chiederlo al tuo agente di programmazione. Questa skill per **Claude Code** e **OpenAI Codex** esegue in locale i modelli a pesi aperti **Stable Audio 3** di Stability AI. Installa i modelli, scrive il prompt, genera più varianti e sistema i file.

> Skill non ufficiale, sviluppata in modo indipendente, senza affiliazione con Stability AI né approvazione da parte sua. Scarichi tu i pesi dei modelli e accetti la licenza di Stability AI.

## Esempi creati con questo skill

Generati durante i test di questo skill, così come li ha salvati (attiva l'audio).

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · GPU Intel

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · GPU Intel

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · musica da boss, 30 s · GPU Intel

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## Prove pratiche e campioni audio

Vuoi sentire il risultato prima di installare la skill? Entrambi gli articoli riportano i risultati delle prove e includono campioni audio che puoi ascoltare direttamente nella pagina.

- Effetti sonori · [Stable Audio 3 Small SFX alla prova](https://terryl.in/it/blog/stable-audio-3-small-sfx)
- Musica, voce e testi cantati, accelerazione con GPU Intel · [La generazione musicale di Stable Audio 3 alla prova](https://terryl.in/it/blog/stable-audio-3-music)

## Cosa fa

- Genera effetti sonori (Small SFX) e musica (Small, oppure Medium per brani più lunghi e ricchi).
- Descrivi il suono in qualsiasi lingua. L’agente scrive il prompt in inglese e te lo mostra.
- Genera 3 varianti per richiesta come impostazione predefinita e salva il seed di ciascuna per poterla rigenerare.
- Rifinisce i file audio. Negli effetti sonori taglia i silenzi e applica una breve dissolvenza in uscita. Per la musica porta la loudness a -16 LUFS. Esporta in WAV e MP3 (anche in OGG su richiesta) e conserva l’output originale del modello.
- Crea un piccolo `index.html` in ogni cartella di output per ascoltare e confrontare tutte le varianti.
- Prima di procedere con l’installazione, ti mostra cosa scaricherà, quanto spazio occupa e dove lo salverà, poi chiede conferma. La generazione avviene offline.

## Installazione

Per Claude Code
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

Per Codex
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

In alternativa, chiedilo direttamente al tuo agente.
```
Installa questa skill: https://github.com/terrylinooo/stable-audio-skill
```

Per usarla in un solo progetto, clona il repository nella cartella `.claude/skills/stable-audio` (Claude Code) o `.agents/skills/stable-audio` (Codex) all’interno del progetto. Se la skill non compare, riavvia l’agente.

Servono Linux x86-64 o un Mac con Apple Silicon (su Windows tramite WSL2), Python 3.9 o successivo, `git`, [`uv`](https://docs.astral.sh/uv/) e `ffmpeg` per MP3/OGG e la post-produzione.

## Utilizzo

Al primo avvio la skill controlla il sistema e ti propone l’installazione, che parte solo con il tuo consenso.

Per Claude Code
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx il rumore di una porta scorrevole fantascientifica che si apre
/stable-audio sfx il rumore di un passo con uno stivale pesante su un pavimento metallico, 5 versioni
/stable-audio music musica tranquilla per il menu principale, 60 secondi
/stable-audio music musica epica per uno scontro con un boss, ogg per Godot
```

Per Codex, digita `$` al posto di `/` oppure seleziona la skill con `/skills`.
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx il rumore di una porta scorrevole fantascientifica che si apre
$stable-audio music musica tranquilla per il menu principale, 60 secondi
```

### Oppure chiedilo e basta

Nessun comando necessario. Descrivi il suono con parole tue: sia Claude Code sia Codex scelgono lo skill da soli.
```
Fammi un effetto sonoro di sparo di pistola laser per il mio gioco
Mi servono 60 secondi di musica tranquilla per il menu principale
5 versioni di un suono di moneta raccolta, in ogg per Godot
```

| Sottocomando | Cosa fa |
|---|---|
| `doctor` | Controlla hardware, disco, strumenti e componenti installati in sola lettura |
| `setup` | Mostra il piano di installazione e procede dopo la tua conferma |
| `sfx` | Genera effetti sonori (3 s e 3 varianti per impostazione predefinita) |
| `music` | Genera musica (30 s e 3 varianti per impostazione predefinita, Medium su richiesta) |

I file vengono salvati in `./stable-audio-output/<time>-<name>/` all’interno del progetto.

## Hardware

| Backend | Stato | 30 s di musica con Small |
|---|---|---|
| CPU (build ufficiale LiteRT) | Testato su Linux | ~20 s |
| GPU Intel (PyTorch XPU, fp16) | Sperimentale, testato su un portatile con Intel Core Ultra 5 | ~2 s |
| Mac con Apple Silicon (build ufficiale MLX) | Sperimentale, non ancora testato con questa skill | — |
| Windows (WSL2 + CPU) | Non testato | — |
| NVIDIA | Supporto non ancora disponibile | — |

I tempi si riferiscono alla sola generazione, misurata su un singolo portatile. Il backend per GPU Intel richiede download più pesanti e l’autorizzazione a scaricare i pesi PyTorch da Hugging Face. Per i dettagli, consulta [references/hardware.md](../references/hardware.md) (in inglese).

### Mac

Su un Mac con Apple Silicon (M1 o successivo), `setup` seleziona il backend `mlx`, che esegue la build ufficiale MLX di Stability AI sulla GPU del Mac. Installa prima `git` e `uv` (ad esempio con `brew install git uv ffmpeg`). Il backend `mlx` non è ancora stato testato con questa skill. Se non funziona, usa il backend CPU:
```
/stable-audio setup --backend cpu
```
Sui Mac con processore Intel puoi provare il backend CPU (non testato).

### Windows

L’esecuzione nativa su Windows non è supportata. Usa WSL2 (non testato):
1. In PowerShell, esegui `wsl --install` e riavvia il computer. Il comando installa Ubuntu.
2. In Ubuntu, installa gli strumenti e il tuo agente (Claude Code o Codex):
```
sudo apt update && sudo apt install -y git ffmpeg python3
curl -LsSf https://astral.sh/uv/install.sh | sh
```
3. In Ubuntu, installa questa skill con il comando `git clone` per Linux riportato sopra, poi avvia l’agente sempre in Ubuntu e usa il backend CPU.

### Usare una GPU Intel in Codex

La sandbox di Codex impedisce l’accesso alla GPU, quindi con le impostazioni predefinite il backend per le GPU Intel non funziona al suo interno. Puoi autorizzare l’esecuzione del comando fuori dalla sandbox quando Codex te lo chiede, oppure dare un’autorizzazione permanente con una regola di Codex che vale solo per questo script. Per visualizzare la regola, esegui:
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
Salva l’output in `~/.codex/rules/stable-audio.rules` e riavvia Codex. Questa configurazione non serve in Claude Code.

## Limiti

- Il modello non riesce a cantare un testo che gli fornisci. Le voci generate sono indistinte e le parole incomprensibili. I testi in cinese non funzionano.
- I modelli faticano a interpretare prompt in altre lingue. La documentazione usa prompt in inglese, quindi l’agente li scrive in inglese per te.
- Con Small puoi generare al massimo 2 minuti di musica (con Medium fino a 6 min e 20 s).
- La ripetizione senza stacchi non è garantita. Controlla il punto di giunzione del loop prima della pubblicazione.

## Licenza

- La skill è distribuita con licenza [MIT](../LICENSE).
- I modelli Stable Audio 3 sono distribuiti con la Stability AI Community License. L’uso è gratuito per la ricerca, per gli utilizzi non commerciali e anche per quelli commerciali se il tuo fatturato annuo, sommato a quello delle tue affiliate, è inferiore a 1 milione di dollari USA. Per l’uso commerciale è obbligatorio registrarsi su <https://stability.ai/community-license>. Nei rapporti tra te e Stability AI, i contenuti che generi appartengono a te nei limiti consentiti dalla legge. Trovi una sintesi in [references/license.md](../references/license.md) (in inglese). Queste informazioni non costituiscono un parere legale.

## Altri articoli dell’autore

Articoli sugli strumenti di IA per lo sviluppo di videogiochi, disponibili in 15 lingue, su <https://terryl.in/it/blog>
