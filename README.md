<a name="top"></a>

<p align="center">
  <b>Português</b> · <a href="#english-version">English</a>
</p>

<p align="center">
  <strong>🇦🇷🇪🇸 Espanhol em Áudio para IT/OT</strong><br/>
  Curso aberto e gratuito de espanhol para brasileiros, em <b>120 aulas (~30,5 horas de áudio)</b>.<br/>
  Foco no <b>espanhol da Argentina (80%)</b> com contrastes da <b>Espanha (20%)</b>, aplicado a TI, automação industrial, redes e cibersegurança.
</p>

<p align="center">
  <a href="https://marceloasl99.github.io/espanhol-aulas-para-it/"><img src="https://img.shields.io/badge/▶️%20Abrir%20o%20Curso-GitHub%20Pages-0f2742?style=for-the-badge" alt="Abrir o curso" /></a>
  &nbsp;
  <a href="https://github.com/marceloasl99/espanhol-aulas-para-it/releases/tag/audios-v1"><img src="https://img.shields.io/badge/🎧%20Baixar%20Áudios-120%20MP3s-f6b40e?style=for-the-badge" alt="Baixar áudios" /></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Aulas-120%20(30%2C5h)-1f9d6e" alt="120 aulas" />
  <img src="https://img.shields.io/badge/Narradora-Kokoro%20(pf__dora)-2563eb" alt="Kokoro" />
  <img src="https://img.shields.io/badge/Espanhol-Qwen3--TTS%201.7B-6d28d9" alt="Qwen3-TTS" />
  <img src="https://img.shields.io/badge/Conferência-Whisper%20large--v3--turbo-0d9488" alt="Whisper" />
  <img src="https://img.shields.io/badge/GPU-Kaggle%20T4%20×2-20beff?logo=kaggle&logoColor=white" alt="Kaggle" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/Licença-MIT-181717" alt="Licença MIT" /></a>
</p>

> ⚠️ **Sobre as vozes e revisão.** As 4 vozes são geradas por computador (Kokoro e Qwen3-TTS) e conferidas automaticamente com Whisper (média de 98–100% de fidelidade ao roteiro). Ainda assim, nenhum falante nativo revisou o curso inteiro: correções são muito bem-vindas via *issue* ou *pull request*.

---

## 📑 Sumário

