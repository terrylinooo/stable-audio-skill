"""Runs inside the PyTorch runtime. Loads one model once, then generates every job.

stdin : {"model": "small-music", "device": "xpu", "fp16": true,
         "jobs": [{"prompt": "...", "seconds": 30, "seed": 1, "out": "/abs/path.wav"}, ...]}
stdout: one JSON event per line: {"event": "loaded", "secs": ..} / {"event": "done", "job": {...}}
"""
import json
import sys
import time

import soundfile as sf
import torch
from stable_audio_3 import StableAudioModel


def sync(device):
    if device == "xpu":
        torch.xpu.synchronize()
    elif device == "cuda":
        torch.cuda.synchronize()


def main():
    req = json.load(sys.stdin)
    device = req.get("device", "xpu")
    t0 = time.time()
    # Upstream only enables fp16 on CUDA, so load in fp32 and convert the diffusion model ourselves.
    model = StableAudioModel.from_pretrained(req["model"], device=device, model_half=False)
    if req.get("fp16", True):
        model.model.to(torch.float16)
        model.model_half = True
    sample_size = model.model_config["sample_size"]
    print(json.dumps({"event": "loaded", "secs": round(time.time() - t0, 1)}), flush=True)

    for job in req["jobs"]:
        sync(device)
        t = time.time()
        audio = model.generate(prompt=job["prompt"], duration=job["seconds"], seed=job["seed"],
                               batch_size=1, sample_size=sample_size)
        sync(device)
        sf.write(job["out"], audio[0].float().cpu().numpy().T, model.model.sample_rate)
        print(json.dumps({"event": "done", "job": {**job, "ok": True, "secs": round(time.time() - t, 2)}}), flush=True)


if __name__ == "__main__":
    main()
