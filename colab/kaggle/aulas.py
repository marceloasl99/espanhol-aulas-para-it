"""Roda dentro do Kaggle, em 2 placas T4. O enviar.py preenche a linha CONFIG antes de subir.

Cada placa trabalha em uma cópia própria do projeto, com metade das aulas.
Tudo o que precisa voltar para o notebook vai para /kaggle/working.
"""
import glob
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

CONFIG = {}  # __CONFIG__

REPO = "https://github.com/marceloasl99/espanhol-aulas-para-it.git"
TRABALHO = Path("/kaggle/tmp")
SAIDA = Path("/kaggle/working")
IGNORAR = ("flash", "SoX", "sox ", "sourceforge", "path variables", "TensorFlow", "absl", "cpu_feature",
           "AVX", "pad_token", "*****")

entrada = Path(glob.glob("/kaggle/input/**/audio.py", recursive=True)[0]).parent
print("entrada:", entrada, flush=True)
pacotes = ["kokoro-onnx==0.4.9", "soundfile"] if CONFIG.get("narradora") else ["qwen-tts==0.1.1", "soundfile"]
subprocess.run([sys.executable, "-m", "pip", "install", "-q", *pacotes], check=True)

TRABALHO.mkdir(parents=True, exist_ok=True)
base = TRABALHO / "base"
subprocess.run(["git", "clone", "-q", "--depth", "1", REPO, str(base)], check=True)
# O código, a tabela de pronúncia e as vozes deste envio valem mais que os do GitHub.
for nome, destino in (("audio.py", "tools"), ("curso.py", "tools"), ("AUDIO.md", "docs"), ("falas_es.py", "tools")):
    shutil.copy(entrada / nome, base / destino / nome)
for arquivo in [*entrada.glob("*.wav"), *entrada.glob("*.txt")]:
    shutil.copy(arquivo, base / "vozes" / "qwen" / arquivo.name)
subprocess.run("nvidia-smi --query-gpu=index,name,memory.total,driver_version --format=csv; lscpu | grep 'Model name'; "
               "free -h | head -2; python --version; pip list 2>/dev/null | grep -iE '^(torch|transformers|qwen-tts) '",
               shell=True)
placas = 0 if CONFIG.get("narradora") else subprocess.run(["nvidia-smi", "-L"], capture_output=True,
                                                         text=True).stdout.count("GPU ")
aulas = CONFIG["aulas"]
opcoes = ["--lote", str(CONFIG["lote"]), "--precisao", CONFIG["precisao"]]


def trabalhar(placa, minhas):
    projeto = TRABALHO / f"p{placa}"
    shutil.copytree(base, projeto)
    numeros = [str(n) for n in minhas]
    ambiente = {"CUDA_VISIBLE_DEVICES": str(placa), "PYTHONUNBUFFERED": "1", "PYTHONIOENCODING": "utf-8"}
    import os
    ambiente = {**os.environ, **ambiente}

    def roda(*args, programa="audio.py"):
        inicio = time.time()
        with open(SAIDA / f"placa-{placa}.log", "a", encoding="utf-8") as registro:
            p = subprocess.Popen([sys.executable, f"tools/{programa}", *args, *opcoes], cwd=projeto, env=ambiente,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
            for linha in p.stdout:
                if linha.strip() and not any(x in linha for x in IGNORAR):
                    registro.write(linha)
                    registro.flush()
                    if any(x in linha for x in ("pronto:", "para conferir", "Error", "descartada", "até aqui", "falas em espanhol", "falas da narradora")):
                        print(f"[placa {placa}] {linha.rstrip()[:150]}", flush=True)
            p.wait()
        print(f"[placa {placa}] {' '.join(args)[:60]}: saída {p.returncode} em {(time.time() - inicio) / 60:.1f} min",
              flush=True)
        guardar(projeto, minhas)

    if CONFIG.get("amostra"):
        roda("gerar", numeros[0], "--max", str(CONFIG["amostra"]), "--parcial")
        return
    if CONFIG.get("espanhol"):            # só as falas de Lucía, Martín e Diego, sem montar as aulas
        roda(*numeros, programa="falas_es.py")
        roda("conferir", *numeros, "--descartar")
        roda(*numeros, programa="falas_es.py")
        roda("conferir", *numeros)
        return
    roda("gerar", *numeros)
    roda("conferir", *numeros, "--descartar")
    roda("gerar", *numeros)
    roda("conferir", *numeros)


def guardar(projeto, minhas):
    """Copia para a saída o que já existe, depois de cada etapa."""
    if CONFIG.get("espanhol"):
        shutil.make_archive(str(SAIDA / f"falas-{projeto.name}"), "zip", projeto / "audios" / "_cache")
        return
    for n in minhas:
        modulo = f"modulo-{(n - 1) // 10 + 1:02d}"
        for origem, destino in (
                (f"audios/{modulo}/aula-{n:03d}.mp3", f"audios/{modulo}"),
                (f"audios/{modulo}/aula-{n:03d}-parcial.mp3", f"audios/{modulo}"),
                (f"audios/_receitas/aula-{n:03d}.json", "audios/_receitas"),
                (f"audios/_cache/aula-{n:03d}-conferencia.txt", "audios/_logs")):
            if (projeto / origem).exists():
                (SAIDA / destino).mkdir(parents=True, exist_ok=True)
                shutil.copy(projeto / origem, SAIDA / destino)


if CONFIG.get("narradora"):               # só as falas da narradora, em uma máquina sem placa de vídeo
    projeto = TRABALHO / "narradora"
    shutil.copytree(base, projeto)
    numeros = [str(n) for n in aulas]
    p = subprocess.run([sys.executable, "tools/falas_es.py", *numeros, "--narradora"], cwd=projeto)
    shutil.make_archive(str(SAIDA / f"falas-narradora-{aulas[0]:03d}"), "zip", projeto / "audios" / "_cache")
    sys.exit(p.returncode)
if CONFIG.get("conversa"):                # só as amostras de voz para aprovação, sem gerar aulas
    import os
    ambiente = {**os.environ, "CUDA_VISIBLE_DEVICES": "0", "RAIZ": str(base), "VOZES": str(base / "vozes" / "qwen"),
                "SAIDA": str(SAIDA / "aprovacao"), "PYTHONUNBUFFERED": "1"}
    subprocess.run([sys.executable, str(entrada / "amostras_aprovacao.py")], env=ambiente, check=True)
    sys.exit(0)
if CONFIG.get("apresentacao"):             # os quatro se apresentando, para aprovação
    import os
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--target", str(TRABALHO / "kokoro"),
                    "kokoro-onnx"], check=True)
    ambiente = {**os.environ, "CUDA_VISIBLE_DEVICES": "0", "RAIZ": str(base), "VOZES": str(base / "vozes" / "qwen"),
                "SAIDA": str(SAIDA / "apresentacao"), "KOKORO": str(TRABALHO / "kokoro"), "PYTHONUNBUFFERED": "1"}
    subprocess.run([sys.executable, str(entrada / "apresentacao.py")], env=ambiente, check=True)
    for solto in SAIDA.glob("*.onnx"):
        solto.unlink()
    for solto in SAIDA.glob("*.bin"):
        solto.unlink()
    sys.exit(0)
if CONFIG.get("amostra"):
    placas = 1
fios = [threading.Thread(target=trabalhar, args=(g, aulas[g::placas])) for g in range(placas) if aulas[g::placas]]
inicio = time.time()
for f in fios:
    f.start()
for f in fios:
    f.join()
print(f"FIM em {(time.time() - inicio) / 60:.1f} min", flush=True)
