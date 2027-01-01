#!/usr/bin/env python3
"""Gera os áudios no Colab e traz cada MP3 para este computador. Roda no notebook.

    python colab/continuar.py                     todas as aulas que ainda faltam
    python colab/continuar.py --aulas 1-20        só estas
    python colab/continuar.py --gpu L4            outra placa
    python colab/continuar.py --ate 06:30         não começa aula que passe desse horário

O script cria a máquina se não houver uma, instala tudo e gera uma aula atrás
da outra. Enquanto a máquina gera a próxima, este computador baixa a anterior,
já conferida. Uma aula está pronta quando o MP3 e a receita dela estão aqui:
rodar de novo, mesmo com outra conta, continua de onde parou.
"""
import argparse
import datetime
import json
import os
import shutil
import re
import subprocess
import sys
import threading
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))
from audio import caminho_receita, ler_numeros, mp3_em_dia, preparar      # noqa: E402
from curso import TOTAL_AULAS, caminho_audio            # noqa: E402

VM = "/content/espanhol"
AMBIENTE = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
AMBIENTE.update(PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1")


def agora():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def colab(*args, entrada=None, prazo=600):
    """Chama a ferramenta do Colab. Devolve (código de saída, texto)."""
    programa = shutil.which("colab")
    if not programa:
        raise SystemExit("Não achei o comando colab. Instale com: uv tool install google-colab-cli")
    try:
        r = subprocess.run([programa, *args], input=entrada or "", env=AMBIENTE, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=prazo)
    except subprocess.TimeoutExpired:
        return 1, "sem resposta no prazo"
    return r.returncode, r.stdout + r.stderr


def executar(sessao, comando, registro, prazo=3600):
    """Roda um comando de terminal na máquina e mostra o andamento."""
    programa = shutil.which("colab")
    p = subprocess.Popen([programa, "exec", "-s", sessao, "--timeout", "1800"], env=AMBIENTE,
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         text=True, encoding="utf-8", errors="replace")
    p.stdin.write(f"!{comando}\n")
    p.stdin.close()
    inicio, saida = time.time(), []
    with open(registro, "a", encoding="utf-8") as f:
        for linha in p.stdout:
            f.write(linha)
            f.flush()
            saida.append(linha)
            if any(m in linha for m in ("===", "pronto:", "para conferir", "Error", "[falta]")):
                print("   " + linha.rstrip()[:160], flush=True)
            if time.time() - inicio > prazo:
                p.kill()
                break
    p.wait()
    return "".join(saida)


def sessao_ativa(sessao):
    codigo, texto = colab("sessions", prazo=120)
    return codigo == 0 and f"[{sessao}]" in texto


def subir(sessao, local, remoto):
    codigo, texto = colab("upload", "-s", sessao, str(local), remoto)
    if "Uploaded" not in texto:
        raise RuntimeError(f"não consegui enviar {local}: {texto[-200:]}")


def baixar(sessao, remoto, local):
    """Baixa para um arquivo provisório e só então troca o nome."""
    local.parent.mkdir(parents=True, exist_ok=True)
    provisorio = local.with_name(local.name + ".parte")
    for tentativa in (1, 2, 3):
        provisorio.unlink(missing_ok=True)
        colab("download", "-s", sessao, remoto, str(provisorio), prazo=900)
        if provisorio.exists() and provisorio.stat().st_size > 0:
            os.replace(provisorio, local)
            return True
        time.sleep(5 * tentativa)
    return False


def preparar_maquina(sessao, gpu, registro):
    if not sessao_ativa(sessao):
        print(f"{agora()}  criando a máquina com {gpu}...", flush=True)
        codigo, texto = colab("new", "-s", sessao, "--gpu", gpu, prazo=600)
        if "READY" not in texto:
            raise SystemExit(f"Não consegui criar a máquina. O Colab respondeu:\n{texto[-600:]}")
    print(f"{agora()}  instalando (ou conferindo) o que a máquina precisa...", flush=True)
    for nome in ("preparar.sh", "gerar.sh", "fila.sh", "hardware.sh"):
        subir(sessao, RAIZ / "colab" / nome, f"/content/{nome}")
    saida = executar(sessao, "bash /content/preparar.sh 2>&1", registro)
    if "Tudo pronto" not in saida:
        raise SystemExit(f"A preparação da máquina falhou. Veja {registro}")
    # O código, a tabela de pronúncia e as vozes deste computador valem mais que os do GitHub.
    for nome in ("tools/audio.py", "tools/curso.py", "docs/AUDIO.md"):
        subir(sessao, RAIZ / nome, f"{VM}/{nome}")
    for arquivo in sorted(a for a in (RAIZ / "vozes" / "qwen").glob("*.*") if a.suffix in (".wav", ".txt")):
        subir(sessao, arquivo, f"{VM}/vozes/qwen/{arquivo.name}")
    executar(sessao, "bash /content/hardware.sh > /content/hardware.txt 2>&1", registro)
    carimbo = datetime.datetime.now().strftime("%Y-%m-%d-%H%M")
    baixar(sessao, "/content/hardware.txt", RAIZ / "colab" / "hardware" / f"{gpu}-{carimbo}.txt")


def pronta(n):
    """O MP3 está neste computador e foi feito com o roteiro, as vozes e a pronúncia de agora?"""
    if not (caminho_audio(RAIZ, n).exists() and caminho_receita(RAIZ, n).exists()):
        return False
    args = argparse.Namespace(motor="qwen", agrupar="pausa", modelo="1.7B", sem_lexico=False)
    return mp3_em_dia(RAIZ, n, preparar(RAIZ, n, args)[1])


def trazer(sessao, n, registros):
    """Baixa o MP3, a receita e o relatório de conferência de uma aula."""
    mp3, receita = caminho_audio(RAIZ, n), caminho_receita(RAIZ, n)
    if not (baixar(sessao, f"{VM}/audios/modulo-{(n - 1) // 10 + 1:02d}/aula-{n:03d}.mp3", mp3)
            and baixar(sessao, f"{VM}/audios/_receitas/aula-{n:03d}.json", receita)):
        return False
    baixar(sessao, f"{VM}/audios/_cache/aula-{n:03d}-conferencia.txt", registros / f"aula-{n:03d}-conferencia.txt")
    print(f"{agora()}  aula {n:03d} neste computador: {mp3} ({mp3.stat().st_size / 1e6:.1f} MB)", flush=True)
    return True


def gerar_e_baixar(sessao, gpu, fila, limite, registro):
    """Roda a fila na máquina e, em paralelo, baixa cada aula que ficar pronta."""
    marcas = f"/content/prontas-{int(time.time())}"          # pasta nova a cada rodada
    prazo = int(limite.timestamp()) if limite else 0
    comando = f"bash /content/fila.sh {prazo} {marcas} {' '.join(map(str, fila))} 2>&1"
    gerador = threading.Thread(target=executar, args=(sessao, comando, registro, 24 * 3600), daemon=True)
    gerador.start()
    trazidas = []
    while True:
        acabou = not gerador.is_alive()
        _, texto = colab("ls", "-s", sessao, marcas, prazo=120)
        for n in [int(m) for m in re.findall(r"aula-(\d{3})", texto)]:
            if n in fila and n not in trazidas and trazer(sessao, n, RAIZ / "audios" / "_logs"):
                trazidas.append(n)
                escrever_progresso(gpu)
        if acabou:
            return trazidas
        time.sleep(30)


def escrever_progresso(gpu):
    linhas, minutos, megas = [], 0.0, 0.0
    for n in range(1, TOTAL_AULAS + 1):
        if not pronta(n):
            continue
        r = json.loads(caminho_receita(RAIZ, n).read_text(encoding="utf-8"))
        quando = datetime.datetime.fromtimestamp(caminho_audio(RAIZ, n).stat().st_mtime).strftime("%Y-%m-%d %H:%M")
        mb = caminho_audio(RAIZ, n).stat().st_size / 1e6
        minutos += r.get("segundos", 0) / 60
        megas += mb
        linhas.append(f"| {n:03d} | {quando} | {r.get('segundos', 0) / 60:.1f} min | {mb:.1f} MB |")
    faltam = [n for n in range(1, TOTAL_AULAS + 1) if not pronta(n)]
    (RAIZ / "colab" / "PROGRESSO.md").write_text(
        f"# Aulas com áudio neste computador\n\n"
        f"Escrito pelo `colab/continuar.py` em {agora()} (última placa pedida: {gpu}).\n\n"
        f"**{len(linhas)} de {TOTAL_AULAS} aulas prontas** ({minutos / 60:.1f} h de áudio, {megas:.0f} MB). "
        f"Próxima a gerar: {f'{faltam[0]:03d}' if faltam else 'nenhuma'}.\n\n"
        "| Aula | Baixada em | Duração | Tamanho |\n| :--- | :--- | :--- | :--- |\n" + "\n".join(linhas) + "\n",
        encoding="utf-8", newline="\n")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--aulas", nargs="+", default=["todas"], help="ex.: 1-20, 7, todas")
    p.add_argument("--gpu", default="T4", help="T4, L4, G4, H100 ou A100")
    p.add_argument("--sessao", default="tts")
    p.add_argument("--ate", help="HH:MM: não começa uma aula que deva passar desse horário")
    args = p.parse_args()

    registros = RAIZ / "audios" / "_logs"
    registros.mkdir(parents=True, exist_ok=True)
    registro = registros / f"colab-{datetime.datetime.now():%Y%m%d-%H%M%S}.log"
    fila = [n for n in ler_numeros(args.aulas) if not pronta(n)]
    if not fila:
        print("Todas as aulas pedidas já estão neste computador.")
        escrever_progresso(args.gpu)
        return 0
    limite = None
    if args.ate:
        h, m = map(int, args.ate.split(":"))
        limite = datetime.datetime.now().replace(hour=h, minute=m, second=0, microsecond=0)
        if limite < datetime.datetime.now():
            limite += datetime.timedelta(days=1)

    print(f"{agora()}  faltam {len(fila)} aula(s); registro completo em {registro}")
    falhas = 0
    while fila:
        preparar_maquina(args.sessao, args.gpu, registro)      # cria a máquina, se ela não existir
        trazidas = gerar_e_baixar(args.sessao, args.gpu, fila, limite, registro)
        fila = [n for n in fila if n not in trazidas]
        print(f"{agora()}  {len(trazidas)} aula(s) nesta rodada; faltam {len(fila)}", flush=True)
        if limite and datetime.datetime.now() + datetime.timedelta(minutes=12) > limite:
            break
        falhas = 0 if trazidas else falhas + 1
        if falhas >= 3:
            print(f"{agora()}  3 rodadas sem nenhuma aula. Veja {registro}", flush=True)
            return 1
    escrever_progresso(args.gpu)
    print(f"{agora()}  fim. Para desligar a máquina: colab stop -s {args.sessao}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
