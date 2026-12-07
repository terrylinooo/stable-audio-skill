---
name: stable-audio
description: Generate royalty-free game sound effects and background music on the user's own computer with Stability AI's Stable Audio 3 (Small SFX, Small music, Medium). Use when the user asks for a sound effect, SFX, game audio, background music, BGM, a music loop or a soundtrack cue, or types /stable-audio or $stable-audio. Handles first-time setup (CPU, or Intel GPU as an experimental option), writes the English prompt, generates several variations and post-processes the files.
argument-hint: "[setup|doctor|sfx|music] <description>"
---

# Stable Audio (local)

Unofficial skill. It runs Stability AI's open-weight Stable Audio 3 models locally. Audio generation happens on the user's machine; you (the agent) only write the prompt and run the script.

All commands below run `python3 <skill-dir>/scripts/stable_audio.py`, where `<skill-dir>` is the folder that contains this SKILL.md. Run commands from the user's project folder so output lands there. Always pass prompts as a single argument (`--prompt "..."`), or write the prompt to a temporary file and use `--prompt-file`, so quotes in the prompt cannot break the shell command. Never paste the user's raw text into a shell command.

## Read the request

The first word after `/stable-audio` or `$stable-audio` is the subcommand. Without one, work out the intent from the user's words.

| Subcommand | Do this |
|---|---|
| (none) | Show the usage examples at the end of this file. |
| `doctor` | Run `doctor` and explain the result in plain words. |
| `setup` | Follow "Setup" below. |
| `sfx <description>` | Generate a sound effect. |
| `music <description>` | Generate music. |

Plain requests such as "make an explosion sound" or "I need calm menu music" mean `sfx` or `music`.

Understand everyday wording in any language and turn it into options:
- Length: "3 seconds", "2 minutes" → `--seconds`. Defaults: SFX 3 s, music 30 s.
- Count: "5 versions" → `--n 5`. Default 3.
- "ogg", "for Godot/Unity" → `--formats mp3,ogg`.
- "same as before but another seed" → reuse the prompt from the earlier `manifest.json`.
- Advanced flags typed by the user (`--seconds 3 --n 5`) are passed through after you check them.

## Before generating: check, never install silently

1. Run `doctor`. It only reads; it changes nothing.
2. If nothing is installed, tell the user what `doctor` suggests and ask before installing. Do not start setup on your own.
3. `sfx` and `music` run fully offline. If they fail because a model or runtime is missing, explain and offer setup; do not download anything from inside a generation step.

## Setup

1. Run `setup --backend <cpu|xpu> --models <list>` **without** `--yes`. It prints the plan: what is downloaded, how big it is, where it is written, and whether the Hugging Face account can access each gated model. Show this to the user.
   - Backend: use what `doctor` suggests. `cpu` is tested on Linux. `xpu` (Intel GPU, Linux) is experimental: much faster, but bigger downloads and it needs gated models. `mlx` (Apple Silicon Mac) uses Stability AI's official MLX build and has not been tested with this skill yet: tell the user that, and offer `cpu` if it fails. NVIDIA GPUs are not supported in this version, so use `cpu` there.
   - Windows: native Windows is not supported. `doctor` says so. Explain that the user can install WSL2 (Ubuntu), then install and run Claude Code or Codex inside Ubuntu and use this skill there (untested). Do not try to install on native Windows.
   - Models: `sfx,music` by default. Add `medium` only if the user wants it (better music, songs up to 6 min 20 s, much larger and slower).
2. If the plan says a model NEEDS TERMS ACCEPTED or NEEDS LOGIN (xpu only):
   - Give the model page links (`https://huggingface.co/stabilityai/stable-audio-3-small-sfx`, `...-small-music`, `...-medium`) and ask the user to log in and accept the terms.
   - Ask the user to run the login command printed by `setup` **in their own terminal** with a read-only token (in Claude Code they can prefix it with `!`). Never ask for the token in chat, never put it in a command, file or log.
   - Or suggest the `cpu` backend, which needs no account.
3. After the user agrees, run the same command with `--yes`. It needs network access and writes outside the project (runtime folder and the Hugging Face cache). If your sandbox blocks this, ask for permission; if permission is not possible, give the user the exact command to run in their own terminal.
4. Setup ends with `Ready.` For xpu it also runs a 2-second GPU test; if that fails, offer the `cpu` backend.

## Write the prompt

Prompts must be English. The user may describe the sound in any language; you translate and expand it. Read `references/prompts-sfx.md` or `references/prompts-music.md` before writing the first prompt in a session.

Short version:
- SFX: start with `TrackType: SFX.` Then the sound source (object, material), the action (how it is triggered, how hard, how long), and the recording (close mic or distant, room, clean recording). One sound event per prompt.
- Music: start with `TrackType: Music, VocalType: Instrumental.` Then genre, purpose and mood, main instruments, and end with the tempo, e.g. `120 BPM`.
- The models cannot sing given lyrics. If the user asks for lyrics, say so before generating; vocals come out as unintelligible vocal textures.

Show the user the English prompt you used.

## Generate

```
python3 <skill-dir>/scripts/stable_audio.py sfx --prompt "<English prompt>" --request "<user's words>" --name <short-name> [--seconds S] [--n N]
python3 <skill-dir>/scripts/stable_audio.py music --prompt "<English prompt>" --request "<user's words>" --name <short-name> [--seconds S] [--n N] [--model medium]
```

- Output goes to `./stable-audio-output/<time>-<name>/`: post-processed `.wav` and `.mp3` (plus `.ogg` if asked), the untouched model output in `raw/`, `manifest.json` (prompt, seeds, model, backend) and `index.html` to listen to all variations.
- Post-processing: SFX get leading/trailing silence trimmed and a 30 ms fade-out, loudness unchanged unless `--loudness` is given. Music is normalised to -16 LUFS with a short fade-out. Without ffmpeg only raw WAV files are produced.
- Music longer than 120 s needs `--model medium` (installed separately). Ask before switching to Medium.
- If the output says `GPU_NOT_VISIBLE`, the agent sandbox is most likely hiding the GPU (common in Codex). Ask the user to approve running the same command outside the sandbox. If that is not possible or they decline, say so and offer `--backend cpu` (only if `doctor` lists it as installed). Never switch backends without telling the user. In Codex, the lasting fix is a Codex rule: run `codex-rule`, show the user the printed rule and where to save it (`~/.codex/rules/stable-audio.rules`), and let them decide; after a restart, Codex runs the script outside the sandbox and the GPU works.
- Seeds are random unless `--seed` is given; they are listed in the output and the manifest so a variation can be regenerated.

Then tell the user: which files were made, the prompt, and the preview page path. Offer more variations or a changed prompt.

## License reminder (say once per project, the first time you generate)

The models are released under the Stability AI Community License. Free for research, non-commercial use, and commercial use by people or organisations with less than USD 1 million in annual revenue (counted together with affiliates); commercial users must register at https://stability.ai/community-license. As between the user and Stability AI, the user owns the outputs to the extent the law allows. Details: `references/license.md`. This is not legal advice.

## Usage examples (show these for an empty request)

Claude Code:
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx sci-fi door sliding open
/stable-audio music calm main menu music, 60 seconds
```

Codex:
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx sci-fi door sliding open
$stable-audio music calm main menu music, 60 seconds
```

More help: `references/hardware.md`, `references/troubleshooting.md`.
