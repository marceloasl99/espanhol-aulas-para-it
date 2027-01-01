#!/usr/bin/env python3
"""Monta as 4 vozes de referência em vozes/qwen/ a partir das gravações do Gemini. Roda no notebook.

    python colab/referencias.py

Os trechos são frases completas, cortadas em pausas. Listas de palavras soltas, que existem nas
amostras originais, atrapalham a imitação. O texto de cada referência tem de ser o que se ouve nela.
"""
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VOZES = RAIZ / "vozes" / "qwen"

# nome: (gravação de origem, trechos em segundos ou None para inteira, texto falado)
REFERENCIAS = {
    "narrador": ("audios/amostras-narrador/feminina-3.wav", None,
                 "Olá, esta é a aula um do curso de espanhol para profissionais de tecnologia e automação. "
                 "Você só precisa ouvir, e repetir em voz alta quando eu pedir."),
    "lucia": ("audios/amostras/voz-2-lucia.mp3", [(0, 4.28), (11.55, 17.09)],
              "Hola, yo soy Lucía, soy de Buenos Aires. Yo vivo acá cerca, en la calle Bolívar. "
              "Ya tenés la llave de la oficina."),
    "martin": ("audios/amostras/voz-3-martin.mp3", [(0, 10.6)],
               "Hola, yo soy Martín, soy de Rosario, no, todavía no tengo la llave."),
    "diego": ("audios/amostras/voz-4-diego.mp3", [(0, 5.9), (17.0, 24.47)],
              "Hola, yo soy Diego, soy de Madrid. Vivo en la calle Mayor, en el centro de la ciudad, "
              "hoy llueve mucho."),
}


def montar(origem, destino, trechos):
    if trechos:
        partes = "".join(f"[0]atrim={i}:{f},asetpts=PTS-STARTPTS[p{k}];" for k, (i, f) in enumerate(trechos))
        partes += "".join(f"[p{k}]" for k in range(len(trechos))) + f"concat=n={len(trechos)}:v=0:a=1,apad=pad_dur=0.5[o]"
        filtro = ["-filter_complex", partes, "-map", "[o]"]
    else:
        filtro = ["-af", "apad=pad_dur=0.5"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(origem), *filtro, "-ac", "1", "-ar", "24000",
                    "-sample_fmt", "s16", str(destino)], check=True)


if __name__ == "__main__":
    for nome, (origem, trechos, texto) in REFERENCIAS.items():
        montar(RAIZ / origem, VOZES / f"{nome}.wav", trechos)
        (VOZES / f"{nome}.txt").write_text(texto, encoding="utf-8", newline="\n")
        print(f"{nome}: {(VOZES / f'{nome}.wav').stat().st_size / 48000:.1f} s")
