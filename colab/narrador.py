"""Cria opções de voz para o narrador e uma amostra de cada uma falando o começo da Aula 001.

    venv/bin/python narrador.py gemini     imita a amostra do Gemini em /content/ref-gemini.mp3
    venv/bin/python narrador.py desenho    cria 3 vozes novas a partir de uma descrição

Saem em /content/narrador/: <nome>.wav e <nome>.txt (a referência) e amostra-<nome>.mp3.
"""
import gc, subprocess, sys
from pathlib import Path

import soundfile, torch
from qwen_tts import Qwen3TTSModel
from transformers import pipeline

SAIDA = Path("/content/narrador"); SAIDA.mkdir(exist_ok=True)
sys.path.insert(0, "/content/espanhol/tools")
import audio

RAIZ = Path("/content/espanhol")
_, itens = audio.ler_roteiro(audio.caminho_roteiro(RAIZ, 1))
FALAS = [i[3] for i in itens if i[0] == "fala" and i[1] == "NARRADOR"][:3]

DESCRICAO = ("Male voice, about 35 years old, native speaker of Brazilian Portuguese with a Sao Paulo accent, "
             "from Brazil, not European Portuguese. Soft-spoken and relaxed, calm conversational tone, "
             "speaks quietly and close to the microphone like a podcast host, gentle, never shouting, "
             "never announcing, medium-low pitch, natural moderate pace.")
FRASE = ("Oi, tudo bem? Eu vou acompanhar você neste curso. A gente vai com calma, um passo de cada vez, "
         "e eu aviso quando for a sua vez de falar.")


def mp3(origem, destino):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(origem), "-af", "loudnorm=I=-19:TP=-1.5:LRA=11",
                    "-ac", "1", "-ar", "44100", "-b:a", "128k", str(destino)], check=True)


def liberar():
    gc.collect(); torch.cuda.empty_cache()


def amostras(nomes):
    """Cada referência lê as mesmas 3 falas. Cada fala é conferida por duração e por transcrição."""
    m = Qwen3TTSModel.from_pretrained(audio.QWEN_BASE["1.7B"], device_map="cuda:0", dtype=torch.float16)
    ouvir = pipeline("automatic-speech-recognition", model=audio.OUVINTES["turbo"], device="cuda:0", dtype=torch.float16)
    for nome in nomes:
        p = m.create_voice_clone_prompt(ref_audio=str(SAIDA / f"{nome}.wav"),
                                        ref_text=(SAIDA / f"{nome}.txt").read_text(encoding="utf-8"))
        junto, ruins = [], 0
        for i, fala in enumerate(FALAS, 1):
            for tentativa in (1, 2, 3):
                ondas, taxa = m.generate_voice_clone(text=[fala], language=["portuguese"],
                                                     voice_clone_prompt=p, max_new_tokens=500)
                onda = ondas[0].astype("float32")
                seg = len(onda) / taxa
                ouvido = ouvir({"raw": onda, "sampling_rate": taxa}, return_timestamps=True,
                               generate_kwargs={"language": "portuguese", "task": "transcribe"})["text"]
                nota = audio.semelhanca(fala, ouvido)
                boa = audio.duracao_normal(len(fala), seg) and nota >= 0.9
                print(f"FALA {nome} {i}: {seg:.1f} s para {len(fala)} letras, semelhança {nota:.0%}, "
                      f"tentativa {tentativa}{'' if boa else ' RUIM'}", flush=True)
                if boa:
                    break
            ruins += not boa
            junto += list(onda) + [0.0] * int(taxa * 0.6)
        soundfile.write(str(SAIDA / "tmp.wav"), junto, taxa)
        mp3(SAIDA / "tmp.wav", SAIDA / f"amostra-{nome}.mp3")
        print(f"PRONTA amostra-{nome}.mp3 ({len(junto) / taxa:.0f} s, {ruins} fala(s) ruim(ns))", flush=True)


# Só a primeira frase da amostra do Gemini, com o texto exato e meio segundo de silêncio no fim.
FRASE_GEMINI = "Olá, esta é a aula um do curso de espanhol para profissionais de tecnologia e automação."

if sys.argv[1] == "gemini":
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-t", "8.5", "-i", "/content/ref-gemini.mp3",
                    "-af", "apad=pad_dur=0.5", "-ac", "1", "-ar", "24000", str(SAIDA / "gemini-2.wav")], check=True)
    (SAIDA / "gemini-2.txt").write_text(FRASE_GEMINI, encoding="utf-8")
    amostras(["gemini-2"])
else:
    m = Qwen3TTSModel.from_pretrained(audio.QWEN_DESENHO, device_map="cuda:0", dtype=torch.float16)
    for i in (1, 2, 3):
        torch.manual_seed(100 + i)
        ondas, taxa = m.generate_voice_design(text=FRASE, language="portuguese", instruct=DESCRICAO,
                                              max_new_tokens=400)
        soundfile.write(str(SAIDA / f"desenho-{i}.wav"), ondas[0], taxa)
        (SAIDA / f"desenho-{i}.txt").write_text(FRASE, encoding="utf-8")
    del m; liberar()
    amostras([f"desenho-{i}" for i in (1, 2, 3)])
