"""Prepara as vozes escolhidas, testa a precisão que não entra em repetição e grava uma amostra das 4.

    venv/bin/python vozes_teste.py [precisão]      com a precisão, pula o teste e só grava a amostra

Roda na máquina com GPU. Espera /content/ref-narrador.wav e ref-lucia.mp3, ref-martin.mp3, ref-diego.mp3
(as amostras do Gemini). Sai em /content/vozes_novas/: as 4 referências (.wav e .txt) e amostra-4-vozes.mp3.
"""
import gc, subprocess, sys, time
from pathlib import Path

import numpy, soundfile, torch
from qwen_tts import Qwen3TTSModel
from transformers import pipeline

sys.path.insert(0, "/content/espanhol/tools")
import audio

RAIZ = Path("/content/espanhol")
SAIDA = Path("/content/vozes_novas"); SAIDA.mkdir(exist_ok=True)
FRASE_NARRADOR = ("Olá, esta é a aula um do curso de espanhol para profissionais de tecnologia e automação. "
                  "Você só precisa ouvir, e repetir em voz alta quando eu pedir.")

ouvir = pipeline("automatic-speech-recognition", model=audio.OUVINTES["turbo"], device="cuda:0", dtype=torch.float16)


def transcrever(onda, taxa, idioma):
    return ouvir({"raw": onda.astype("float32"), "sampling_rate": taxa}, return_timestamps=True,
                 generate_kwargs={"language": idioma, "task": "transcribe"})["text"].strip()


def referencia(origem, destino, trechos=None):
    """Monta a referência com os trechos (início, fim) da gravação e meio segundo de silêncio no fim."""
    if trechos:
        partes = "".join(f"[0]atrim={i}:{f},asetpts=PTS-STARTPTS[p{k}];" for k, (i, f) in enumerate(trechos))
        partes += "".join(f"[p{k}]" for k in range(len(trechos))) + f"concat=n={len(trechos)}:v=0:a=1,apad=pad_dur=0.5[o]"
        filtro = ["-filter_complex", partes, "-map", "[o]"]
    else:
        filtro = ["-af", "apad=pad_dur=0.5"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", origem, *filtro,
                    "-ac", "1", "-ar", "24000", "-sample_fmt", "s16", str(destino)], check=True)
    return soundfile.read(str(destino), dtype="float32")


onda, taxa = referencia("/content/ref-narrador.wav", SAIDA / "narrador.wav")
ouvido = transcrever(onda, taxa, "portuguese")
print(f"REF narrador {len(onda) / taxa:.1f} s, confere {audio.semelhanca(FRASE_NARRADOR, ouvido):.0%}: {ouvido}", flush=True)
(SAIDA / "narrador.txt").write_text(FRASE_NARRADOR, encoding="utf-8")

# Só frases completas, cortadas em pausas: as listas de palavras soltas das amostras atrapalham a imitação.
TRECHOS = {"lucia": [(0, 4.28), (11.55, 17.09)], "martin": [(0, 10.6)], "diego": [(0, 5.9), (17.0, 24.47)]}
for nome, trechos in TRECHOS.items():
    onda, taxa = referencia(f"/content/ref-{nome}.mp3", SAIDA / f"{nome}.wav", trechos)
    ouvido = transcrever(onda, taxa, "spanish")
    print(f"REF {nome} {len(onda) / taxa:.1f} s: {ouvido}", flush=True)
    (SAIDA / f"{nome}.txt").write_text(ouvido, encoding="utf-8")

_, itens = audio.ler_roteiro(audio.caminho_roteiro(RAIZ, 1))
lexico = audio.ler_lexico(RAIZ)
falas = [(i[1], i[2], audio.aplicar_lexico(i[3], lexico, i[1])) for i in itens if i[0] == "fala"]


def teste(voz, n=3):
    """As primeiras falas da voz e as mais compridas, que são as que travam."""
    textos = [f[2] for f in falas if f[0] == voz]
    return textos[:n] + sorted(textos, key=len)[-n:]


