# Troubleshooting

**"NEEDS TERMS ACCEPTED" / 401 / 403 during xpu setup**
The PyTorch weights are gated. Log in to Hugging Face in a browser, open each model page and accept the terms:
https://huggingface.co/stabilityai/stable-audio-3-small-sfx · https://huggingface.co/stabilityai/stable-audio-3-small-music · https://huggingface.co/stabilityai/stable-audio-3-medium
Use the same account for the token. Then run the login command shown by `doctor` in your own terminal and run setup again. Or use `--backend cpu`, which needs no account.

**Downloads are very slow or pause**
Anonymous Hugging Face downloads are rate-limited. Log in (see above) and re-run setup; finished files are not downloaded again.

**"Model 'x' is not installed" / "runtime is missing"**
Generation never downloads. Run `setup --backend <cpu|xpu> --models <x>` and then again with `--yes`.

**xpu GPU test failed**
Driver or PyTorch XPU problem. Use `setup --backend cpu --models sfx,music --yes`; both backends can be installed side by side and `--backend cpu` picks one per request.

**GPU_NOT_VISIBLE / "No XPU devices are available"**
The Intel GPU works in a normal terminal but the agent's sandbox hides it (Codex's Linux sandbox starts with a minimal `/dev` without the GPU). Options:
- Codex, once: approve running the command outside the sandbox when Codex asks.
- Codex, permanently: add a rule. `python3 scripts/stable_audio.py codex-rule` prints it; save it as `~/.codex/rules/stable-audio.rules` and restart Codex. The rule only covers this script.
- Or use `--backend cpu`.

**Out of memory**
Use Small instead of Medium, shorter `--seconds`, or the CPU backend.

**No mp3/ogg, only WAV**
ffmpeg is not installed. Install it and generate again, or convert the WAV files yourself.

**The agent's sandbox blocks setup**
Setup needs network access and writes to `~/.local/share/stable-audio-skill` and the Hugging Face cache. Approve the request, or run the printed `setup ... --yes` command in your own terminal. Generation itself is offline and writes only to `./stable-audio-output/`.

**Lyrics are not sung**
Expected: the models cannot sing given lyrics.
