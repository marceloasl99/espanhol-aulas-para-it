# Guia de áudio

**Situação:** os áudios ainda não existem. Este guia fixa o formato final e
descreve como eles serão gerados, para que qualquer ferramenta de voz possa ser
usada depois. A escolha da ferramenta está em aberto. O edge-tts foi descartado
pela qualidade.

## 1. Formato final

| Item | Valor |
| :--- | :--- |
| Formato | MP3 |
| Taxa | 128 kbps, constante |
| Canais | Mono |
| Amostragem | 44,1 kHz |
| Volume | Normalizado em cerca de -19 LUFS, com pico máximo de -1,5 dB |
| Nome | `modulo-MM/aula-NNN.mp3` (por exemplo, `modulo-01/aula-001.mp3`) |

Para voz em mono, 128 kbps já está no topo: acima disso a diferença não se
ouve. O que define a qualidade é a voz escolhida, e não a compressão.

Só o MP3 é guardado. Como o roteiro é a fonte, um áudio pode ser gerado de novo
a qualquer momento.

## 2. Onde os áudios ficam

A 128 kbps, uma aula de 20 minutos tem cerca de 19 MB, e o curso inteiro, cerca
de 2,3 GB. O GitHub Pages aceita sites de até 1 GB, então os áudios ficam
**fora do repositório**.

O site monta o endereço de cada áudio assim: `audioBase` + `modulo-MM/aula-NNN.mp3`.
O `audioBase` está no arquivo `config.json`, na raiz:

```json
{ "audioBase": "audios/" }
```

Para usar outra hospedagem, basta trocar esse valor pelo endereço completo da
pasta dos áudios. A hospedagem ainda será escolhida. Opções a avaliar: GitHub
Releases, Cloudflare R2 e Internet Archive.

Depois de publicar áudios, rode `python tools/curso.py indice` com os arquivos
na pasta local `audios/`, para o site saber quais aulas já têm áudio.

## 3. Como escolher a voz

O curso depende de 4 vozes fixas (ver `docs/GUIA_DE_ESTILO.md`). Uma ferramenta
de voz só serve se cumprir todos estes pontos:

1. **Sotaque argentino de verdade** nas vozes da Lucía e do Martín: voseo bem
   entoado e o som de "ch" no `LL` e no `Y`. Voz de "espanhol neutro" não serve.
2. **Sotaque da Espanha** na voz do Diego, com a diferença entre `S` e `Z`.
3. **Português do Brasil natural** no narrador.
4. As mesmas 4 vozes, estáveis, nas 120 aulas.
5. Controle de velocidade, para as falas marcadas com `[LENTO]`.
6. Licença que permita publicar os áudios em um projeto aberto.

Antes de gerar o curso todo, gerar 1 minuto da Aula 001 e 1 minuto da Aula 091
em cada ferramenta candidata, e comparar.

## 4. Como o áudio é montado a partir do roteiro

O roteiro já traz tudo o que a geração precisa:

| No roteiro | Na geração do áudio |
| :--- | :--- |
| `[NARRADOR\|pt-BR]`, `[LUCÍA\|es-AR]`, `[MARTÍN\|es-AR]`, `[DIEGO\|es-ES]` | Escolhe a voz e o idioma da fala |
| `[LENTO]` | Fala mais devagar (cerca de 75% da velocidade) |
| `[PAUSA Ns]` | Silêncio de N segundos, para o aluno repetir |
| Linha em branco entre falas | Silêncio curto, de cerca de meio segundo |
| Títulos (`#`, `##`) | Não são falados |

Passos:

1. Ler o roteiro e separar as falas, uma por linha.
2. Gerar o áudio de cada fala com a voz indicada.
3. Juntar as falas na ordem, com os silêncios.
4. Normalizar o volume e exportar em MP3.

Comando de exportação com o `ffmpeg`:

```bash
ffmpeg -i aula-001.wav -ac 1 -ar 44100 -af loudnorm=I=-19:TP=-1.5:LRA=11 -codec:a libmp3lame -b:a 128k aula-001.mp3
```

## 5. Léxico de pronúncia

Os roteiros escrevem as siglas como elas são (IP, VLAN, PLC). Na geração do
áudio, cada sigla é trocada pela forma falada abaixo. Toda aula que traz uma
sigla nova acrescenta uma linha aqui.

| Escrito | Falado em espanhol |
| :--- | :--- |
| IP | i pe |
| VLAN | vi lan |
| PLC | pe ele ce |
| UPS | u pe ese |
| DHCP | de hache ce pe |
| RJ | erre jota |
| CPD | ce pe de |
| switch | suich |
| router | ruter |
| firewall | fáiruol |
| patch cord | pach cord |
| gateway | guéituei |
