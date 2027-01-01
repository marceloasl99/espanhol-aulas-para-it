#!/usr/bin/env python3
"""Gera os áudios no Kaggle (2 placas T4) e traz os MP3 para este computador. Roda no notebook.

    python colab/kaggle/enviar.py preparar             envia as vozes e o código (privado)
    python colab/kaggle/enviar.py amostra              gera 10 falas da Aula 001, para conferir as vozes
    python colab/kaggle/enviar.py espanhol             gera só as falas em espanhol e traz para audios/_cache
    python colab/kaggle/enviar.py narradora            gera só as falas da narradora (sem placa de vídeo)
    python colab/kaggle/enviar.py tudo                 gera as aulas que faltam, em blocos, e baixa
    python colab/kaggle/enviar.py tudo --aulas 1-40

Precisa do comando `kaggle` com o login feito.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "tools"))
sys.path.insert(0, str(RAIZ / "colab"))
from audio import ler_numeros                         # noqa: E402
from continuar import escrever_progresso, pronta      # noqa: E402

DADOS = "curso-espanhol-entrada"


def kaggle(*args, prazo=900):
    programa = shutil.which("kaggle")
    if not programa:
        raise SystemExit("Não achei o comando kaggle. Instale com: uv tool install kaggle")
    r = subprocess.run([programa, *args], capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=prazo)
    return r.returncode, r.stdout + r.stderr


def usuario():
    m = re.search(r"username:\s*(\S+)", kaggle("config", "view")[1])
    if not m or m.group(1) == "None":
        raise SystemExit("O kaggle não está autenticado.")
    return m.group(1)


def preparar():
    dono = usuario()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for origem in (RAIZ / "tools" / "audio.py", RAIZ / "tools" / "curso.py", RAIZ / "docs" / "AUDIO.md",
                       RAIZ / "colab" / "amostras_aprovacao.py", RAIZ / "colab" / "apresentacao.py",
                       RAIZ / "colab" / "kaggle" / "falas_es.py",
                       *(RAIZ / "vozes" / "qwen").glob("*.wav"), *(RAIZ / "vozes" / "qwen").glob("*.txt")):
            shutil.copy(origem, tmp / origem.name)
        (tmp / "dataset-metadata.json").write_text(json.dumps(
            {"title": DADOS, "id": f"{dono}/{DADOS}", "licenses": [{"name": "other"}]}), encoding="utf-8")
        existe = kaggle("datasets", "status", f"{dono}/{DADOS}")[0] == 0
        if existe:
            codigo, texto = kaggle("datasets", "version", "-p", str(tmp), "-m", f"{datetime.now():%d/%m %H:%M}")
        else:
            codigo, texto = kaggle("datasets", "create", "-p", str(tmp))      # privado por padrão
        print(texto.strip()[-300:])
        if codigo != 0:
            raise SystemExit("Não consegui enviar os arquivos ao Kaggle.")
    for _ in range(60):
        if "ready" in kaggle("datasets", "status", f"{dono}/{DADOS}")[1].lower():
            print("arquivos prontos no Kaggle")
            return
        time.sleep(10)
    raise SystemExit("O Kaggle não terminou de processar os arquivos em 10 minutos.")


def subir(nome, config, placa=True):
    """Cria (ou atualiza) um script privado no Kaggle e manda rodar. Devolve dono/nome."""
    dono = usuario()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        codigo_fonte = (RAIZ / "colab" / "kaggle" / "aulas.py").read_text(encoding="utf-8")
        codigo_fonte = codigo_fonte.replace("CONFIG = {}  # __CONFIG__", f"CONFIG = {config!r}")
        (tmp / "aulas.py").write_text(codigo_fonte, encoding="utf-8", newline="\n")
        (tmp / "kernel-metadata.json").write_text(json.dumps({
            "id": f"{dono}/{nome}", "title": nome, "code_file": "aulas.py", "language": "python",
            "kernel_type": "script", "is_private": True, "enable_gpu": placa, "enable_internet": True,
            "dataset_sources": [f"{dono}/{DADOS}"], "competition_sources": [], "kernel_sources": []}),
            encoding="utf-8")
        codigo, texto = kaggle("kernels", "push", "-p", str(tmp), *(["--accelerator", "NvidiaTeslaT4"] if placa else []))
    print(f"{datetime.now():%H:%M}  {nome}: {texto.strip()[-200:]}", flush=True)
    if codigo != 0 or "error" in texto.lower():
        return None
    return f"{dono}/{nome}"


def estado(ref):
    texto = kaggle("kernels", "status", ref)[1].lower()
    for palavra in ("complete", "error", "cancel", "running", "queued"):
        if palavra in texto:
            return palavra
    return "desconhecido"


def baixar(ref):
    """Traz os MP3, as receitas e os registros de um bloco terminado. Devolve os números das aulas."""
    destino = RAIZ / "audios" / "_kaggle" / f"{ref.split('/')[-1]}-{datetime.now():%H%M%S}"
    destino.mkdir(parents=True, exist_ok=True)
    print(kaggle("kernels", "output", ref, "-p", str(destino), prazo=1800)[1].strip()[-200:])
    numeros = []
    for origem in destino.rglob("*"):
        if origem.is_file() and origem.suffix in (".mp3", ".json", ".txt") and "audios" in origem.parts:
            relativo = Path(*origem.parts[origem.parts.index("audios"):])
            alvo = RAIZ / relativo
            alvo.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(origem, alvo)
            m = re.match(r"aula-(\d{3})\.mp3$", origem.name)
            if m:
                numeros.append(int(m.group(1)))
    return sorted(numeros)


def esperar(ref, intervalo=120):
    while True:
        e = estado(ref)
        if e in ("complete", "error", "cancel"):
            return e
        time.sleep(intervalo)


def juntar_falas(ref):
    """Baixa os zips de um bloco e põe as falas em audios/_cache. Devolve quantas falas chegaram."""
    destino = RAIZ / "audios" / "_kaggle" / f"{ref.split('/')[-1]}-{datetime.now():%H%M%S}"
    destino.mkdir(parents=True, exist_ok=True)
    print(kaggle("kernels", "output", ref, "-p", str(destino), prazo=1800)[1].strip()[-200:])
    cache = RAIZ / "audios" / "_cache"
    cache.mkdir(parents=True, exist_ok=True)
    chegaram = 0
    for pacote in destino.rglob("falas-*.zip"):
        with zipfile.ZipFile(pacote) as z:
            for nome in z.namelist():
                if nome.endswith("/"):
                    continue
                alvo = cache / Path(nome).name
                if alvo.suffix == ".jsonl":                  # os registros das duas placas se somam
                    with open(alvo, "ab") as f:
                        f.write(z.read(nome))
                    continue
                if alvo.suffix == ".txt":
                    continue
                alvo.write_bytes(z.read(nome))
                chegaram += alvo.suffix == ".wav" and ".reprovado-" not in alvo.name
    return chegaram


def caracteres_da_aula(n, narradora=False):
    r = subprocess.run([sys.executable, str(RAIZ / "colab" / "kaggle" / "falas_es.py"), str(n), "--contar",
                        *(["--narradora"] if narradora else [])], capture_output=True, text=True,
                       encoding="utf-8", check=True)
    return int(re.search(r"\((\d+) caracteres", r.stdout).group(1))


def faltam_falas(aulas, narradora=False):
    r = subprocess.run([sys.executable, str(RAIZ / "colab" / "kaggle" / "falas_es.py"), *map(str, aulas), "--contar",
                        *(["--narradora"] if narradora else [])],
                       capture_output=True, text=True, encoding="utf-8", check=True)
    return int(re.search(r"faltam (\d+)", r.stdout).group(1))


def gerar_falas(args, ajustes, narradora=False):
    """Gera em blocos as falas de um grupo de vozes e traz para audios/_cache. A narradora não usa placa."""
    nome = "narradora" if narradora else "falas"
    juntos = 5 if narradora else args.juntos
    tamanho = args.bloco if args.bloco != 20 else (24 if narradora else 30)
    rodando, falhas = {}, 0
    for item in args.rodando or []:                       # blocos que já estão no Kaggle: "nome=1-30"
        slug, faixa = item.split("=")
        rodando[f"{usuario()}/{slug}"] = ler_numeros([faixa])
    ocupadas = {n for aulas in rodando.values() for n in aulas}
    fila = [n for n in ler_numeros(args.aulas) if n not in ocupadas and faltam_falas([n], narradora)]
    if args.teto:                                          # blocos com quantidade parecida de texto
        blocos, soma = [], args.teto
        for n in fila:
            c = caracteres_da_aula(n, narradora)
            if soma + c > args.teto:
                blocos.append([])
                soma = 0
            blocos[-1].append(n)
            soma += c
    else:
        blocos = [fila[i:i + tamanho] for i in range(0, len(fila), tamanho)]
    print(f"{len(fila)} aula(s) com falas por gerar, em {len(blocos)} bloco(s)", flush=True)
    while blocos or rodando:
        while blocos and len(rodando) < juntos:
            bloco = blocos[0]
            config = {"aulas": bloco, **({"narradora": True} if narradora else {"espanhol": True}), **ajustes}
            ref = subir(f"curso-espanhol-{nome}-{bloco[0]:03d}", config, placa=not narradora)
            if not ref:
                if not rodando:
                    return 1
                break
            rodando[ref] = blocos.pop(0)
        time.sleep(60)
        for ref in list(rodando):
            e = estado(ref)
            if e not in ("complete", "error", "cancel"):
                continue
            pedidas = rodando.pop(ref)
            chegaram = juntar_falas(ref)
            resta = faltam_falas(pedidas, narradora)
            print(f"{datetime.now():%H:%M}  {ref.split('/')[-1]} terminou ({e}): {chegaram} falas neste computador, "
                  f"{resta} por refazer", flush=True)
            if resta:
                falhas += 1
                if falhas <= 3:
                    blocos.append(pedidas)
    return 0


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("comando", choices=["preparar", "amostra", "conversa", "apresentacao", "espanhol", "narradora", "tudo"])
    p.add_argument("--aulas", nargs="+", default=["todas"])
    p.add_argument("--bloco", type=int, default=20, help="aulas por execução (padrão 20)")
    p.add_argument("--juntos", type=int, default=2, help="execuções ao mesmo tempo (padrão 2)")
    p.add_argument("--lote", type=int, default=4)
    p.add_argument("--teto", type=int, default=0, help="caracteres por bloco, em vez de um número fixo de aulas")
    p.add_argument("--rodando", nargs="*", help="blocos já enviados, no formato nome=aulas")
    p.add_argument("--precisao", default="float32")
    args = p.parse_args()
    ajustes = {"lote": args.lote, "precisao": args.precisao}
    if args.comando == "preparar":
        preparar()
        return 0
    if args.comando == "conversa":
        ref = subir("curso-espanhol-conversa", {"aulas": [], "conversa": True, **ajustes})
        if not ref:
            return 1
        fim = esperar(ref, 30)
        print(f"{datetime.now():%H:%M}  terminou: {fim}", flush=True)
        destino = RAIZ / "audios" / "vozes-aprovacao" / "kaggle"
        destino.mkdir(parents=True, exist_ok=True)
        print(kaggle("kernels", "output", ref, "-p", str(destino), prazo=900)[1].strip()[-300:])
        return 0 if fim == "complete" else 1
    if args.comando == "apresentacao":
        ref = subir("curso-espanhol-apresentacao", {"aulas": [], "apresentacao": True, **ajustes})
        if not ref:
            return 1
        fim = esperar(ref, 30)
        print(f"{datetime.now():%H:%M}  terminou: {fim}", flush=True)
        destino = RAIZ / "audios" / "vozes-aprovacao" / "final"
        destino.mkdir(parents=True, exist_ok=True)
        print(kaggle("kernels", "output", ref, "-p", str(destino), prazo=900)[1].strip()[-300:])
        return 0 if fim == "complete" else 1
    if args.comando in ("espanhol", "narradora"):
        return gerar_falas(args, ajustes, args.comando == "narradora")
    if args.comando == "amostra":
        ref = subir("curso-espanhol-amostra", {"aulas": [1], "amostra": 10, **ajustes})
        if not ref:
            return 1
        fim = esperar(ref, 60)
        print("terminou:", fim)
        destino = RAIZ / "audios" / "amostras-kaggle"
        destino.mkdir(parents=True, exist_ok=True)
        print(kaggle("kernels", "output", ref, "-p", str(destino), prazo=1800)[1].strip()[-200:])
        return 0 if fim == "complete" else 1

    fila = [n for n in ler_numeros(args.aulas) if not pronta(n)]
    blocos = [fila[i:i + args.bloco] for i in range(0, len(fila), args.bloco)]
    rodando, numero, falhas = {}, 0, 0
    print(f"{len(fila)} aula(s) por gerar, em {len(blocos)} bloco(s)")
    while blocos or rodando:
        while blocos and len(rodando) < args.juntos:
            bloco = blocos[0]
            numero += 1
            ref = subir(f"curso-espanhol-bloco-{bloco[0]:03d}", {"aulas": bloco, **ajustes})
            if not ref:
                if not rodando:
                    return 1
                break                    # o Kaggle pode limitar quantas rodam juntas
            rodando[ref] = blocos.pop(0)
        time.sleep(60)
        for ref in list(rodando):
            e = estado(ref)
            if e not in ("complete", "error", "cancel"):
                continue
            pedidas = rodando.pop(ref)
            trazidas = baixar(ref)
            escrever_progresso("Kaggle T4 x2")
            sobraram = [n for n in pedidas if not pronta(n)]
            print(f"{datetime.now():%H:%M}  {ref.split('/')[-1]} terminou ({e}): "
                  f"{len(trazidas)} aulas neste computador, {len(sobraram)} por refazer", flush=True)
            if sobraram:
                falhas += 1
                if falhas <= 3:
                    blocos.append(sobraram)
    return 0


if __name__ == "__main__":
    sys.exit(main())
