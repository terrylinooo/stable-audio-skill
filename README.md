# stable-audio-skill

**English** · [繁體中文](readmes/README.zh-TW.md) · [简体中文](readmes/README.zh-CN.md) · [日本語](readmes/README.ja.md) · [한국어](readmes/README.ko.md) · [Français](readmes/README.fr.md) · [Deutsch](readmes/README.de.md) · [Español](readmes/README.es.md) · [Português](readmes/README.pt-BR.md) · [Italiano](readmes/README.it.md) · [Русский](readmes/README.ru.md) · [Türkçe](readmes/README.tr.md) · [العربية](readmes/README.ar.md) · [Tiếng Việt](readmes/README.vi.md) · [Bahasa Indonesia](readmes/README.id.md)

![stable-audio-skill](assets/cover.webp)

Make game sound effects and background music on your own computer, just by asking your coding agent. This is a skill for **Claude Code** and **OpenAI Codex** that runs Stability AI's open-weight **Stable Audio 3** models locally: it installs them, writes the prompt, generates several variations and cleans up the files.

> Unofficial. Not made by, affiliated with or endorsed by Stability AI. The skill does not include model weights; you download them yourself and accept Stability AI's license.

## Samples made with this skill

Made while testing this skill, exactly as it saved them (sound on).

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · Intel GPU

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · Intel GPU

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · boss fight music, 30 s · Intel GPU

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## Hands-on tests and audio samples

Want to hear what it sounds like before installing? Both articles have the test results and audio you can play in the page:

- Sound effects: [Stable Audio 3 Small SFX hands-on](https://terryl.in/en/blog/stable-audio-3-small-sfx)
- Music, vocals and lyrics, Intel GPU speed-up: [Stable Audio 3 music hands-on](https://terryl.in/en/blog/stable-audio-3-music)

## What it does

- Sound effects (Small SFX) and music (Small, or Medium for longer and richer tracks).
- Describe the sound in any language; the agent writes the English prompt and shows it to you.
- 3 variations per request by default, each with its seed recorded so you can regenerate it.
- Clean files: trimmed silence and short fade-out for SFX, -16 LUFS loudness for music, WAV + MP3 (OGG on request). The untouched model output is kept too.
- A small `index.html` in each output folder to listen to all variations side by side.
- Setup asks first: it shows what will be downloaded, how big it is and where it goes before changing anything. Generation runs offline.

## Install

Claude Code:
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

Codex:
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

Or just tell your agent:
```
Install this skill: https://github.com/terrylinooo/stable-audio-skill
```

For one project only, clone into `.claude/skills/stable-audio` (Claude Code) or `.agents/skills/stable-audio` (Codex) inside the project. Restart the agent if the skill does not show up.

Requirements: Linux x86-64 or an Apple Silicon Mac (Windows via WSL2), Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), and `ffmpeg` for MP3/OGG and post-processing.

## Use

The first call checks your system and offers to install (nothing is installed without your OK).

Claude Code:
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx sci-fi door sliding open
/stable-audio sfx heavy boot footstep on a metal floor, 5 versions
/stable-audio music calm main menu music, 60 seconds
/stable-audio music epic boss fight, ogg for Godot
```

Codex (type `$` instead of `/`, or pick the skill with `/skills`):
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx sci-fi door sliding open
$stable-audio music calm main menu music, 60 seconds
```

### Or just say it

No command needed. Describe the sound in your own words and the agent picks the skill by itself, in Claude Code and in Codex:
```
Make a laser gun shot sound effect for my game
I need 60 seconds of calm music for the main menu
Give me 5 versions of a coin pickup sound, as ogg for Godot
```

| Subcommand | What it does |
|---|---|
| `doctor` | Read-only check of hardware, disk, tools and what is installed |
| `setup` | Shows the install plan, then installs after you agree |
| `sfx` | Generates sound effects (default 3 s, 3 variations) |
| `music` | Generates music (default 30 s, 3 variations; Medium on request) |

Output goes to `./stable-audio-output/<time>-<name>/` in your project.

## Hardware

| Backend | Status | Small music, 30 s |
|---|---|---|
| CPU (official LiteRT build) | Tested on Linux | ~20 s |
| Intel GPU (PyTorch XPU, fp16) | Experimental, tested on one Intel Core Ultra 5 laptop | ~2 s |
| Apple Silicon Mac (official MLX build) | Experimental, untested with this skill | — |
| Windows (WSL2 + CPU) | Untested | — |
| NVIDIA | Not supported yet | — |

Times are generation only, on one laptop. The Intel GPU backend needs larger downloads and Hugging Face access to the gated PyTorch weights. Details: [references/hardware.md](references/hardware.md).

### Mac

On an Apple Silicon Mac (M1 or later), `setup` picks the `mlx` backend, which runs Stability AI's official MLX build on the Mac's GPU. Install `git` and `uv` first (for example `brew install git uv ffmpeg`). The `mlx` backend has not been tested with this skill yet; if it fails, use the CPU backend:
```
/stable-audio setup --backend cpu
```
Intel Macs can try the CPU backend (untested).

### Windows

Native Windows is not supported. Use WSL2 (untested):
1. In PowerShell, run `wsl --install` and restart. This installs Ubuntu.
2. In Ubuntu, install the tools and your agent (Claude Code or Codex):
```
sudo apt update && sudo apt install -y git ffmpeg python3
curl -LsSf https://astral.sh/uv/install.sh | sh
```
3. Install this skill inside Ubuntu with the Linux `git clone` command above, start the agent inside Ubuntu, and use the CPU backend.

### Intel GPU in Codex

Codex's sandbox hides the GPU, so the Intel GPU backend fails inside it by default. Either approve running the command outside the sandbox when Codex asks, or allow it permanently with a Codex rule that covers only this script. Print the rule:
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
Save the output as `~/.codex/rules/stable-audio.rules` and restart Codex. Claude Code does not need this.

## What it cannot do

- Sing lyrics you give it. Vocals come out as unintelligible textures; Chinese lyrics do not work.
- Understand non-English prompts well. The models are documented with English prompts, so the agent writes them in English for you.
- Music longer than 2 minutes with Small (Medium goes up to 6 min 20 s).
- Guarantee seamless loops. Check the loop point before shipping.

## License

- This skill: [MIT](LICENSE).
- Stable Audio 3 models: Stability AI Community License. Free for research, non-commercial use, and commercial use if you and your affiliates make less than USD 1 million a year; commercial users must register at <https://stability.ai/community-license>. You own your outputs as between you and Stability AI, to the extent the law allows. Summary: [references/license.md](references/license.md). Not legal advice.

## More from the author

Articles about AI tools for game development, in 15 languages: <https://terryl.in/en/blog>
