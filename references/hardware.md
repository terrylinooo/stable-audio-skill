# Hardware and backends

| Backend | Runs on | Status | Notes |
|---|---|---|---|
| `cpu` | x86-64 Linux CPU (official LiteRT build) | Tested | Default on Linux. Public weights, no Hugging Face account needed. Each file reloads the model (about 1 s). The official build is CPU-portable, so it should also run on macOS and inside WSL2, but this skill has not been tested there. |
| `xpu` | Intel GPU on Linux (PyTorch XPU, fp16) | Experimental | Tested on one Intel Core Ultra 5 (Panther Lake) laptop. Gated weights, larger downloads. The model loads once per request (10–45 s for Small, depending on disk cache), then each file is fast. Agent sandboxes may hide the GPU (see troubleshooting). |
| `mlx` | Apple Silicon Mac (M1 or later), official MLX build | Experimental, untested | Default on Apple Silicon. Public weights, no account needed. Same command line as `cpu`; Medium uses the larger `same-l` decoder. Not yet tested with this skill: if it fails, use `cpu`. |
| Windows | WSL2 (Ubuntu) | Untested | Native Windows is not supported. Install WSL2, then install and run Claude Code or Codex inside Ubuntu and use the `cpu` backend there. |
| NVIDIA | — | Not supported yet | Use `cpu`. Upstream has a TensorRT build; this skill does not drive it yet. |

## Measured speed (one laptop, Intel Core Ultra 5, 8 sampling steps)

Generation time only, model already loaded:

| | CPU | Intel GPU fp32 | Intel GPU fp16 |
|---|---|---|---|
| Small music, 30 s | ~20 s | ~7 s | ~2 s |
| Medium music, 30 s | ~50 s | ~55 s | ~30 s |

The `xpu` backend always uses fp16; fp16 and fp32 sounded the same in listening tests.

## Disk and memory (approximate)

| | CPU | Apple Silicon (MLX) | Intel GPU |
|---|---|---|---|
| Small SFX + Small music weights | ~2 GB | ~2.8 GB | ~7 GB (each PyTorch repo includes its own text encoder) |
| Medium weights | +3 GB | +6.3 GB | +10.5 GB |
| Python environment | small | small | several GB (PyTorch XPU) |
| Memory while generating (fp16) | — | not measured | Small ~2.3 GB, Medium ~9.3 GB |

`setup` (without `--yes`) shows the exact download list for your choice.

## Where things are stored
- Runtime (official code, Python environments, state): `~/.local/share/stable-audio-skill` (override with `STABLE_AUDIO_HOME`).
- Model weights: the Hugging Face cache (`~/.cache/huggingface`, override with `HF_HOME`); MLX weights are kept inside the runtime folder (`upstream/optimized/mlx/models/`).
- Generated audio: `./stable-audio-output/` in the folder you run the agent from.
