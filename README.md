# 🇦🇷🇪🇸 Espanhol em Áudio para IT/OT

Curso aberto de espanhol em áudio para brasileiros, em **120 aulas** (~35 horas
de áudio), do básico ao profissional. O foco é o **espanhol da Argentina**
(80%, *voseo* e pronúncia rioplatense), com contrastes com a **Espanha** (20%),
aplicado ao dia a dia de tecnologia, automação industrial (OT), redes e
cibersegurança.

Cada aula traz um áudio de 15 a 20 minutos — feito para ouvir no ônibus, sem
precisar olhar para a tela — e uma folha de resumo de 1 página pronta para
revisar em 2 minutos ou salvar em PDF.

**▶️ Site do curso:** <https://marceloasl99.github.io/espanhol-aulas-para-it/>

## Situação atual

| Parte | Situação |
| :--- | :--- |
| Grade das 120 aulas | Pronta ([`PLANO_CURSO.md`](PLANO_CURSO.md)) |
| Roteiro e teoria das 120 aulas | Prontos e conferidos pelo validador |
| Site com player e teoria | Pronto, responsivo para celular e modo escuro |
| Vozes (Dora, Lucía, Martín, Diego) | Aprovadas pelo ouvido (Kokoro + Qwen3-TTS) |
| Gerador de áudio | Pronto ([`tools/audio.py`](tools/audio.py)) + scripts Kaggle ([`colab/kaggle/`](colab/kaggle/)) |
| Áudios das 120 aulas | **120 / 120 prontos** (~1,6 GB em MP3 local; hospedagem externa via Internet Archive ou GitHub Releases — [`docs/AUDIO.md`](docs/AUDIO.md)) |
| Revisão por falante nativo | A fazer. As dúvidas em aberto estão em [`docs/REVISAO.md`](docs/REVISAO.md) |

Enquanto o áudio de uma aula não existe, o site mostra "Áudio em breve" e a
aula pode ser estudada pelo roteiro e pela teoria.

As 3 aulas-piloto (001, 051 e 091) foram escritas à mão. As outras 117 foram
escritas por um modelo de linguagem, a partir do guia de estilo e da grade, e
cada uma passou por uma revisão independente de espanhol e de didática. Ainda
assim, nenhum falante nativo leu o curso: correções são bem-vindas.

## Como o curso funciona

- **Fase 1, Básico (aulas 001 a 050):** pronúncia, gramática de base e situações
  do dia a dia. Explicação em português.
- **Fase 2, Intermediário (aulas 051 a 090):** tempos verbais, subjuntivo,
  espanhol real da Argentina e da Espanha e comunicação no trabalho. Explicação
  mista.
- **Fase 3, Avançado IT/OT (aulas 091 a 120):** redes industriais,
  cibersegurança, IA e liderança. Quase tudo em espanhol.

Toda aula tem os mesmos 5 blocos: conceito do dia, exemplos e contraste
Argentina e Espanha, diálogo, treino ativo (repetir em voz alta) e desafio
rápido. O áudio usa sempre as mesmas 4 vozes, geradas por computador: a
narradora brasileira (Dora), dois argentinos (Lucía e Martín) e um espanhol
(Diego).

Os níveis (A1 a C1) indicam o nível do conteúdo de cada fase. As 120 aulas
somam cerca de 35 horas de áudio: são uma base guiada, e chegar de fato a
esses níveis pede prática fora do curso.

## Como usar o site

1. Abra o site no celular. O botão no alto continua de onde você parou, e o
   mapa das três fases leva direto a qualquer módulo.
2. Ouça com o fone. Os botões do fone e a tela bloqueada controlam o áudio.
3. Use os saltos de 15 segundos para repetir um trecho, e a velocidade
   (0,85× a 1,5×) se precisar.
4. Depois do áudio, abra o **Resumo (1 pág.)**. Ele também pode ser impresso
   ou salvo em PDF.
5. O site guarda no próprio aparelho onde você parou e quais aulas concluiu.

## O que há no repositório

```text
index.html, assets/   Site (HTML, CSS e JavaScript puros, sem dependências)
aulas.json            Lista das 120 aulas, gerada por tools/curso.py
config.json           Endereço onde ficam os áudios
PLANO_CURSO.md        Grade das 120 aulas
roteiros/             Roteiro de cada aula: tudo o que é falado no áudio
apoio/                Teoria de cada aula, no máximo 1 página A4
docs/                 Guia de estilo, guia de áudio, decisões, registro e revisão
tools/curso.py        Conferência das aulas, lista do site e publicação dos áudios
tools/audio.py        Geração do áudio das aulas a partir dos roteiros
tools/requirements-audio.txt   Pacotes que o gerador de áudio pede
vozes/qwen/           Gravação de referência de Lúcia, Martín e Diego
colab/                Scripts para gerar no Kaggle e no Colab
```

