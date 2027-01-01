"""Transcreve um áudio com o tempo de cada palavra, em português e em espanhol. Grava um JSON.

    venv/bin/python transcrever.py <audio> <saida.json>
"""
import json, subprocess, sys
import numpy, torch
from transformers import pipeline

pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
onda = numpy.frombuffer(pcm, dtype=numpy.float32)
ouvir = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo", device="cuda:0",
                 dtype=torch.float16, chunk_length_s=28)
saida = {}
for idioma in ("portuguese", "spanish"):
    r = ouvir({"raw": onda.copy(), "sampling_rate": 16000}, return_timestamps="word", batch_size=1,
              generate_kwargs={"language": idioma, "task": "transcribe"})
    saida[idioma] = [(c["text"], c["timestamp"][0], c["timestamp"][1]) for c in r["chunks"]]
    print(idioma, len(saida[idioma]), "palavras", flush=True)
json.dump(saida, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
