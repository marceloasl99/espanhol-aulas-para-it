#!/bin/bash
# Amostra da narradora com o Kokoro, voz brasileira pf_dora (licença Apache 2.0). Roda na máquina do Colab.
set -e
cd /content
[ -x venv_k/bin/python ] || python -m venv --without-pip --system-site-packages venv_k
venv_k/bin/python -m pip install -q kokoro-onnx soundfile 2>&1 | grep -v "dependency\|requires" || true
base=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f kokoro-v1.0.onnx ] || curl -sSLO $base/kokoro-v1.0.onnx
[ -f voices-v1.0.bin ] || curl -sSLO $base/voices-v1.0.bin
mkdir -p narradora
venv_k/bin/python - <<'PY'
from pathlib import Path
import soundfile
from kokoro_onnx import Kokoro
texto = Path("/content/texto_narradora.txt").read_text(encoding="utf-8").strip()
k = Kokoro("/content/kokoro-v1.0.onnx", "/content/voices-v1.0.bin")
onda, taxa = k.create(texto, voice="pf_dora", speed=1.0, lang="pt-br")
soundfile.write("/content/narradora/kokoro.wav", onda, taxa)
print(f"PRONTA kokoro {len(onda) / taxa:.1f} s", flush=True)
PY
ffmpeg -y -loglevel error -i narradora/kokoro.wav -af loudnorm=I=-19:TP=-1.5:LRA=11 -ac 1 -ar 44100 -b:a 128k narradora/opcao-A-kokoro.mp3