| Documento | Para que serve |
| :--- | :--- |
| [`docs/GUIA_DE_ESTILO.md`](docs/GUIA_DE_ESTILO.md) | As regras para escrever uma aula: formato, vozes, tamanho e idiomas |
| [`docs/AUDIO.md`](docs/AUDIO.md) | Passo a passo para gerar os áudios com o Qwen3-TTS, conferir e publicar |
| [`docs/DECISOES.md`](docs/DECISOES.md) | O que foi decidido no projeto e por quê |
| [`docs/REGISTRO_DE_CONTEUDO.md`](docs/REGISTRO_DE_CONTEUDO.md) | O que cada aula já ensinou, para manter a progressão |
| [`docs/REVISAO.md`](docs/REVISAO.md) | Como as aulas foram revisadas e as dúvidas que ficaram para um falante nativo |
| [`plano-do-curso-de-espanhol-para-it-ot.md`](plano-do-curso-de-espanhol-para-it-ot.md) | O plano original, guardado como referência |

## Como rodar no computador

É preciso ter Python 3. Na pasta do projeto:

```bash
python -m http.server 8000
```

Depois, abra <http://localhost:8000>. O site não funciona abrindo o
`index.html` direto do disco, porque ele carrega as aulas por rede.

## Como escrever ou corrigir uma aula

1. Leia o [`docs/GUIA_DE_ESTILO.md`](docs/GUIA_DE_ESTILO.md) e as aulas-piloto.
2. Crie ou edite os dois arquivos da aula, em `roteiros/` e `apoio/`.
3. Confira e atualize a lista do site:

```bash
python tools/curso.py validar 12    # confere a aula 12 (sem número, confere todas)
python tools/curso.py indice        # atualiza o aulas.json
```

4. Acrescente a aula ao [`docs/REGISTRO_DE_CONTEUDO.md`](docs/REGISTRO_DE_CONTEUDO.md).

Correções de espanhol são muito bem-vindas, principalmente de falantes nativos
da Argentina e da Espanha. Abra uma *issue* ou um *pull request*.

## Como gerar e publicar os áudios

