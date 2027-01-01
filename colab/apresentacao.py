"""Apresentação das quatro vozes, para aprovação antes de gerar o curso.

A narradora usa o Kokoro (voz brasileira pf_dora, escolhida em 01/01/2027). Lucía, Martín e Diego usam o
Qwen3-TTS com as referências de vozes/qwen/. Variáveis: RAIZ, VOZES, SAIDA e KOKORO (pasta com o pacote
kokoro-onnx instalado com `pip install --target`).
"""
import os
import subprocess
import sys
import urllib.request
from pathlib import Path

import numpy
import soundfile
import torch
from qwen_tts import Qwen3TTSModel
from transformers import pipeline

RAIZ = Path(os.environ["RAIZ"])
VOZES = Path(os.environ["VOZES"])
SAIDA = Path(os.environ["SAIDA"])
KOKORO = Path(os.environ["KOKORO"])
SAIDA.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(RAIZ / "tools"))
import audio                                                                              # noqa: E402

FALAS = [
    ("1-narradora", "NARRADOR",
     "Oi! Eu sou a Dora, a narradora do curso. Vou explicar cada assunto em português, com calma e sem pressa. "
     "Quando for a sua vez, eu aviso, e você repete em voz alta o que acabou de ouvir. Agora, conheça os outros três."),
    ("2-lucia", "LUCÍA",
     "Hola, me llamo Lucía y soy de Buenos Aires. Trabajo en el área de redes de una planta industrial. "
     "Si vos querés, mañana te muestro cómo revisamos las alarmas antes de empezar el turno."),
    ("3-martin", "MARTÍN",
     "Buen día, me llamo Martín y soy de Rosario. Me ocupo de la automatización de la línea de producción. "
     "Che, cuando tengas un rato, tomamos un café y miramos juntos el tablero de control."),
    ("4-diego", "DIEGO",
     "Hola, me llamo Diego y soy de Madrid. Me dedico a la ciberseguridad y reviso el cortafuegos de la oficina. "
     "Si os parece bien, esta tarde hacemos una videollamada y lo vemos juntos."),
]

# ------------------------------------------------------------ narradora (Kokoro, em um processo separado)
base = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0"
for arquivo in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
    if not (SAIDA.parent / arquivo).exists():
        urllib.request.urlretrieve(f"{base}/{arquivo}", SAIDA.parent / arquivo)
(SAIDA / "narradora.txt").write_text(FALAS[0][2], encoding="utf-8")
codigo = """
import sys, soundfile
from kokoro_onnx import Kokoro
modelo, vozes, texto, saida = sys.argv[1:5]
onda, taxa = Kokoro(modelo, vozes).create(open(texto, encoding="utf-8").read(), voice="pf_dora", speed=1.0, lang="pt-br")
soundfile.write(saida, onda, taxa)
"""
subprocess.run([sys.executable, "-c", codigo, str(SAIDA.parent / "kokoro-v1.0.onnx"),
                str(SAIDA.parent / "voices-v1.0.bin"), str(SAIDA / "narradora.txt"), str(SAIDA / "narradora.wav")],
               env={**os.environ, "PYTHONPATH": str(KOKORO)}, check=True)

# ------------------------------------------------------------ vozes em espanhol (Qwen) e conferência
ouvir = pipeline("automatic-speech-recognition", model=audio.OUVINTES["turbo"], device="cuda:0", dtype=torch.float16)
modelo = Qwen3TTSModel.from_pretrained(audio.QWEN_BASE["1.7B"], device_map="cuda:0", dtype=torch.float32)
lexico = audio.ler_lexico(RAIZ)


def nota_de(onda, taxa, textos, idioma):
    ouvido = ouvir({"raw": onda.copy(), "sampling_rate": taxa}, return_timestamps=True,
                   generate_kwargs={"language": idioma, "task": "transcribe"})["text"]
    return max(audio.semelhanca(t, ouvido) for t in textos)


def falar_espanhol(voz, texto):
    nome, idioma = audio.VOZES_QWEN[voz][0], audio.VOZES_QWEN[voz][1]
    prompt = modelo.create_voice_clone_prompt(
        ref_audio=str(VOZES / f"{nome}.wav"), ref_text=(VOZES / f"{nome}.txt").read_text(encoding="utf-8").strip())
    falado = audio.aplicar_lexico(texto, lexico, voz)
    melhor = None
    for tentativa in (1, 2, 3, 4):
        ondas, taxa = modelo.generate_voice_clone(text=[falado], language=[idioma], voice_clone_prompt=prompt,
                                                  max_new_tokens=int(12.5 * (len(falado) / 5 + 8)))
        onda = ondas[0].astype("float32")
        nota = nota_de(onda, taxa, (texto, falado), idioma)
        normal = audio.duracao_normal(len(falado), len(onda) / taxa)
        if melhor is None or (normal, nota) > melhor[:2]:
            melhor = (normal, nota, onda, taxa, tentativa)
        if normal and nota >= 0.9:
            break
    normal, nota, onda, taxa, tentativa = melhor
    return onda, taxa, nota, tentativa, normal


def gravar(nome, onda, taxa):
    soundfile.write(str(SAIDA / "tmp.wav"), onda, taxa)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(SAIDA / "tmp.wav"), "-af",
                    "loudnorm=I=-19:TP=-1.5:LRA=11", "-ac", "1", "-ar", "44100", "-b:a", "128k",
                    str(SAIDA / f"{nome}.mp3")], check=True)


partes = []
for nome, voz, texto in FALAS:
    if voz == "NARRADOR":
        onda, taxa = soundfile.read(str(SAIDA / "narradora.wav"), dtype="float32")
        nota, tentativa, normal = nota_de(onda, taxa, (texto,), "portuguese"), 1, True
    else:
        onda, taxa, nota, tentativa, normal = falar_espanhol(voz, texto)
    print(f"FALA {voz}: {len(onda) / taxa:.1f} s, {nota:.0%}, {tentativa}a tentativa"
          f"{'' if normal and nota >= 0.9 else ' REVISAR'}", flush=True)
    nivel = float(numpy.sqrt(numpy.mean(onda ** 2))) or 1.0
    onda = numpy.clip(onda * (0.089 / nivel), -0.98, 0.98)                # mesmo volume nas quatro vozes
    gravar(nome, onda, taxa)
    partes += [onda, numpy.zeros(int(taxa * 0.6), dtype="float32")]
junto = numpy.concatenate(partes[:-1])                                    # Kokoro e Qwen saem em 24 kHz
gravar("apresentacao", junto, taxa)
print(f"PRONTA apresentacao.mp3 ({len(junto) / taxa:.0f} s)", flush=True)
for sobra in ("tmp.wav", "narradora.wav", "narradora.txt"):
    (SAIDA / sobra).unlink()
