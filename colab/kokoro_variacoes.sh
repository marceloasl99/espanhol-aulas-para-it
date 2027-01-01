#!/bin/bash
# Variações de narrador com as vozes brasileiras do Kokoro. Rodar depois de kokoro_narradora.sh.
set -e
cd /content
venv_k/bin/python - <<'PY'
from pathlib import Path
import subprocess, soundfile
from kokoro_onnx import Kokoro
texto = Path("/content/texto_narradora.txt").read_text(encoding="utf-8").strip()
k = Kokoro("/content/kokoro-v1.0.onnx", "/content/voices-v1.0.bin")
mistura = k.get_voice_style("pf_dora") * 0.65 + k.get_voice_style("af_heart") * 0.35
for nome, voz, ritmo in (("B-alex-homem", "pm_alex", 1.0), ("C-santa-homem", "pm_santa", 1.0),
                         ("D-dora-calma", "pf_dora", 0.92), ("E-dora-suave", mistura, 0.97)):
    onda, taxa = k.create(texto, voice=voz, speed=ritmo, lang="pt-br")
    soundfile.write("/content/narradora/tmp.wav", onda, taxa)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/content/narradora/tmp.wav", "-af",
                    "loudnorm=I=-19:TP=-1.5:LRA=11", "-ac", "1", "-ar", "44100", "-b:a", "128k",
                    f"/content/narradora/opcao-{nome}.mp3"], check=True)
    print(f"PRONTA opcao-{nome}.mp3 {len(onda) / taxa:.0f} s", flush=True)
PY
