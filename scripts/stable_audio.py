#!/usr/bin/env python3
"""stable-audio-skill CLI: run Stability AI's Stable Audio 3 on your own computer.

Subcommands
  doctor            Read-only check: hardware, disk, tools, what is installed.
  setup             Show an install plan; with --yes, install the runtime and models.
  sfx / music       Generate sound effects or music (offline, after setup).

Only the Python standard library is used here, so it runs with any python3 >= 3.9.
The heavy work runs inside the runtime's own virtual environments.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import platform
import random
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

SKILL_VERSION = "0.1.0"
SKILL_DIR = Path(__file__).resolve().parent.parent
UPSTREAM_URL = "https://github.com/Stability-AI/stable-audio-3"
UPSTREAM_COMMIT = "790793b"  # tested revision of Stability-AI/stable-audio-3
HOME = Path(os.environ.get("STABLE_AUDIO_HOME", Path.home() / ".local/share/stable-audio-skill")).expanduser()
UPSTREAM = HOME / "upstream"
TFLITE = UPSTREAM / "optimized" / "tflite"
MLX = UPSTREAM / "optimized" / "mlx"  # Apple Silicon (experimental, untested by the author)
TORCH_VENV = HOME / "venv-torch"
STATE = HOME / "state.json"

# model key -> names used by each backend
MODELS = {
    "sfx": {"kind": "sfx", "tflite": "sm-sfx", "torch": "small-sfx", "hf": "stabilityai/stable-audio-3-small-sfx", "max": 120, "mlx_decoder": "same-s"},
    "music": {"kind": "music", "tflite": "sm-music", "torch": "small-music", "hf": "stabilityai/stable-audio-3-small-music", "max": 120, "mlx_decoder": "same-s"},
    "medium": {"kind": "music", "tflite": "medium", "torch": "medium", "hf": "stabilityai/stable-audio-3-medium", "max": 380, "mlx_decoder": "same-l"},
}
TFLITE_REPO = "stabilityai/stable-audio-3-optimized"
DEFAULT_SECONDS = {"sfx": 3.0, "music": 30.0}

# Tested PyTorch stack for Intel GPUs (XPU).
TORCH_INDEX_XPU = "https://download.pytorch.org/whl/xpu"
TORCH_PKGS_XPU = ["torch==2.15.0", "torchaudio"]
TORCH_DEPS = ["einops==0.8.2", "einops-exts==0.0.4", "numpy==2.5.5", "packaging", "safetensors==0.8.0",
              "tqdm", "huggingface-hub==2.6.0", "transformers==5.26.0", "soundfile==0.14.0"]


# ---------------------------------------------------------------- helpers
def say(msg: str = "") -> None:
    print(msg, flush=True)


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, text=True, **kw)


def load_state() -> dict:
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {}


def save_state(st: dict) -> None:
    HOME.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, indent=2))


def hf_token_present() -> bool:
    """True if a Hugging Face token is configured. The token itself is never read into output."""
    if os.environ.get("HF_TOKEN"):
        return True
    hf_home = Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface"))
    return (hf_home / "token").is_file()


def _hf_token() -> str | None:
    if os.environ.get("HF_TOKEN"):
        return os.environ["HF_TOKEN"]
    p = Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface")) / "token"
    return p.read_text().strip() if p.is_file() else None


def hf_get(url: str) -> tuple[int, bytes]:
    req = urllib.request.Request(url)
    tok = _hf_token()
    if tok:
        req.add_header("Authorization", f"Bearer {tok}")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception:
        return 0, b""


def hf_repo_size(repo: str) -> float | None:
    code, body = hf_get(f"https://huggingface.co/api/models/{repo}/tree/main?recursive=true")
    if code != 200:
        return None
    return sum(f.get("size", 0) for f in json.loads(body) if f.get("type") == "file") / 1e9


def hf_access(repo: str) -> str:
    """'ok', 'login' (no token), 'accept' (gated, terms not accepted), 'offline'."""
    code, _ = hf_get(f"https://huggingface.co/{repo}/resolve/main/model_config.json")
    if code == 200:
        return "ok"
    if code == 0:
        return "offline"
    return "login" if not hf_token_present() else "accept"


def login_cmd() -> str:
    """Command the user can run in their own terminal to log in to Hugging Face."""
    for hf in (TORCH_VENV / "bin" / "hf", TFLITE / ".venv" / "bin" / "hf"):
        if hf.exists():
            return f"{hf} auth login"
    if shutil.which("hf"):
        return "hf auth login"
    return "uvx --from huggingface_hub hf auth login"


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (s[:40].strip("-")) or "audio"


# ---------------------------------------------------------------- doctor
def detect() -> dict:
    info: dict = {"os": platform.system(), "arch": platform.machine(), "python": platform.python_version()}
    try:
        info["ram_gb"] = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9, 1)
    except Exception:
        info["ram_gb"] = None
    probe = HOME if HOME.exists() else Path.home()
    info["disk_free_gb"] = round(shutil.disk_usage(probe).free / 1e9, 1)
    info["tools"] = {t: bool(shutil.which(t)) for t in ("git", "uv", "ffmpeg")}

    gpus = []
    if shutil.which("nvidia-smi") and run(["nvidia-smi", "-L"], capture_output=True).returncode == 0:
        gpus.append("nvidia")
    if info["os"] == "Linux":
        for v in Path("/sys/class/drm").glob("card*/device/vendor"):
            if v.read_text().strip() == "0x8086" and "intel" not in gpus:
                gpus.append("intel")
    if info["os"] == "Darwin" and info["arch"] == "arm64":
        gpus.append("apple")
    info["gpus"] = gpus

    if info["os"] == "Windows":
        info["recommended"] = "none"
        info["why"] = ("Native Windows is not supported. Install WSL2 (Ubuntu), then run Claude Code or Codex "
                       "inside Ubuntu and use this skill there (untested).")
    elif "apple" in gpus:
        info["recommended"] = "mlx"
        info["why"] = ("Apple Silicon found. The mlx backend uses Stability AI's official MLX build "
                       "(experimental, not yet tested with this skill). The cpu backend is the fallback.")
    elif "intel" in gpus and info["os"] == "Linux":
        info["recommended"] = "xpu"
        info["why"] = "Intel GPU found. The xpu backend (experimental) was much faster than CPU in testing."
    else:
        info["recommended"] = "cpu"
        info["why"] = ("NVIDIA GPUs are not supported yet, so CPU is used." if "nvidia" in gpus
                       else "No supported GPU found." if info["os"] == "Linux"
                       else "CPU backend (official LiteRT build; macOS untested with this skill).")
    return info


def backends(st: dict) -> dict:
    """{'cpu': [models], 'xpu': [models]} (also reads the old single-backend format)."""
    if "backends" in st:
        return st["backends"]
    return {st["backend"]: st.get("models", [])} if st.get("backend") else {}


def installed() -> dict:
    st = load_state()
    return {"default": st.get("default") or st.get("backend"), "backends": backends(st), "upstream": UPSTREAM.exists(),
            "cpu_runtime": (TFLITE / ".venv").exists(), "mlx_runtime": (MLX / ".venv").exists(), "torch_runtime": (TORCH_VENV / "bin" / "python").exists()}


def cmd_doctor(a) -> int:
    info = detect()
    inst = installed()
    if a.json:
        print(json.dumps({"skill_version": SKILL_VERSION, "home": str(HOME), "system": info, "installed": inst,
                          "hf_token": hf_token_present()}, indent=2))
        return 0
    say(f"stable-audio-skill {SKILL_VERSION}")
    say(f"System     {info['os']} {info['arch']}, RAM {info['ram_gb']} GB, free disk {info['disk_free_gb']} GB")
    say(f"GPU        {', '.join(info['gpus']) or 'none detected'}")
    say("Tools      " + ", ".join(f"{k} {'yes' if v else 'MISSING'}" for k, v in info["tools"].items()))
    say(f"HF token   {'configured' if hf_token_present() else 'not configured (login: ' + login_cmd() + ')'}")
    say(f"Runtime    {HOME}")
    if inst["backends"]:
        for b, ms in inst["backends"].items():
            say(f"Installed  {b}: {', '.join(ms)}" + ("  (default)" if b == inst["default"] else ""))
    else:
        say("Installed  nothing yet. Run setup.")
    say(f"Suggested  {info['recommended']}: {info['why']}")
    return 0


# ---------------------------------------------------------------- setup
def plan(backend: str, models: list[str], online: bool) -> dict:
    p = {"backend": backend, "models": models, "home": str(HOME), "steps": [], "downloads": [], "notes": []}
    p["steps"].append(f"git clone {UPSTREAM_URL} at {UPSTREAM_COMMIT} -> {UPSTREAM}")
    if backend == "cpu":
        p["steps"].append(f"run the official CPU installer (uv venv in {TFLITE / '.venv'})")
        p["downloads"].append({"repo": TFLITE_REPO, "what": "CPU (LiteRT) weights for " + ", ".join(models),
                               "approx_gb": round(0.7 * len(models) + 0.6 + 0.1, 1), "gated": False})
        p["notes"].append("CPU weights are public. Anonymous downloads are rate-limited; `hf auth login` makes them faster.")
    elif backend == "mlx":
        p["steps"].append(f"run the official Apple Silicon (MLX) installer (uv venv in {MLX / '.venv'})")
        # sizes from the public repo: text encoder 0.57 GB, Small DiT 0.92 GB each, same-s codec 0.43 GB,
        # Medium DiT 2.91 GB + same-l codec 3.4 GB
        gb = 0.57 + sum(0.92 for m in models if m != "medium") + (0.43 if any(m != "medium" for m in models) else 0) \
            + (6.31 if "medium" in models else 0)
        p["downloads"].append({"repo": TFLITE_REPO, "what": "MLX weights for " + ", ".join(models),
                               "approx_gb": round(gb, 1), "gated": False})
        p["notes"].append("Experimental: the MLX backend has not been tested with this skill yet. If it fails, use --backend cpu.")
    else:
        p["steps"].append(f"create {TORCH_VENV} with PyTorch for Intel GPU (XPU) and pinned dependencies")
        p["steps"].append("verify the GPU with a 2-second test generation")
        for m in models:
            repo = MODELS[m]["hf"]
            size = hf_repo_size(repo) if online else None
            acc = hf_access(repo) if online else "unknown"
            p["downloads"].append({"repo": repo, "what": f"PyTorch weights ({m})",
                                   "approx_gb": round(size, 2) if size else None, "gated": True, "access": acc})
        p["notes"].append("PyTorch weights are gated: open each model page, log in and accept the terms first.")
        p["notes"].append(f"Log in from your own terminal (read-only token): {login_cmd()}")
        p["notes"].append("Python packages for PyTorch XPU take several GB.")
    p["writes"] = [str(HOME), str(Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface")))]
    return p


def print_plan(p: dict) -> None:
    say(f"Setup plan  backend={p['backend']}  models={', '.join(p['models'])}")
    say("Will write to:")
    for w in p["writes"]:
        say(f"  {w}")
    say("Steps:")
    for s in p["steps"]:
        say(f"  - {s}")
    say("Downloads:")
    for d in p["downloads"]:
        size = f"~{d['approx_gb']} GB" if d.get("approx_gb") else "size unknown"
        acc = d.get("access")
        flag = {"ok": "access OK", "login": "NEEDS LOGIN", "accept": "NEEDS TERMS ACCEPTED", "offline": "could not check"}.get(acc, "")
        say(f"  - {d['repo']}: {d['what']} ({size}) {flag}")
    for n in p["notes"]:
        say(f"Note: {n}")


def ensure_upstream() -> None:
    if (UPSTREAM / ".git").exists():
        return
    HOME.mkdir(parents=True, exist_ok=True)
    UPSTREAM.mkdir(parents=True, exist_ok=True)
    for c in (["git", "init", "-q"], ["git", "remote", "add", "origin", UPSTREAM_URL]):
        run(c, cwd=UPSTREAM, check=True)
    # full SHA is not needed: fetch the branch history shallowly, then check out the pinned commit
    r = run(["git", "fetch", "-q", "--depth", "50", "origin", "main"], cwd=UPSTREAM)
    if r.returncode != 0:
        raise SystemExit("could not download the official code from GitHub (network?)")
    run(["git", "checkout", "-q", UPSTREAM_COMMIT], cwd=UPSTREAM, check=True)


def setup_cpu(models: list[str]) -> None:
    dl = ",".join(MODELS[m]["tflite"] for m in models)
    say(f"Installing CPU runtime and downloading: {dl}")
    r = run(["bash", "install.sh", "-y", "--download", dl], cwd=TFLITE)
    if r.returncode != 0:
        raise SystemExit("CPU installer failed (see output above)")


def setup_mlx(models: list[str]) -> None:
    dl = ",".join(MODELS[m]["tflite"] for m in models)
    say(f"Installing Apple Silicon (MLX) runtime and downloading: {dl}")
    r = run(["bash", "install.sh", "-y", "--download", dl], cwd=MLX)
    if r.returncode != 0:
        raise SystemExit("MLX installer failed (see output above). Try: setup --backend cpu")


def torch_py() -> Path:
    return TORCH_VENV / "bin" / "python"


def setup_xpu(models: list[str]) -> None:
    if not shutil.which("uv"):
        raise SystemExit("uv is required for the xpu backend: https://docs.astral.sh/uv/")
    blocked = [MODELS[m]["hf"] for m in models if hf_access(MODELS[m]["hf"]) != "ok"]
    if blocked:
        say("These models are gated and your Hugging Face account cannot download them yet:")
        for b in blocked:
            say(f"  https://huggingface.co/{b}")
        say(f"Open each page, log in, accept the terms, then run this in your own terminal and retry:\n  {login_cmd()}")
        raise SystemExit(2)
    if not torch_py().exists():
        run(["uv", "venv", "-q", "-p", "3.12", str(TORCH_VENV)], check=True)
    py = str(torch_py())
    run(["uv", "pip", "install", "-q", "-p", py, *TORCH_PKGS_XPU, "--index-url", TORCH_INDEX_XPU], check=True)
    run(["uv", "pip", "install", "-q", "-p", py, *TORCH_DEPS], check=True)
    run(["uv", "pip", "install", "-q", "-p", py, "--no-deps", "-e", str(UPSTREAM)], check=True)
    for m in models:
        say(f"Downloading {MODELS[m]['hf']} ...")
        run([py, "-c", f"from huggingface_hub import snapshot_download as s; s('{MODELS[m]['hf']}')"], check=True)
    say("Testing the GPU with a short generation ...")
    test = HOME / "selftest.wav"
    job = {"model": MODELS[models[0]]["torch"], "device": "xpu", "fp16": True,
           "jobs": [{"prompt": "TrackType: SFX. Short soft click, close mic, clean recording", "seconds": 2, "seed": 1, "out": str(test)}]}
    r = run([py, str(SKILL_DIR / "scripts" / "torch_worker.py")], input=json.dumps(job),
            capture_output=True, env={**os.environ, "HF_HUB_OFFLINE": "1"})
    if r.returncode != 0 or not test.exists():
        say(r.stderr[-2000:])
        raise SystemExit("GPU test failed. Use the CPU backend instead: setup --backend cpu")
    test.unlink()


def cmd_setup(a) -> int:
    info = detect()
    backend = info["recommended"] if a.backend == "auto" else a.backend
    models = [m.strip() for m in a.models.split(",") if m.strip()]
    bad = [m for m in models if m not in MODELS]
    if bad:
        raise SystemExit(f"unknown model(s): {', '.join(bad)} (choose from {', '.join(MODELS)})")
    if info["os"] == "Windows":
        raise SystemExit(info["why"])
    if backend == "none":
        raise SystemExit(info["why"])
    if backend == "mlx" and "apple" not in info["gpus"]:
        raise SystemExit("The mlx backend needs a Mac with Apple Silicon (M1 or later).")
    if backend == "xpu" and "intel" not in info["gpus"]:
        say("Warning: no Intel GPU detected; the xpu backend will probably fail.")
    p = plan(backend, models, online=not a.offline)
    if a.json and not a.yes:
        print(json.dumps(p, indent=2))
        return 0
    print_plan(p)
    if not a.yes:
        say("\nNothing was changed. Re-run with --yes to install.")
        return 0
    for t in ("git",) + (("uv",) if backend in ("xpu", "mlx") else ()):
        if not shutil.which(t):
            raise SystemExit(f"{t} is required")
    ensure_upstream()
    {"cpu": setup_cpu, "mlx": setup_mlx, "xpu": setup_xpu}[backend](models)
    st = load_state()
    bk = backends(st)
    bk[backend] = sorted(set(bk.get(backend, [])) | set(models))
    st = {"default": backend, "backends": bk, "upstream_commit": UPSTREAM_COMMIT,
          "installed_at": dt.datetime.now().isoformat(timespec="seconds"), "skill_version": SKILL_VERSION}
    save_state(st)
    say(f"\nReady. {backend}: {', '.join(bk[backend])} (now the default backend)")
    return 0


# ---------------------------------------------------------------- generate
def gen_cpu(model: str, jobs: list[dict], backend: str = "cpu") -> list[dict]:
    """cpu (LiteRT) and mlx (Apple Silicon) share the same official `sa3` command line."""
    root = MLX if backend == "mlx" else TFLITE
    decoder = MODELS[model]["mlx_decoder"] if backend == "mlx" else "same-s"
    sa3 = root / "sa3"
    env = {**os.environ, "HF_HUB_OFFLINE": "1"}
    res = []
    for j in jobs:
        t0 = dt.datetime.now()
        r = run([str(sa3), "--dit", MODELS[model]["tflite"], "--decoder", decoder, "--prompt", j["prompt"],
                 "--seconds", str(j["seconds"]), "--seed", str(j["seed"]), "--out", j["out"]],
                cwd=root, capture_output=True, stdin=subprocess.DEVNULL, env=env)
        ok = r.returncode == 0 and Path(j["out"]).exists()
        res.append({**j, "ok": ok, "secs": round((dt.datetime.now() - t0).total_seconds(), 2),
                    **({} if ok else {"error": (r.stderr or r.stdout)[-800:]})})
        say(f"  seed {j['seed']}: {'done' if ok else 'FAILED'} ({res[-1]['secs']} s)")
    return res


def gen_torch(model: str, jobs: list[dict]) -> list[dict]:
    payload = {"model": MODELS[model]["torch"], "device": "xpu", "fp16": True, "jobs": jobs}
    p = subprocess.Popen([str(torch_py()), str(SKILL_DIR / "scripts" / "torch_worker.py")], text=True,
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                         env={**os.environ, "HF_HUB_OFFLINE": "1"})
    p.stdin.write(json.dumps(payload))
    p.stdin.close()
    res = []
    for line in p.stdout:
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("event") == "loaded":
            say(f"  model loaded ({ev['secs']} s)")
        elif ev.get("event") == "done":
            res.append(ev["job"])
            say(f"  seed {ev['job']['seed']}: done ({ev['job']['secs']} s)")
    err = p.stderr.read()
    p.wait()
    if "No XPU devices are available" in err or "xpu" in err.lower() and "_xpu_init" in err:
        say("  GPU_NOT_VISIBLE: PyTorch cannot see the Intel GPU. If an agent sandbox runs this command, it is probably\n"
            "  hiding the GPU device: run the same command outside the sandbox, or use --backend cpu.\n"
            "  Codex users can allow it permanently: see `stable_audio.py codex-rule`.")
        err = "GPU_NOT_VISIBLE: " + err
    done = {r["out"] for r in res}
    for j in jobs:
        if j["out"] not in done:
            res.append({**j, "ok": False, "error": err[-800:]})
    return res


def ff(args: list[str]) -> bool:
    return run(["ffmpeg", "-loglevel", "error", "-y", *args], capture_output=True).returncode == 0


def post(kind: str, raw: Path, outdir: Path, stem: str, a) -> dict:
    """Edit and convert one file. The raw model output is always kept."""
    files = {"raw_wav": str(raw.relative_to(outdir))}
    if not shutil.which("ffmpeg") or a.no_post:
        return files
    wav = outdir / f"{stem}.wav"
    if kind == "sfx":
        # trim leading/trailing silence, 30 ms fade-out; keep the original dynamics unless asked
        chain = ("silenceremove=start_periods=1:start_threshold=-50dB,"
                 "areverse,silenceremove=start_periods=1:start_threshold=-50dB,afade=t=in:d=0.03,areverse")
        if a.loudness is not None:
            chain += f",loudnorm=I={a.loudness}:TP=-1.0"
    else:
        lufs = a.loudness if a.loudness is not None else -16
        chain = f"loudnorm=I={lufs}:TP=-1.5:LRA=11,areverse,afade=t=in:d=0.03,areverse"
    if not ff(["-i", str(raw), "-af", chain, "-ar", "44100", str(wav)]):
        return files
    files["wav"] = wav.name
    for fmt in a.formats:
        out = outdir / f"{stem}.{fmt}"
        codec = ["-c:a", "libmp3lame", "-b:a", "192k"] if fmt == "mp3" else ["-c:a", "libvorbis", "-q:a", "6"]
        if ff(["-i", str(wav), *codec, str(out)]):
            files[fmt] = out.name
    return files


def preview_page(outdir: Path, manifest: dict) -> None:
    rows = []
    for it in manifest["items"]:
        src = it["files"].get("mp3") or it["files"].get("wav") or it["files"]["raw_wav"]
        rows.append(f"<tr><td>seed {it['seed']}</td><td><audio controls preload=none src=\"{html.escape(src)}\"></audio></td>"
                    f"<td>{html.escape(src)}</td></tr>")
    page = (f"<!doctype html><meta charset=utf-8><title>{html.escape(manifest['name'])}</title>"
            "<style>body{font:15px system-ui;max-width:900px;margin:2em auto;padding:0 1em}td{padding:6px 10px}"
            "code{background:#f3f3f3;padding:2px 4px}</style>"
            f"<h1>{html.escape(manifest['name'])}</h1>"
            f"<p>{html.escape(manifest['kind'])} · model {html.escape(manifest['model'])} · backend {html.escape(manifest['backend'])}"
            f" · {manifest['seconds']} s</p><p>Prompt: <code>{html.escape(manifest['prompt'])}</code></p>"
            f"<table>{''.join(rows)}</table>"
            "<p><small>Generated locally with Stable Audio 3 (Stability AI Community License). "
            "Sharing this page also shares the prompt.</small></p>")
    (outdir / "index.html").write_text(page)


def cmd_generate(a) -> int:
    kind = a.cmd
    model = a.model or ("sfx" if kind == "sfx" else "music")
    if MODELS[model]["kind"] != kind:
        raise SystemExit(f"model '{model}' cannot make {kind}")
    st = load_state()
    bk = backends(st)
    backend = a.backend or st.get("default") or st.get("backend")
    if not backend:
        raise SystemExit("Not set up yet. Run: setup")
    if model not in bk.get(backend, []):
        raise SystemExit(f"Model '{model}' is not installed. Run: setup --backend {backend} --models {model} --yes")
    runtime = {"cpu": TFLITE / ".venv", "mlx": MLX / ".venv", "xpu": torch_py()}[backend]
    if not runtime.exists():
        raise SystemExit(f"The {backend} runtime is missing. Run setup again.")

    prompt = Path(a.prompt_file).read_text().strip() if a.prompt_file else (a.prompt or "").strip()
    if not prompt:
        raise SystemExit("A prompt is required (--prompt or --prompt-file)")
    seconds = float(a.seconds or DEFAULT_SECONDS[kind])
    if not 0.5 <= seconds <= MODELS[model]["max"]:
        raise SystemExit(f"--seconds must be between 0.5 and {MODELS[model]['max']} for {model}")
    if not 1 <= a.n <= 10:
        raise SystemExit("--n must be between 1 and 10")
    seeds = [a.seed + i for i in range(a.n)] if a.seed is not None else random.sample(range(1, 2**31 - 1), a.n)

    name = slugify(a.name or prompt)
    base = Path(a.out_dir or "stable-audio-output").resolve()
    outdir = base / f"{dt.datetime.now():%Y%m%d-%H%M%S}-{name}"
    while outdir.exists():
        outdir = outdir.with_name(outdir.name + "-x")
    (outdir / "raw").mkdir(parents=True)

    jobs = [{"prompt": prompt, "seconds": seconds, "seed": s, "out": str((outdir / "raw" / f"{name}-seed{s}.wav").resolve())}
            for s in seeds]
    say(f"Generating {a.n} x {seconds:g} s {kind} with {model} on {backend} ...")
    results = gen_torch(model, jobs) if backend == "xpu" else gen_cpu(model, jobs, backend)

    items = []
    for r in sorted(results, key=lambda r: seeds.index(r["seed"])):
        it = {"seed": r["seed"], "ok": r["ok"], "gen_secs": r.get("secs")}
        if r["ok"]:
            it["files"] = post(kind, Path(r["out"]), outdir, f"{name}-seed{r['seed']}", a)
        else:
            it["error"] = r.get("error", "")
        items.append(it)
    manifest = {"skill_version": SKILL_VERSION, "created": dt.datetime.now().isoformat(timespec="seconds"),
                "name": name, "kind": kind, "model": model, "backend": backend,
                "precision": {"xpu": "fp16", "mlx": "f16"}.get(backend, "w8a8"), "upstream_commit": st.get("upstream_commit"),
                "prompt": prompt, "request": a.request or "", "seconds": seconds, "steps": 8,
                "post": {"enabled": not a.no_post and bool(shutil.which("ffmpeg")), "loudness": a.loudness,
                         "formats": a.formats}, "items": items}
    (outdir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    ok = [i for i in items if i["ok"]]
    if ok:
        preview_page(outdir, {**manifest, "items": ok})
    say(f"\n{len(ok)}/{len(items)} done -> {outdir}")
    for i in ok:
        say(f"  seed {i['seed']}: " + ", ".join(v for k, v in i["files"].items() if k != "raw_wav"))
    if ok:
        say(f"  preview: {(outdir / 'index.html').resolve()}")
    if not shutil.which("ffmpeg"):
        say("  (ffmpeg not found: kept the raw WAV files only)")
    return 0 if len(ok) == len(items) else 1


# ---------------------------------------------------------------- codex rule
def cmd_codex_rule(a) -> int:
    """Print a Codex rule that lets this script run outside the sandbox (needed for the GPU). Writes nothing."""
    script = Path(__file__)
    paths = sorted({str(script.resolve()), str(script.absolute())})
    say("# Save as ~/.codex/rules/stable-audio.rules, then restart Codex.")
    say("# Lets Codex run the Stable Audio script outside its sandbox without asking, so it can use the GPU.")
    for pth in paths:
        say("prefix_rule(")
        say(f'    pattern = ["python3", "{pth}"],')
        say('    decision = "allow",')
        say('    justification = "Stable Audio needs the GPU, which the Codex sandbox hides",')
        say(")")
    return 0


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(prog="stable_audio.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("doctor", help="read-only system check")
    d.add_argument("--json", action="store_true")

    s = sub.add_parser("setup", help="show install plan; --yes to install")
    s.add_argument("--backend", choices=["auto", "cpu", "xpu", "mlx"], default="auto")
    s.add_argument("--models", default="sfx,music", help="comma list: sfx, music, medium")
    s.add_argument("--yes", action="store_true", help="actually install")
    s.add_argument("--offline", action="store_true", help="do not query Hugging Face for sizes/access")
    s.add_argument("--json", action="store_true")

    sub.add_parser("codex-rule", help="print a Codex rule so the GPU works inside Codex")

    for kind in ("sfx", "music"):
        g = sub.add_parser(kind, help=f"generate {kind}")
        g.add_argument("--prompt", help="English prompt")
        g.add_argument("--prompt-file", help="file containing the prompt (safer for quotes)")
        g.add_argument("--request", help="the user's original wording, saved in the manifest")
        g.add_argument("--seconds", type=float)
        g.add_argument("--n", type=int, default=3, help="number of variations (seeds)")
        g.add_argument("--seed", type=int, help="first seed; others count up from it")
        g.add_argument("--model", choices=[m for m in MODELS if MODELS[m]["kind"] == kind])
        g.add_argument("--backend", choices=["cpu", "xpu", "mlx"])
        g.add_argument("--name", help="short name for files")
        g.add_argument("--out-dir", help="parent folder (default ./stable-audio-output)")
        g.add_argument("--formats", type=lambda v: [x for x in v.split(",") if x in ("mp3", "ogg")], default=["mp3"],
                       help="extra formats besides WAV: mp3, ogg (default mp3)")
        g.add_argument("--loudness", type=float, help="target LUFS (music default -16; sfx default: unchanged)")
        g.add_argument("--no-post", action="store_true", help="keep raw model output only")

    a = ap.parse_args()
    if a.cmd == "doctor":
        return cmd_doctor(a)
    if a.cmd == "setup":
        return cmd_setup(a)
    if a.cmd == "codex-rule":
        return cmd_codex_rule(a)
    return cmd_generate(a)


if __name__ == "__main__":
    sys.exit(main())
