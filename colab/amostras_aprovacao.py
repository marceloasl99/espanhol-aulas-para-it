"""Amostras para aprovar as vozes: uma frase de cada uma e uma conversa com as quatro.

Roda na máquina com GPU. No Colab usa /content/vozes_novas e grava em /content/aprovacao/;
as variáveis RAIZ, VOZES e SAIDA trocam esses caminhos. Cada fala é conferida por duração e transcrição, e refeita se falhar.
"""
import os
import subprocess
import sys
from pathlib import Path

import numpy
import soundfile
import torch
from qwen_tts import Qwen3TTSModel
from transformers import pipeline

RAIZ = Path(os.environ.get("RAIZ", "/content/espanhol"))
VOZES = Path(os.environ.get("VOZES", "/content/vozes_novas"))
SAIDA = Path(os.environ.get("SAIDA", "/content/aprovacao"))
SAIDA.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(RAIZ / "tools"))
import audio

SOZINHAS = [
    ("1-narradora", "NARRADOR", "Oi! Eu sou a narradora do curso. Vou explicar cada ponto em português, com calma, "
                                "e avisar quando for a sua vez de repetir em voz alta."),
    ("2-lucia", "LUCÍA", "Hola, soy Lucía y trabajo en el área de redes. Ayer llegué tarde porque llovía mucho. "
                         "¿Vos ya tenés la llave del centro de datos?"),
    ("3-martin", "MARTÍN", "Buen día, soy Martín, de Rosario. Hoy la planta está tranquila. "
                           "Si querés, después revisamos juntos el tablero de control."),
    ("4-diego", "DIEGO", "Hola, soy Diego y trabajo en Madrid. Estoy revisando el cortafuegos de la oficina. "
                         "Cuando quieras, hacemos una videollamada."),
]
CONVERSA = [
    ("NARRADOR", "Agora os quatro juntos: a rede da planta caiu logo cedo."),
    ("LUCÍA", "Martín, ¿viste la alarma? Se cayó la red de la planta."),
    ("MARTÍN", "Sí, la estoy mirando. Che, parece que es el switch principal."),
    ("LUCÍA", "¿Querés que llame a Diego? Él configuró el cortafuegos."),
    ("MARTÍN", "Dale, llamalo ahora, por favor."),
    ("DIEGO", "Hola, chicos. Ya lo he visto. Dadme cinco minutos y os digo algo."),
    ("LUCÍA", "Bárbaro. Mientras tanto, yo les aviso a los de producción."),
    ("DIEGO", "Ya está. Era una actualización pendiente. Probad ahora."),
    ("MARTÍN", "¡Anda perfecto! Gracias, Diego."),
    ("NARRADOR", "Repare como o sotaque de Buenos Aires é diferente do de Madri."),
]

ouvir = pipeline("automatic-speech-recognition", model=audio.OUVINTES["turbo"], device="cuda:0", dtype=torch.float16)
modelo = Qwen3TTSModel.from_pretrained(audio.QWEN_BASE["1.7B"], device_map="cuda:0", dtype=torch.float32)
prompts = {}
for voz in audio.PERSONAGENS:
    nome = audio.VOZES_QWEN[voz][0]
    prompts[voz] = modelo.create_voice_clone_prompt(
        ref_audio=str(VOZES / f"{nome}.wav"), ref_text=(VOZES / f"{nome}.txt").read_text(encoding="utf-8").strip())
lexico = audio.ler_lexico(RAIZ)


def falar(voz, texto):
    falado = audio.aplicar_lexico(texto, lexico, voz)
    idioma = audio.VOZES_QWEN[voz][1]
    melhor = None
    for tentativa in (1, 2, 3, 4):
        ondas, taxa = modelo.generate_voice_clone(text=[falado], language=[idioma], voice_clone_prompt=prompts[voz],
                                                  max_new_tokens=int(12.5 * (len(falado) / 5 + 8)))
        onda = ondas[0].astype("float32")
        ouvido = ouvir({"raw": onda, "sampling_rate": taxa}, return_timestamps=True,
                       generate_kwargs={"language": idioma, "task": "transcribe"})["text"]
        nota = max(audio.semelhanca(texto, ouvido), audio.semelhanca(falado, ouvido))
        normal = audio.duracao_normal(len(falado), len(onda) / taxa)
        if melhor is None or (normal, nota) > (melhor[0], melhor[1]):
            melhor = (normal, nota, onda, tentativa)
        if normal and nota >= 0.9:
            break
    normal, nota, onda, tentativa = melhor
    nivel = float(numpy.sqrt(numpy.mean(onda ** 2))) or 1.0
    print(f"FALA {voz}: {len(onda) / taxa:.1f} s, {nota:.0%}, {tentativa}a tentativa"
          f"{'' if normal and nota >= 0.9 else ' REVISAR: ' + texto[:40]}", flush=True)
    return numpy.clip(onda * (0.089 / nivel), -0.98, 0.98), taxa          # mesmo volume em todas as vozes


def gravar(nome, falas):
    partes = []
    for voz, texto in falas:
        onda, taxa = falar(voz, texto)
        partes += [onda, numpy.zeros(int(taxa * 0.45), dtype="float32")]
    junto = numpy.concatenate(partes[:-1])
    soundfile.write(str(SAIDA / "tmp.wav"), junto, taxa)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(SAIDA / "tmp.wav"), "-af",
                    "loudnorm=I=-19:TP=-1.5:LRA=11", "-ac", "1", "-ar", "44100", "-b:a", "128k",
                    str(SAIDA / f"{nome}.mp3")], check=True)
    print(f"PRONTA {nome}.mp3 ({len(junto) / taxa:.0f} s)", flush=True)


for nome, voz, texto in SOZINHAS:
    gravar(nome, [(voz, texto)])
gravar("5-conversa", CONVERSA)
