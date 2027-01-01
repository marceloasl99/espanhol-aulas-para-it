#!/bin/bash
# Amostras de narradora com o Chatterbox Multilingual (licença MIT), copiando uma voz de referência.
# F = copia audios/amostras-narrador/feminina-3.wav (Gemini); G = copia o narrador do áudio do Instinct.
cd /content
[ -x venv_c/bin/python ] || python -m venv --without-pip --system-site-packages venv_c
venv_c/bin/python -m pip install -q --no-deps chatterbox-tts==0.1.4 > chatterbox-pip.log 2>&1
venv_c/bin/python -m pip install -q "transformers==4.46.3" "diffusers==0.31.0" conformer==0.3.2 s3tokenizer \
    resemble-perth librosa safetensors omegaconf "setuptools<81" soundfile >> chatterbox-pip.log 2>&1 \
    || { echo "ERRO na instalação"; tail -5 chatterbox-pip.log; exit 1; }
mkdir -p narradora
ffmpeg -y -loglevel error -i instinct.ogg -t 11 -ac 1 -ar 24000 ref-instinct.wav
venv_c/bin/python - <<'PY'
import re, subprocess
from pathlib import Path
import numpy, soundfile, torch
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
texto = Path("/content/texto_narradora.txt").read_text(encoding="utf-8").strip()
frases = re.split(r"(?<=[.!?])\s+", texto)
modelo = ChatterboxMultilingualTTS.from_pretrained(device=torch.device("cuda"))
for nome, ref in (("F-copia-feminina3", "/content/feminina-3.wav"), ("G-copia-instinct", "/content/ref-instinct.wav")):
    torch.manual_seed(7)
    partes = []
    for frase in frases:
        onda = modelo.generate(frase, language_id="pt", audio_prompt_path=ref, exaggeration=0.4, cfg_weight=0.5)
        partes += [onda.squeeze(0).cpu().numpy(), numpy.zeros(int(modelo.sr * 0.3), dtype=numpy.float32)]
    tudo = numpy.concatenate(partes)
    soundfile.write("/content/narradora/tmp.wav", tudo, modelo.sr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/content/narradora/tmp.wav", "-af",
                    "loudnorm=I=-19:TP=-1.5:LRA=11", "-ac", "1", "-ar", "44100", "-b:a", "128k",
                    f"/content/narradora/opcao-{nome}.mp3"], check=True)
    print(f"PRONTA opcao-{nome}.mp3 {len(tudo) / modelo.sr:.0f} s", flush=True)
PY
