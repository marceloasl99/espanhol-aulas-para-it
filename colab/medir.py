"""Mede velocidade e memória do Qwen3-TTS na GPU com cada precisão.

    venv/bin/python medir.py [precisão[:lote] ...]   (dentro de /content; ex.: float16:16)

Usa as 4 primeiras falas do narrador da Aula 001 e as vozes do projeto.
"""
import sys, time
from pathlib import Path

RAIZ = Path("/content/espanhol")
sys.path.insert(0, str(RAIZ / "tools"))
import audio, torch
from qwen_tts import Qwen3TTSModel

_, itens = audio.ler_roteiro(audio.caminho_roteiro(RAIZ, 1))
textos = [i[3] for i in itens if i[0] == "fala" and i[1] == "NARRADOR"]
ref = RAIZ / "vozes" / "qwen" / "narrador"

for caso in sys.argv[1:] or ["bfloat16", "float16", "float32"]:
    nome, _, n = caso.partition(":")
    n = int(n or 4)
    falas = textos[:n]
    try:
        torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()
        m = Qwen3TTSModel.from_pretrained(audio.QWEN_BASE["1.7B"], device_map="cuda:0", dtype=getattr(torch, nome))
        p = m.create_voice_clone_prompt(ref_audio=f"{ref}.wav", ref_text=Path(f"{ref}.txt").read_text(encoding="utf-8").strip())
        torch.manual_seed(0)
        for rodada in (1, 2):  # a primeira aquece
            t = time.time()
            ondas, sr = m.generate_voice_clone(text=falas, language=["portuguese"] * len(falas),
                                               voice_clone_prompt=p, max_new_tokens=700)
            gasto = time.time() - t
        fala = sum(len(o) for o in ondas) / sr
        print(f"RESULTADO {caso}: {fala:.1f} s de fala em {gasto:.1f} s = {fala / gasto:.2f}x o tempo real; "
              f"pico {torch.cuda.max_memory_allocated() / 2**30:.1f} GB", flush=True)
        del m, p
    except Exception as e:
        print(f"RESULTADO {caso}: FALHOU {type(e).__name__}: {str(e)[:200]}", flush=True)