def carregar(precisao):
    m = Qwen3TTSModel.from_pretrained(audio.QWEN_BASE["1.7B"], device_map="cuda:0", dtype=getattr(torch, precisao))
    prompts = {}
    for voz in audio.PERSONAGENS:
        nome = audio.VOZES_QWEN[voz][0]
        prompts[voz] = m.create_voice_clone_prompt(ref_audio=str(SAIDA / f"{nome}.wav"),
                                                   ref_text=(SAIDA / f"{nome}.txt").read_text(encoding="utf-8").strip())
    return m, prompts


def falar(m, prompts, voz, textos):
    teto = int(12.5 * (max(len(t) for t in textos) / 5 + 8))
    return m.generate_voice_clone(text=textos, language=[audio.VOZES_QWEN[voz][1]] * len(textos),
                                  voice_clone_prompt=prompts[voz], max_new_tokens=teto)


def avaliar(m, prompts, voz, textos, rotulo):
    ruins, fala, inicio = 0, 0.0, time.time()
    for k in range(0, len(textos), 3):
        lote = textos[k:k + 3]
        ondas, taxa = falar(m, prompts, voz, lote)
        for texto, o in zip(lote, ondas):
            seg = len(o) / taxa
            fala += seg
            ouvido = transcrever(o, taxa, audio.VOZES_QWEN[voz][1])
            nota = audio.semelhanca(texto, ouvido)
            boa = audio.duracao_normal(len(texto), seg) and nota >= 0.85
            ruins += not boa
            print(f"FALA {rotulo} {voz}: {seg:.1f} s, {len(texto)} letras, {nota:.0%}{'' if boa else ' RUIM: ' + repr(texto[:40]) + ' ouvido ' + repr(ouvido[:40])}", flush=True)
    print(f"RESUMO {rotulo} {voz}: {ruins} ruim(ns) de {len(textos)}; {fala / (time.time() - inicio):.1f}x o tempo real", flush=True)
    return ruins


escolhida = sys.argv[1] if len(sys.argv) > 1 else None
if escolhida:
    m, prompts = carregar(escolhida)
    for voz in ("LUCÍA", "MARTÍN", "DIEGO"):          # a narradora já passou no teste
        avaliar(m, prompts, voz, teste(voz), escolhida)
for precisao in () if escolhida else ("float32", "bfloat16"):
    m, prompts = carregar(precisao)
    ruins = avaliar(m, prompts, "NARRADOR", teste("NARRADOR"), precisao)
    ruins += avaliar(m, prompts, "LUCÍA", teste("LUCÍA"), precisao)
    if ruins == 0 or precisao == "bfloat16":
        escolhida = precisao
        break
    del m, prompts
    gc.collect(); torch.cuda.empty_cache()

junto = []
for voz, lento, texto in falas[:10]:
    ondas, taxa = falar(m, prompts, voz, [texto])
    dados = audio.salvar_wav_padrao(ondas[0], taxa, audio.RITMO_LENTO if lento else 1.0)
    (SAIDA / "tmp.wav").write_bytes(dados)
    o, taxa = soundfile.read(str(SAIDA / "tmp.wav"), dtype="float32")
    nivel = float(numpy.sqrt(numpy.mean(o ** 2))) or 1.0
    junto += list(numpy.clip(o * (0.089 / nivel), -0.98, 0.98)) + [0.0] * int(taxa * 0.6)     # volume igual
    print(f"AMOSTRA {voz}: {len(o) / taxa:.1f} s, {audio.semelhanca(texto, transcrever(o, taxa, audio.VOZES_QWEN[voz][1])):.0%}", flush=True)
soundfile.write(str(SAIDA / "amostra.wav"), numpy.array(junto, dtype="float32"), taxa)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(SAIDA / "amostra.wav"), "-af", "loudnorm=I=-19:TP=-1.5:LRA=11",
                "-ac", "1", "-ar", "44100", "-b:a", "128k", str(SAIDA / "amostra-4-vozes.mp3")], check=True)
print(f"PRONTA amostra-4-vozes.mp3 ({len(junto) / taxa:.0f} s), precisão {escolhida}", flush=True)