- [Situação atual](#-situação-atual)
- [Como o curso funciona](#-como-o-curso-funciona)
- [Como usar o site](#-como-usar-o-site)
- [Estrutura do repositório](#-estrutura-do-repositório)
- [Como rodar localmente](#-como-rodar-localmente)
- [Como este projeto foi feito](#-como-este-projeto-foi-feito)
- [Scripts principais](#-scripts-principais)
- [Hospedagem dos áudios](#-hospedagem-dos-áudios)
- [Licença](#-licença)
- [English version (recolhido)](#-english-version)

Documentos: [Grade (120 aulas)](PLANO_CURSO.md) · [Guia de estilo](docs/GUIA_DE_ESTILO.md) · [Guia de áudio](docs/AUDIO.md) · [Decisões](docs/DECISOES.md) · [Registro de conteúdo](docs/REGISTRO_DE_CONTEUDO.md) · [Revisão](docs/REVISAO.md)

---

## ✅ Situação atual

| Parte | Situação |
| :--- | :--- |
| Grade das 120 aulas | Pronta ([`PLANO_CURSO.md`](PLANO_CURSO.md)) |
| Roteiro e teoria (1 pág.) das 120 aulas | Prontos e validados (0 erros, 0 avisos) |
| Site com player e teoria | Pronto, responsivo para celular e modo escuro |
| Vozes (Dora, Lucía, Martín, Diego) | Aprovadas pelo ouvido (Kokoro + Qwen3-TTS) |
| Áudios das 120 aulas | **120 / 120 prontos** (~1,63 GB, **30,46 h**, 128 kbps mono) |
| Publicação dos áudios | **GitHub Releases (`audios-v1`)** ativo + fallback automático para **Internet Archive** |
| Revisão por falante nativo | Em aberto ([`docs/REVISAO.md`](docs/REVISAO.md)) |

---

## 🎯 Como o curso funciona

- **Fase 1, Básico (aulas 001 a 050):** pronúncia, gramática de base e situações do dia a dia. Explicação em português.
- **Fase 2, Intermediário (aulas 051 a 090):** tempos verbais, subjuntivo, espanhol real da Argentina e da Espanha e comunicação no trabalho. Explicação mista.
- **Fase 3, Avançado IT/OT (aulas 091 a 120):** redes industriais, cibersegurança, IA e liderança. Quase tudo em espanhol.

Toda aula tem sempre os mesmos **5 blocos**: conceito do dia, exemplos e contraste Argentina vs. Espanha, diálogo, treino ativo (repetir em voz alta) e desafio rápido. O áudio usa sempre as mesmas 4 vozes:

| Personagem | Papel | Origem / Motor |
| :--- | :--- | :--- |
| **Dora** | Narradora (português do Brasil) | [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) `pf_dora` |
| **Lucía** | Espanhol da Argentina (Buenos Aires) | [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) `1.7B-Base` |
| **Martín** | Espanhol da Argentina (Rosario) | Qwen3-TTS `1.7B-Base` |
| **Diego** | Espanhol da Espanha (Madri) | Qwen3-TTS `1.7B-Base` |

---

## 📱 Como usar o site

1. Abra o site no celular ou computador: **<https://marceloasl99.github.io/espanhol-aulas-para-it/>**.
2. O botão no topo continua exatamente de onde você parou; o mapa das 3 fases leva direto a qualquer módulo.
3. Ouça com fone Bluetooth: botões do fone e tela bloqueada controlam o player (*Media Session API*).
4. Use saltos de `−15s` / `+15s` para repetir trechos e velocidade de `0,85×` a `1,5×`.
5. Abra **Resumo (1 pág.)** para revisar em 2 minutos ou imprimir/salvar em PDF (formato A4).
6. Progresso, posição de cada áudio e preferências ficam salvos no próprio aparelho (`localStorage`).

---

## 📁 Estrutura do repositório

```text
index.html, assets/          Site (HTML, CSS e JS puros, sem dependências)
aulas.json                   Índice das 120 aulas, gerado por tools/curso.py
config.json                  Endereços dos servidores de áudio (com fallback)
PLANO_CURSO.md               Grade completa das 120 aulas
roteiros/                    Roteiros completos (tudo o que é falado no áudio)
apoio/                       Teoria de cada aula (máximo 1 página A4)
docs/                        Guia de estilo, guia de áudio, decisões e revisão
tools/curso.py               Validação, índice do site, preparo de envio e checagem online
tools/audio.py               Pipeline de áudio (Kokoro, Qwen3-TTS, léxico, Whisper, MP3)
vozes/qwen/                  Gravações de referência de Lucía, Martín e Diego
colab/kaggle/                Scripts de geração distribuída no Kaggle (T4 ×2 / CPU)
LICENSE                      Licença MIT
```

---

## 💻 Como rodar localmente

Com Python 3 na pasta do projeto:

```bash
python -m http.server 8000
```

Abra <http://localhost:8000>. *(O site precisa de servidor HTTP porque carrega `aulas.json` e os arquivos `.md` por `fetch`.)*

---

## 🛠 Como este projeto foi feito

Toda a geração de áudio foi desenhada para rodar de forma reprodutível a partir dos roteiros em Markdown, sem depender de serviços pagos de TTS.

### 1. Arquitetura de dois motores
- **Por que dois motores:** o **Qwen3-TTS** entrega excelente naturalidade e sotaque regional em espanhol (*sheísmo/zheísmo* argentino em `LL`/`Y` e *distinción* espanhola em `C`/`Z`), mas não foi tão consistente em português. O **Kokoro (`pf_dora`)** resolveu a narração brasileira com estabilidade, rapidez e licença aberta (Apache 2.0), rodando só em CPU.
- **Precisão na GPU:** nas placas NVIDIA Tesla T4 (sem suporte nativo a `bfloat16`), o Qwen3-TTS roda em `float32`, evitando loops de repetição em falas mais longas (`float16` travava em alguns trechos).

### 2. Refinamento e aprovação das vozes
1. **Seleção pelo ouvido:** foram comparadas vozes geradas via `Qwen3-TTS-1.7B-VoiceDesign`, opções do Kokoro e gravações limpas até chegar ao elenco final aprovado em uma apresentação única de 51 segundos.
2. **Referências limpas (`vozes/qwen/`):** frases inteiras, sem ruído e com meio segundo de silêncio no final, acompanhadas da transcrição exata em `.txt` (`colab/referencias.py`).
3. **Léxico de pronúncia (`docs/AUDIO.md`, seção 5):** siglas e termos técnicos de IT/OT (`PLC`, `VLAN`, `SCADA`, `firewall`, `troubleshooting`, `Zero Trust` etc.) são convertidos para a forma falada apenas nas vozes em espanhol, respeitando diferenças regionais (ex.: `VPN` e `wifi` no Diego).
4. **Conferência automática com Whisper:** cada fala gerada no Kaggle passa por transcrição automática (`whisper-large-v3-turbo`) comparada ao roteiro. Falas abaixo de 80% de semelhança são descartadas e refeitas automaticamente (média de 98–100% nas aulas).
5. **Controle de duração e volume:** falas com duração fora do esperado para o tamanho do texto são regeradas até 3 vezes; na montagem, cada voz é igualada em volume e o MP3 final é normalizado (`-19 LUFS`, pico `-1,5 dB`, 128 kbps mono, 44,1 kHz).
6. **Cache por hash de conteúdo:** cada fala única (incluindo repetições de *shadowing*) é salva uma única vez em `audios/_cache/`. Mudar uma frase ou linha do léxico refaz apenas as falas atingidas.

### 3. Geração distribuída no Kaggle
As **15.878 falas únicas** (10.579 em espanhol + 5.299 da narradora) foram geradas em lotes:
- **Espanhol (`colab/kaggle/enviar.py espanhol`):** blocos enviados para instâncias privadas com **2× NVIDIA Tesla T4** rodando em paralelo (metade das aulas em cada GPU), com síntese Qwen3-TTS, conferência Whisper, regeneração e empacotamento em ZIP.
- **Narradora (`colab/kaggle/enviar.py narradora`):** blocos em máquinas **só com CPU** (sem gastar cota de GPU), rodando Kokoro em paralelo.
- **Montagem local (`tools/audio.py gerar`):** baixa os ZIPs para `audios/_cache/` e monta os 120 MP3s finais localmente via `ffmpeg`, aplicando pausas `[PAUSA Ns]` e ritmo `[LENTO]` (85% da velocidade sem alterar o tom).

---

## 📜 Scripts principais

| Arquivo | Função |
| :--- | :--- |
| [`tools/curso.py`](tools/curso.py) | Valida os 120 roteiros/apoios, gera `aulas.json`, prepara `audios/_envio/` e confere arquivos online |
| [`tools/audio.py`](tools/audio.py) | Pipeline completo de síntese (Kokoro + Qwen3-TTS + fallback Gemini), léxico, cache, Whisper e montagem MP3 |
| [`colab/kaggle/enviar.py`](colab/kaggle/enviar.py) | Empacota código/vozes em dataset privado, dispara blocos no Kaggle e baixa os ZIPs para `audios/_cache/` |
| [`colab/kaggle/aulas.py`](colab/kaggle/aulas.py) | Orquestrador executado dentro do Kaggle que divide as aulas entre as 2 GPUs T4 |
| [`colab/kaggle/falas_es.py`](colab/kaggle/falas_es.py) | Gera e conta falas separadamente por grupo (espanhol ou narradora), sem montar o MP3 |
| [`colab/referencias.py`](colab/referencias.py) | Corta e prepara as gravações de referência de `vozes/qwen/` |
| [`colab/apresentacao.py`](colab/apresentacao.py) | Gera o áudio de apresentação com as 4 vozes juntas para aprovação |

---

## ☁️ Hospedagem dos áudios

Os 120 MP3s somam **1,63 GB** (acima do limite de 1 GB do GitHub Pages). Por isso ficam hospedados fora do branch principal, com **fallback automático** configurado em [`config.json`](config.json):

1. **GitHub Releases (`audios-v1`):** `https://github.com/marceloasl99/espanhol-aulas-para-it/releases/download/audios-v1/`
2. **Internet Archive (espelho):** `https://archive.org/download/espanhol-audio-it-ot/`

Se o primeiro servidor falhar, o player em [`assets/app.js`](assets/app.js) troca automaticamente para o próximo e retoma do mesmo segundo.

---

## 📄 Licença

Este projeto é distribuído sob a [licença MIT](LICENSE) — uso, cópia, modificação e distribuição livres, inclusive para fins comerciais, mantendo o aviso de copyright.

*(Componentes de terceiros mantêm suas próprias licenças: fonte Barlow em OFL, Kokoro em Apache 2.0 e Qwen3-TTS conforme a licença do projeto original.)*

---

<a name="english-version"></a>

<details>
<summary><b>🇺🇸 English version (click to expand)</b></summary>

<br/>

<p align="center">
  <strong>🇦🇷🇪🇸 Spanish in Audio for IT/OT</strong><br/>
  Open-source, free Spanish audio course for Brazilian Portuguese speakers — <b>120 lessons (~30.5 hours of audio)</b>.<br/>
  Focused on <b>Argentine Spanish (80%)</b> contrasted with <b>Peninsular Spanish (20%)</b>, applied to IT, OT/industrial automation, networking, and cybersecurity.
</p>

> ⚠️ **About voices & review.** All 4 voices are AI-generated (Kokoro and Qwen3-TTS) and verified with Whisper (98–100% average script match). No native speaker has reviewed the entire course yet — corrections via issue or pull request are very welcome.

### Structure
- **Phase 1 — Basic (lessons 001–050):** pronunciation, core grammar, and everyday situations (explanations in Portuguese).
- **Phase 2 — Intermediate (lessons 051–090):** verb tenses, subjunctive, real Argentine vs. Spanish usage, and workplace communication (mixed PT/ES).
- **Phase 3 — Advanced IT/OT (lessons 091–120):** industrial networks, cybersecurity, AI governance, and executive communication (mostly Spanish).

Every lesson follows the same 5 blocks: concept of the day, examples & AR/ES contrast, dialogue, active shadowing drill, and quick closing challenge — paired with a 1-page printable A4 cheat sheet.

### How it was built
- **Two TTS engines:** **Kokoro (`pf_dora`, Apache 2.0)** runs on CPU for Brazilian Portuguese narration; **Qwen3-TTS `1.7B-Base`** clones clean reference recordings in `vozes/qwen/` for Lucía (Buenos Aires), Martín (Rosario), and Diego (Madrid) using `float32` precision on NVIDIA Tesla T4 GPUs to avoid long-utterance repetition loops.
- **Voice refinement:** human-approved voice selection, custom IT/OT pronunciation lexicon (`docs/AUDIO.md`, section 5), automated Whisper (`whisper-large-v3-turbo`) transcription check with regeneration below 80% similarity, duration sanity checks, per-voice loudness matching, and final normalization (`-19 LUFS`, `-1.5 dB` peak, 128 kbps mono, 44.1 kHz).
- **Distributed Kaggle generation:** 15,878 unique utterances (10,579 Spanish + 5,299 narrator) generated via `colab/kaggle/enviar.py` on **2× T4 GPU** Kaggle kernels (Spanish) and **CPU-only** kernels (narrator), then assembled locally with `ffmpeg`.
- **Dual-host audio fallback:** all 120 MP3s (1.63 GB) are hosted on **GitHub Releases (`audios-v1`)** with automatic failover to **Internet Archive** configured in `config.json` and handled seamlessly by `assets/app.js`.

### License
Released under the [MIT License](LICENSE). Third-party components keep their respective licenses (Barlow font: OFL; Kokoro: Apache 2.0; Qwen3-TTS: original project license).

<p align="right"><a href="#top">⬆️ Back to top</a></p>

</details>