O roteiro é a fonte do áudio. A narradora usa o
[Kokoro](https://github.com/thewh1teagle/kokoro-onnx), que roda só com o
processador. As vozes em espanhol usam o
[Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS), que pede uma placa de vídeo
NVIDIA. Os dois são abertos e gratuitos. O resumo do caminho:

```bash
python tools/audio.py ambiente       # confere se o computador está pronto
python colab/kaggle/enviar.py preparar   # ou gere as falas no Kaggle (docs/AUDIO.md, 3.6)
python tools/audio.py gerar 1        # gera a Aula 001, para ouvir e aprovar
python tools/audio.py conferir 1     # um modelo ouve cada fala e compara com o roteiro
python tools/audio.py gerar todas    # gera o curso; se parar, o mesmo comando continua
python tools/curso.py envio          # junta os MP3 em uma pasta, para subir
python tools/curso.py indice         # atualiza a lista do site
```

A instalação, os cuidados, a hospedagem dos arquivos e o que ainda não foi
testado estão no [`docs/AUDIO.md`](docs/AUDIO.md).

## Como publicar no GitHub Pages

1. No repositório, abra **Settings** e depois **Pages**.
2. Em **Source**, escolha **Deploy from a branch**.
3. Em **Branch**, escolha `main` e a pasta `/ (root)`, e salve.
4. Em cerca de um minuto, o site aparece no endereço do topo deste arquivo.

O arquivo `.nojekyll` faz o GitHub servir os arquivos `.md` como estão.

A fonte do site é a [Barlow](https://github.com/jpt/barlow), guardada em
`assets/fontes/` com a licença dela (OFL).

## Como este projeto foi feito

Toda a geração de áudio foi desenhada para rodar de forma reprodutível a partir
dos roteiros em Markdown, sem depender de serviços pagos de TTS.

### Arquitetura de vozes e motores

| Personagem | Papel | Motor | Detalhes |
| :--- | :--- | :--- | :--- |
| **Dora** | Narradora (português) | [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) (`kokoro-v1.0`) | Voz brasileira `pf_dora` (`pt-br`), licença Apache 2.0; roda só em CPU |
| **Lucía** | Espanhol da Argentina (Buenos Aires) | [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) `1.7B-Base` | Clonagem zero-shot a partir de `vozes/qwen/lucia.wav` e `lucia.txt` |
| **Martín** | Espanhol da Argentina (Rosario) | Qwen3-TTS `1.7B-Base` | Clonagem zero-shot a partir de `vozes/qwen/martin.wav` e `martin.txt` |
| **Diego** | Espanhol da Espanha (Madri) | Qwen3-TTS `1.7B-Base` | Clonagem zero-shot a partir de `vozes/qwen/diego.wav` e `diego.txt` |

- **Por que dois motores:** o Qwen3-TTS entrega excelente naturalidade e
  sotaque regional em espanhol (sheísmo/zheísmo argentino em `LL`/`Y` e
  *distinción* espanhola em `C`/`Z`), mas não foi tão consistente em português.
  O Kokoro (`pf_dora`) resolveu a narração brasileira com estabilidade, rapidez
  e licença aberta.
- **Precisão na GPU:** nas placas NVIDIA Tesla T4 (sem suporte nativo a
  `bfloat16`), o Qwen3-TTS roda em `float32`, evitando loops de repetição em
  falas mais longas (`float16` travava em alguns trechos).

### Refinamento e aprovação das vozes

1. **Testes e seleção:** foram comparadas vozes desenhadas via
   `Qwen3-TTS-1.7B-VoiceDesign`, opções do Kokoro e gravações de referência
   limpas até chegar à combinação final das 4 vozes (`Dora`, `Lucía`, `Martín`
   e `Diego`), validada pelo ouvido em uma apresentação única de 51 segundos
   (`apresentacao.mp3`).
2. **Gravações de referência (`vozes/qwen/`):** frases inteiras, sem ruído e
   com meio segundo de silêncio no final, acompanhadas da transcrição exata em
   `.txt` (`colab/referencias.py`).
3. **Léxico de pronúncia (`docs/AUDIO.md`, seção 5):** siglas e termos técnicos
   de IT/OT (`PLC`, `VLAN`, `SCADA`, `firewall`, `troubleshooting`, `Zero Trust`
   etc.) são convertidos para a forma falada apenas nas vozes em espanhol,
   respeitando diferenças regionais (ex.: `VPN` e `wifi` no Diego).
4. **Conferência automática com Whisper:** cada fala gerada no Kaggle passa por
   transcrição automática (`whisper-large-v3-turbo`) comparada com o roteiro.
   Falas abaixo de 80% de semelhança são descartadas e regeneradas
   automaticamente (atingindo média de 98–100% nas aulas geradas).
5. **Controle de duração e volume:** falas com duração fora do esperado para o
   tamanho do texto são refeitas até 3 vezes; na montagem, cada voz é igualada
   em volume e o MP3 final é normalizado (`-19 LUFS`, pico `-1,5 dB`, 128 kbps
   mono, 44,1 kHz).
6. **Cache por hash de conteúdo:** cada fala única (incluindo repetições de
   *shadowing*) é salva uma única vez em `audios/_cache/` com chave baseada no
   texto, voz, ritmo e versão do modelo/referência. Se uma frase ou linha do
   léxico mudar, só as falas afetadas são regeradas.

### Geração distribuída no Kaggle

Como o curso soma **~15.878 falas únicas** (10.579 em espanhol + 5.299 da
narradora), a geração foi dividida e executada no Kaggle:

- **Vozes em espanhol (`colab/kaggle/enviar.py espanhol`):** blocos enviados
  para instâncias privadas com **2× NVIDIA Tesla T4** rodando em paralelo
  (metade das aulas em cada placa). Em cada bloco, o Kaggle gera as falas com
  Qwen3-TTS, confere com Whisper, refaz o que foi descartado e compacta tudo em
  ZIPs de cache.
- **Narradora (`colab/kaggle/enviar.py narradora`):** blocos em máquinas **só
  com CPU** (sem consumir cota de GPU), rodando Kokoro em paralelo.
- **Montagem local (`tools/audio.py gerar`):** baixa os ZIPs para
  `audios/_cache/` e monta os 120 MP3s finais localmente usando `ffmpeg`, com
  as pausas `[PAUSA Ns]` e o ritmo `[LENTO]` (85% da velocidade sem alterar o
  tom).

### Principais scripts

| Arquivo | Função |
| :--- | :--- |
| [`tools/curso.py`](tools/curso.py) | Valida os 120 roteiros/apoios, gera `aulas.json`, prepara `audios/_envio/` e confere arquivos online |
| [`tools/audio.py`](tools/audio.py) | Pipeline completo de síntese (Kokoro + Qwen3-TTS + fallback Gemini), léxico, cache, Whisper e montagem MP3 |
| [`colab/kaggle/enviar.py`](colab/kaggle/enviar.py) | Empacota código/vozes em dataset privado, dispara blocos no Kaggle e baixa os ZIPs para `audios/_cache/` |
| [`colab/kaggle/aulas.py`](colab/kaggle/aulas.py) | Orquestrador executado dentro do Kaggle que divide as aulas entre as 2 GPUs T4 |
| [`colab/kaggle/falas_es.py`](colab/kaggle/falas_es.py) | Gera e conta falas separadamente por grupo (espanhol ou narradora), sem montar o MP3 |
| [`colab/referencias.py`](colab/referencias.py) | Corta e prepara as gravações de referência de `vozes/qwen/` |
| [`colab/apresentacao.py`](colab/apresentacao.py) | Gera o áudio de apresentação com as 4 vozes juntas para aprovação |

## Licença

Este projeto é distribuído sob a [licença MIT](LICENSE) — uso, cópia,
modificação e distribuição livres, inclusive para fins comerciais, mantendo o
aviso de copyright.

*(Componentes de terceiros mantêm suas próprias licenças: fonte Barlow em OFL,
Kokoro em Apache 2.0 e Qwen3-TTS conforme a licença do projeto original.)*
