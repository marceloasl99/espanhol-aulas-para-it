# Gerar os áudios fora do computador: Kaggle e Colab

O caminho usado no curso foi o **Kaggle**. O Colab fica como alternativa. O guia
geral do áudio é o `docs/AUDIO.md`.

- **Em que etapa o projeto está:** [`ESTADO.md`](ESTADO.md)
- **Quais vozes, idiomas e modelos foram usados:** [`VOZES.md`](VOZES.md)

## Kaggle (caminho usado)

Duas placas T4 por execução, 30 horas de placa por semana, sem custo. O Kaggle
roda os scripts no servidor dele; o computador só envia e baixa.

```bash
kaggle auth login                          # uma vez
python colab/kaggle/enviar.py preparar     # envia vozes e código, em um conjunto privado
python colab/kaggle/enviar.py espanhol     # Lúcia, Martín e Diego
python colab/kaggle/enviar.py narradora    # Dora, em máquinas sem placa
python tools/audio.py gerar todas          # monta os MP3 no seu computador
```

- `--aulas 1-40` limita as aulas; `--teto 78000` faz blocos com quantidade
  parecida de texto.
- O resultado de cada bloco só fica disponível quando ele termina.
- Se o `enviar.py` for interrompido, os blocos seguem rodando. Para retomá-los:
  `--rodando curso-espanhol-falas-001=1-30`.

| Arquivo em `kaggle/` | Para que serve |
| :--- | :--- |
| `enviar.py` | Roda no computador: envia, acompanha e baixa |
| `aulas.py` | Roda no Kaggle: instala e divide o trabalho entre as placas |
| `falas_es.py` | Gera só as falas de um grupo de vozes, sem montar a aula |

## Colab: continuar com uma conta nova, do zero

Nada do que importa fica na máquina do Colab. Os MP3, as receitas e o código
estão neste computador, então trocar de conta não perde trabalho.

**1. Abrir o PowerShell na pasta do projeto.**

```powershell
cd C:\0_Projetos\espanhol
$env:PYTHONPATH = ""
```

A segunda linha evita que pacotes de outro Python quebrem o comando `colab`.

**2. Trocar de conta.** Só se for usar uma conta diferente da anterior.

```powershell
colab logout
colab sessions
```

O `colab sessions` deve abrir o navegador para entrar: escolha a conta nova.
Se a ferramenta não existir no computador:
`uv tool install google-colab-cli` (testada na versão 0.8.1).

**3. Conferir o saldo** (em conta paga).

```powershell
colab usage
```

**4. Gerar.** Um comando só:

```powershell
python colab/continuar.py
```

Ele cria a máquina T4, instala tudo, descobre quais aulas faltam e gera uma
atrás da outra. Enquanto a máquina gera a próxima, o notebook baixa a
anterior, já conferida: se a sessão cair, só se perde a aula que estava sendo
gerada. Pode parar com `Ctrl+C` e rodar de novo: continua de onde parou.

Opções: `--aulas 11-40`, `--gpu L4`, `--ate 18:00`.

Parar com `Ctrl+C` não interrompe a máquina, que segue gerando. Antes de rodar
de novo, use `colab restart-kernel -s tts`, ou desligue com `colab stop`.

**5. Desligar a máquina**, para não gastar saldo:

```powershell
colab stop -s tts
```

**6. Publicar os áudios:** `docs/AUDIO.md`, seção 7.

## Placa e precisão

Em uma T4, use `float32` com lote de 4 falas. A precisão é escolhida sozinha
(`--precisao auto`). Se faltar memória, o gerador divide o lote e continua.

## SSH: atenção à regra do Google

O [FAQ do Colab](https://research.google.com/colaboratory/faq.html) proíbe, em
máquina gratuita e sem saldo de unidades de computação, "controle remoto, como
shells SSH", e avisa que a sessão pode ser encerrada sem aviso. Por isso o
processo usa `colab exec`, `upload` e `download`, sem abrir shell. Com um
plano pago e saldo positivo, o `colab ssh` fica liberado.

## Limites da sessão

- A máquina é apagada quando a sessão acaba.
- A sessão gratuita dura no máximo 12 horas e pode ser bem menor. Em
  01/01/2027 o Colab avisou que a máquina podia durar até 4 horas.
- O Google não publica o limite de uso da placa.

## Arquivos desta pasta

| Arquivo | Para que serve |
| :--- | :--- |
| `continuar.py` | Roda no notebook: cria a máquina, gera e baixa. É o único que você chama |
| `preparar.sh` | Roda na máquina: baixa o projeto e instala o Qwen3-TTS |
| `gerar.sh` | Roda na máquina: gera, confere e refaz as aulas pedidas |
| `fila.sh` | Roda na máquina: gera uma aula atrás da outra e marca as prontas |
| `hardware.sh` | Roda na máquina: anota placa, processador, memória e versões |
| `hardware/` | As fotografias das máquinas já usadas |
| `medir.py` | Mede velocidade e memória. Só para uma placa nunca usada |
| `ESTADO.md`, `PROGRESSO.md` | Onde o projeto parou e quais aulas têm áudio |
| `teste_ida.txt`, `teste_volta.txt` | Teste de envio e recebimento de arquivo |

## Medições na T4 (01/01/2027)

Modelo `1.7B-Base`.

| Precisão e lote | Velocidade (vezes o tempo real) | Memória de pico | Observação |
| :--- | :--- | :--- | :--- |
| `bfloat16`, 4 falas | 0,91x | 6,6 GB | |
| `float16`, 4 falas | 1,36x | 6,7 GB | repete sem parar em falas longas |
| `float16`, 8 falas | 2,37x | 9,5 GB | idem; não usar |
| `float32`, 4 falas | 1,38x | 11,8 GB | **usado** |

## Detalhes da instalação

- O ambiente do Python é criado com `--without-pip`, porque o Colab não traz o
  `ensurepip`, e com `--system-site-packages`, para aproveitar o PyTorch com
  CUDA já instalado.
- O `transformers` do Colab é trocado pela versão que o `qwen-tts` pede
  (4.57.3), só dentro desse ambiente.
- No Git Bash, defina `MSYS_NO_PATHCONV=1` antes de comandos `colab` com
  caminhos `/content/...`. No PowerShell não precisa.
- Os registros completos de cada rodada ficam em `audios/_logs/`, junto com o
  relatório de conferência de cada aula.
