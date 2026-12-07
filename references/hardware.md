# Hardware and backends

| Backend | Runs on | Status | Notes |
|---|---|---|---|
| `cpu` | Any x86-64 Linux CPU (official LiteRT build) | Tested | Default. Public weights, no Hugging Face account needed. Each file reloads the model (about 1 s). |
| `xpu` | Intel GPU on Linux (PyTorch XPU, fp16) | Experimental | Tested on one Intel Core Ultra 5 (Panther Lake) laptop. Gated weights, larger downloads. The model loads once per request (10–45 s for Small, depending on disk cache), then each file is fast. Agent sandboxes may hide the GPU (see troubleshooting). |
| NVIDIA, Apple Silicon, Windows | — | Not supported yet | Use `cpu` on Linux. Upstream has TensorRT (NVIDIA) and MLX (Apple) builds; this skill does not drive them yet. |

## Measured speed (one laptop, Intel Core Ultra 5, 8 sampling steps)

Generation time only, model already loaded:

| | CPU | Intel GPU fp32 | Intel GPU fp16 |
|---|---|---|---|
| Small music, 30 s | ~20 s | ~7 s | ~2 s |
| Medium music, 30 s | ~50 s | ~55 s | ~30 s |

The `xpu` backend always uses fp16; fp16 and fp32 sounded the same in listening tests.

## Disk and memory (approximate)

| | CPU | Intel GPU |
|---|---|---|
| Small SFX + Small music weights | ~2 GB | ~7 GB (each PyTorch repo includes its own text encoder) |
| Medium weights | +3 GB | +10.5 GB |
| Python environment | small | several GB (PyTorch XPU) |
| Memory while generating (fp16) | — | Small ~2.3 GB, Medium ~9.3 GB |

`setup` (without `--yes`) shows the exact download list for your choice.

## Where things are stored
- Runtime (official code, Python environments, state): `~/.local/share/stable-audio-skill` (override with `STABLE_AUDIO_HOME`).
- Model weights: the Hugging Face cache (`~/.cache/huggingface`, override with `HF_HOME`).
- Generated audio: `./stable-audio-output/` in the folder you run the agent from.
