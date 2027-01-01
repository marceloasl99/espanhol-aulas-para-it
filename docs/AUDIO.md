# Guia de áudio

Este guia é o passo a passo para gerar os áudios das 120 aulas em um
computador com placa NVIDIA, conferir o resultado e publicar os arquivos.

**Situação em 01/01/2027**

- Os 120 roteiros estão prontos. Nenhum áudio de aula completa foi gerado.
- O gerador (`tools/audio.py`) usa o Qwen3-TTS, que roda no próprio computador,
  sem custo e sem cota.
- O Qwen3-TTS de verdade rodou só no processador, em um teste curto: criou as
  4 vozes e gerou o começo da Aula 001. **Falta a primeira geração em placa
  NVIDIA, e falta alguém ouvir o resultado.** A seção 9 separa o que foi
  testado do que não foi.
- O Gemini TTS, do Google, teve as vozes aprovadas pelo ouvido, mas a cota
  gratuita é de 10 pedidos por dia. Ele continua no script como segunda opção
  (anexo A).

**O caminho inteiro, em uma tela**

```bash
python tools/audio.py ambiente        # 1. o computador está pronto?
python tools/audio.py vozes-qwen --opcoes 3   # 2. só se quiser trocar as vozes
python tools/audio.py gerar 1         # 3. gera a Aula 001
python tools/audio.py conferir 1      # 4. um modelo ouve cada fala
python tools/audio.py gerar todas     # 5. gera o curso
python tools/audio.py conferir todas --descartar   # 6. aponta as falas ruins
python tools/audio.py gerar todas     # 7. refaz as falas descartadas
python tools/curso.py envio           # 8. junta os MP3 para subir
python tools/curso.py online          # 9. confere o que já subiu
python tools/curso.py indice          # 10. atualiza a lista do site
```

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
ouve. O que define a qualidade é a voz, e não a compressão.

Só o MP3 é guardado. Como o roteiro é a fonte, um áudio pode ser gerado de novo
a qualquer momento.

**Tamanho do curso**, pela contagem de palavras e de pausas dos roteiros:

| Medida | Valor estimado |
| :--- | :--- |
| Duração de uma aula | 16 a 20 minutos (média de 17) |
| Duração do curso | cerca de 35 horas |
| Fala a gerar | cerca de 22 horas, em 15.878 falas diferentes |
| MP3 das 120 aulas | cerca de 2 GB |

## 2. Preparar o computador

O que é preciso: Windows ou Linux, uma placa NVIDIA (o projeto foi pensado para
uma RTX 4060, de 8 GB) e cerca de 20 GB livres no disco.

| Vai para o disco | Tamanho |
| :--- | :--- |
| Modelo que imita a voz (`Qwen3-TTS-12Hz-1.7B-Base`) | 4,5 GB |
| Modelo que desenha a voz (`Qwen3-TTS-12Hz-1.7B-VoiceDesign`), só para trocar as vozes | 4,5 GB |
| Modelo que confere as falas (`whisper-large-v3-turbo`) | 1,6 GB |
| Falas guardadas em `audios/_cache/` | cerca de 4 GB |
| MP3 das aulas e a cópia para envio | cerca de 4 GB |

Os modelos são baixados sozinhos na primeira vez em que cada comando roda.
Não é preciso conta nem chave.

**Passo 1. Programas de base.** Instale o Git, o Python 3.12 e o `ffmpeg`. No
Windows, pelo PowerShell:

```powershell
winget install Git.Git
winget install Python.Python.3.12
winget install Gyan.FFmpeg
```

Feche e abra o PowerShell depois de instalar. O driver da placa NVIDIA precisa
estar atualizado.

**Passo 2. O projeto.**

```powershell
git clone https://github.com/marceloasl99/espanhol-aulas-para-it.git
cd espanhol-aulas-para-it
```

**Passo 3. Um ambiente só para o áudio.** O Qwen3-TTS pede versões exatas de
alguns pacotes. Um ambiente separado evita briga com o que já existe no
computador.

```powershell
py -3.12 -m venv .venv-audio
.venv-audio\Scripts\Activate.ps1
```

A linha do PowerShell passa a começar com `(.venv-audio)`. **Repita o segundo
comando toda vez que abrir um PowerShell novo para gerar áudio.** Se o Windows
recusar o script, rode antes
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

**Passo 4. O PyTorch com CUDA, antes de tudo.** No Windows, o PyTorch que vem
junto com os outros pacotes não usa a placa de vídeo. Por isso ele é instalado
primeiro, do endereço próprio:

```powershell
python -m pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu128
```

**Passo 5. O Qwen3-TTS.**

```powershell
python -m pip install -r tools/requirements-audio.txt
```

**Passo 6. Conferir.**

```powershell
python tools/audio.py ambiente
```

O comando mostra uma linha por item. O que importa é a linha do PyTorch: ela
precisa dizer `com CUDA` e trazer o nome da placa. No fim, o comando diz
`Tudo pronto` quando não falta nada.

Dois avisos aparecem em todo comando e podem ser ignorados: `flash-attn is
not installed` e `SoX could not be found`. Nenhum dos dois é necessário.

## 3. Gerar os áudios

### 3.1 Ouvir e escolher as 4 vozes

Cada personagem tem uma **gravação de referência** de cerca de 10 segundos, na
pasta `vozes/qwen/`, e o texto dela em um arquivo `.txt` de mesmo nome. O
Qwen3-TTS imita essa gravação em todas as falas do personagem. A mesma
gravação vale para as 120 aulas, e é isso que mantém a voz igual.

**O repositório já traz 4 vozes**, criadas no teste de 01/01/2027 pelo próprio
Qwen3-TTS, a partir de uma descrição em texto (idade, sotaque, jeito de
falar). **Ninguém as ouviu ainda.** Comece por aí: abra os 4 arquivos `.wav`
de `vozes/qwen/` em qualquer player.

| Personagem | O que a voz precisa ter |
| :--- | :--- |
| Narrador | Português do Brasil natural, sem sotaque de Portugal |
| Lucía e Martín | Sotaque de Buenos Aires: o `LL` e o `Y` com som de "ch" (*yo*, *calle*, *llave*) |
| Diego | Sotaque de Madri: o `Z` e o `C` com a língua entre os dentes (*ciberseguridad*, *centro*, *ciudad*) |

Se as 4 servirem, este passo acabou. Para trocar alguma, crie opções e escolha:

```powershell
python tools/audio.py vozes-qwen --voz lucia --opcoes 3
python tools/audio.py escolher-voz lucia 2
```

O primeiro comando cria 3 opções da voz em `vozes/qwen/opcoes/`. Sem o
`--voz`, cria 3 opções de cada personagem. O segundo põe a opção escolhida no
lugar da voz oficial. Na primeira vez, o modelo que desenha vozes é baixado
(4,5 GB). A descrição e a frase de cada voz ficam no começo de
`tools/audio.py`, em `VOZES_QWEN`. Se nenhuma opção servir, mude a descrição
e rode de novo.

**O ponto mais incerto do projeto é o sotaque argentino.** Não se sabe se a voz
desenhada por descrição sai com o som de "ch". Se não sair, há dois caminhos:

- **Usar uma gravação de verdade.** Coloque em `vozes/qwen/` um arquivo WAV de
  5 a 15 segundos (`lucia.wav`, `martin.wav`), com uma pessoa só, sem música e
  sem ruído, e no `.txt` de mesmo nome o texto exato que é falado. A pessoa
  gravada precisa autorizar o uso.
- **Usar as amostras aprovadas do Gemini** como referência (anexo A). Os termos
  de uso do Google não falam de vozes, mas proíbem "replicar qualquer
  componente dos serviços". Não está claro se isso cobre este uso. A decisão é
  do dono do projeto.

Trocar a gravação de um personagem muda todas as falas dele. Por isso a
escolha vem antes de gerar o curso. Depois de escolher, guarde as vozes no
repositório (`git add vozes/qwen`), para que outro computador gere a mesma
voz. Se a gravação for de uma pessoa de verdade, lembre que o repositório é
público.

### 3.2 Gerar e aprovar a Aula 001

```powershell
python tools/audio.py gerar 1
```

O comando mostra cada fala gerada e, de tempos em tempos, a velocidade
("2,0x o tempo real" quer dizer 2 minutos de fala por minuto de espera) e o
tempo que falta. No fim, o MP3 fica em `audios/modulo-01/aula-001.mp3`.

Ouça a aula inteira. A lista do que conferir está na seção 6. Em seguida, peça
a conferência automática:

```powershell
python tools/audio.py conferir 1
```

Um modelo de transcrição (Whisper) ouve cada fala e compara com o roteiro. As
falas com menos de 80% de semelhança aparecem na tela, com o texto do roteiro,
o que o modelo ouviu e o nome do arquivo em `audios/_cache/`, para ouvir. Isso
pega fala cortada, palavra trocada, fala inventada e idioma errado. **Não
avalia sotaque nem naturalidade.** O modelo também erra, principalmente em
falas de uma ou duas palavras: trate a lista como triagem, e não como sentença.

Gere também uma aula técnica, que tem mais siglas e termos em inglês, para
ouvir a tabela de pronúncia da seção 5:

```powershell
python tools/audio.py gerar 91
python tools/audio.py conferir 91
```

### 3.3 Gerar o curso

```powershell
python tools/audio.py gerar todas
```

- **Pode parar e continuar.** Cada fala pronta fica guardada. Se a geração
  parar (queda de luz, computador desligado, `Ctrl+C`), o mesmo comando
  continua de onde parou. As aulas com MP3 pronto são puladas.
- **Pode ser em partes:** `gerar 1-10`, `gerar 11-20`, `gerar 37 41 58`.
- **Para acompanhar:** `python tools/audio.py situacao` mostra quantas aulas
  estão prontas, em andamento e por gerar.
- **O tempo total não foi medido em placa NVIDIA.** A Aula 001 dá a medida: o
  curso tem cerca de 22 horas de fala, então a "2,0x o tempo real" seriam 11
  horas, e a "0,5x", 44 horas.

### 3.4 Conferir e refazer as falas ruins

```powershell
python tools/audio.py conferir todas --descartar
python tools/audio.py gerar todas
python tools/audio.py conferir todas
```

Com `--descartar`, as falas apontadas saem da fila (o arquivo vira
`<nome>.reprovado-1.wav` e continua lá, para quem quiser ouvir). O `gerar`
seguinte refaz só essas falas e remonta só as aulas atingidas. Uma fala
reprovada duas vezes não é mais descartada sozinha: é sinal de que o modelo de
transcrição pode estar errado, e ela fica para o ouvido.

Para trocar uma fala por decisão própria, depois de ouvir a aula, diga a aula
e um pedaço do texto da fala, como está no roteiro:

```powershell
python tools/audio.py descartar 2 "Mañana es jueves"
python tools/audio.py gerar 2
```

O `descartar` tira da fila todas as falas da aula que contêm esse texto (a
versão lenta e a normal, se houver as duas), e o `gerar` faz outras. Cada
geração sai um pouco diferente. Apagar o arquivo à mão em `audios/_cache/` não
basta: o script entende que o cache foi limpo e mantém o MP3 que já existe.

### 3.5 Quando algo muda depois

O `gerar` sabe o que precisa ser refeito:

| O que mudou | O que o `gerar` refaz |
| :--- | :--- |
| Uma fala do roteiro | Só essa fala, e o MP3 da aula |
| Uma linha da tabela de pronúncia | As falas em espanhol que usam o termo, e os MP3 dessas aulas |
| A gravação de referência de um personagem | Todas as falas desse personagem |
| O modelo (`--modelo 0.6B`) | Todas as falas |

O comando `situacao` mostra como "MP3 antigo" as aulas que ficaram para trás.

## 4. Como o áudio é montado a partir do roteiro

| No roteiro | Na geração do áudio |
| :--- | :--- |
| `[NARRADOR\|pt-BR]`, `[LUCÍA\|es-AR]`, `[MARTÍN\|es-AR]`, `[DIEGO\|es-ES]` | Escolhe a voz e o idioma da fala |
| `[LENTO]` | A fala é gerada normal e esticada para 85% da velocidade, sem mudar o tom |
| `[PAUSA Ns]` | Silêncio de N segundos, para o aluno repetir |
| Linha em branco entre falas | Silêncio curto, de cerca de meio segundo |
| Títulos (`#`, `##`) | Não são falados |

O script faz estes passos:

1. Lê o roteiro. Cada linha de fala vira um pedido de voz. Uma fala repetida
   (como as dos treinos) é gerada uma vez só.
2. Nas vozes em espanhol, troca siglas e termos em inglês pela forma falada
   (seção 5).
3. Gera as falas em lotes da mesma voz e guarda cada uma em `audios/_cache/`.
   Uma fala curta ou longa demais para o tamanho do texto é gerada de novo, até
   3 vezes.
4. Iguala o volume das vozes e junta tudo na ordem, com os silêncios.
5. Normaliza o volume final e exporta em MP3, com o `ffmpeg`.

Pastas que o script cria (nenhuma sobe para o repositório, fora `vozes/`):

| Pasta | O que guarda |
| :--- | :--- |
| `vozes/qwen/` | As 4 gravações de referência e os textos delas |
| `audios/modulo-MM/` | Os MP3 prontos |
| `audios/_cache/` | Cada fala gerada (WAV), o registro da geração e da conferência |
| `audios/_receitas/` | O que definiu cada MP3, para saber quando ele ficou antigo |
| `audios/_envio/` | Cópia dos MP3 em uma pasta só, para subir (seção 7) |

A pasta `audios/_cache/` pode ser apagada quando o curso estiver publicado. Sem
ela, mudar uma fala obriga a gerar a aula inteira de novo.

Opções úteis do `gerar`:

| Opção | Para que serve |
| :--- | :--- |
| `--modelo 0.6B` | Usa o modelo menor (2,5 GB), se faltar memória na placa |
| `--lote 2` | Gera menos falas de cada vez (o padrão é 4). O script já diminui sozinho quando a memória acaba |
| `--max 10` | Gera só 10 falas por aula nesta rodada, para um teste rápido |
| `--parcial` | Monta um MP3 com o começo da aula, até a primeira fala que falta |
| `--sem-lexico` | Não troca as siglas pela forma falada (para comparar) |
| `--refazer` | Monta o MP3 de novo, mesmo estando em dia |

## 5. Léxico de pronúncia

Os roteiros escrevem as siglas e os termos em inglês como eles são (`PLC`,
`firewall`). Na geração, as vozes em espanhol recebem a forma falada da tabela
abaixo. A voz do narrador, em português, não passa pela tabela.

- Sigla em maiúsculas só é trocada quando está escrita igual (`MES` é trocada,
  *mes* não).
- As outras entradas valem com maiúscula ou minúscula e aceitam um `s` de
  plural (`firewalls`). Plural com `es` precisa de linha própria (`switches`).
- A terceira coluna vale só para o Diego, quando a Espanha fala diferente.
- Toda aula que traz um termo novo acrescenta uma linha aqui.

**As formas abaixo são um ponto de partida e ainda não foram ouvidas com o
Qwen3-TTS.** Para decidir uma linha, gere a aula com e sem a tabela
(`--sem-lexico`) e compare. Se a voz já fala bem o termo como ele é escrito,
apague a linha.

| Escrito | Falado | Na voz do Diego |
| :--- | :--- | :--- |
| IP | i pe | |
| VLAN | vilan | |
| PLC | pe ele ce | |
| UPS | u pe ese | |
| DHCP | de hache ce pe | |
| RJ | erre jota | |
| CPD | ce pe de | |
| DMZ | de eme zeta | |
| SCADA | escada | |
| HMI | hache eme i | |
| IA | i a | |
| OPC UA | o pe ce u a | |
| VPN | ve pe ene | uve pe ene |
| PROFINET | profinet | |
| OIDC | o i de ce | |
| USB | u ese be | |
| SAML | sámel | |
| PIN | pin | |
| TCP | te ce pe | |
| CRC | ce erre ce | |
| SUBE | sube | |
| SMTP | ese eme te pe | |
| TI | te i | |
| OT | o te | |
| ISA | isa | |
| IEC | i e ce | |
| MAC | mac | |
| PAM | pam | |
| ACL | a ce ele | |
| MES | mes | |
| ERP | e erre pe | |
| RTU | erre te u | |
| RS | erre ese | |
| SD WAN | ese de uan | |
| SL | ese ele | |
| SRA | ese erre a | |
| IAM | i a eme | |
| SSO | ese ese o | |
| MFA | eme efe a | |
| XML | equis eme ele | |
| DRP | de erre pe | |
| RPO | erre pe o | |
| RTO | erre te o | |
| CAPEX | cápex | |
| OPEX | ópex | |
| KPI | ka pe i | |
| NIS | nis | |
| A R | a erre | |
| E R | e erre | |
| I R | i erre | |
| plan B | plan be | |
| línea C | línea ce | |
| línea D | línea de | |
| switch | suich | |
| switches | suiches | |
| router | rúter | |
| firewall | fáiruol | |
| gateway | guéituei | |
| patch cord | pach cord | |
| patchera | pachera | |
| notebook | nóutbuk | |
| wifi | uaifai | güifi |
| mail | meil | |
| mouse | maus | |
| pendrive | pendraiv | |
| backup | bácap | |
| ticket | tíquet | |
| living | líving | |
| placard | placar | |
| check-in | chek in | |
| check-out | chek aut | |
| a full | a ful | |
| call | col | |
| slide | eslaid | |
| script | escript | |
| stock | estoc | |
| uptime | áptaim | |
| zoom | zum | |
| loop | lup | |
| dump | damp | |
| modo run | modo ran | |
| rollback | rólbac | |
| broadcast | bródcast | |
| heartbeat | járbit | |
| failover | féilover | |
| firmware | fírmuer | |
| hardening | járdening | |
| ransomware | ránsomuer | |
| troubleshooting | trábolshuting | |
| conduit | cónduit | |
| security levels | sekiúriti lévels | |
| Zero Trust | sirou trast | |
| Shadow AI | shádou ei ai | |
| war room | uor rum | |
| feedback | fídbac | |
| roadmap | róudmap | |
| Ethernet | éternet | |
| OAuth | o aut | |
| Purdue | perdiú | |
| hackearon | jaquearon | |

## 6. O que ouvir na primeira geração

Ouça a Aula 001 inteira e uma aula técnica (a 091) antes de gerar o curso.

1. **Sotaque.** O som de "ch" no `LL` e no `Y` da Lucía e do Martín. O `Z` e o
   `C` do Diego. O português do narrador.
2. **A mesma voz do começo ao fim.** Cada fala é gerada sozinha. Se a voz de um
   personagem mudar de uma fala para outra, troque a gravação de referência por
   uma mais limpa e mais longa (10 a 15 segundos).
3. **Começo e fim das falas.** Um estalo, um resto da gravação de referência
   no começo ou uma palavra cortada no fim.
4. **Falas muito curtas**, como *Vos sos.*, *¡Chau!* e *Dale*. É onde uma voz
   sintética mais erra.
5. **Fala lenta.** As falas com `[LENTO]` saem a 85% da velocidade. Se ficar
   artificial, mude `RITMO_LENTO`, no começo de `tools/audio.py`.
6. **Palavras em espanhol na voz do narrador.** O narrador fala português, mas
   diz nomes de letras e algumas palavras soltas (*eñe*, *mate*, *vos*).
7. **Letras e siglas.** Letras soletradas (aula 010), e-mails ditados (aula
   038) e as siglas da tabela da seção 5.
8. **Volume.** As 4 vozes precisam soar no mesmo nível.
9. **Pausas.** O tempo de repetir precisa caber na pausa que vem depois da
   fala.

Os revisores das aulas também deixaram uma lista de pontos que só o áudio
resolve, por aula, em `docs/REVISAO.md`, seção 3. Os mais importantes são as
reduções da aula 076 (*Tá*, *pa'*, *cansao*) e a ironia da aula 078.

## 7. Publicar os áudios

Os MP3 somam cerca de 2 GB. O GitHub Pages aceita sites de até 1 GB e o Git
recusa arquivos de mais de 100 MB, então **os áudios ficam fora do
repositório**. O site só precisa saber o endereço da pasta onde eles estão.

### 7.1 Como o site acha o áudio

O endereço de cada áudio é o `audioBase`, do arquivo `config.json`, mais o nome
do arquivo:

```json
{ "audioBase": "audios/" }
```

Com esse valor, que é o de hoje, o site procura os áudios na pasta `audios/`
do próprio computador. Serve para ouvir em casa, com
`python -m http.server 8000`. Para o site publicado, o `config.json` aponta
para a hospedagem:

```json
{ "audioBase": "https://archive.org/download/IDENTIFICADOR/", "audioPastas": false }
```

O campo `"audioPastas": false` diz que lá os arquivos estão todos na mesma
pasta, com o nome `aula-001.mp3`, e não dentro de `modulo-01/`.

### 7.2 Onde hospedar

Três serviços gratuitos foram testados em 01/01/2027, com arquivos de verdade:

| | Internet Archive | GitHub Releases | Hugging Face |
| :--- | :--- | :--- | :--- |
| Entrega o arquivo como áudio | Sim | Não: como arquivo para baixar | Sim |
| Endereço | Fixo | Temporário, vale cerca de 1 hora | Temporário |
| Deixa avançar e voltar no áudio | Sim | Sim | Sim |
| Conta nova | Sim | Não | Sim |
| Limite | 1 TB por item | 2 GB por arquivo, 1.000 por versão | "Melhor esforço" na conta gratuita |
| Tocou no Edge e no Firefox | Sim | Sim, em simulação | Sim |
| Tocou no iPhone | Não testado | Não testado | Não testado |

**Escolha proposta: Internet Archive.** É o único dos três que entrega o
arquivo já como áudio e em endereço fixo, que são as condições mais seguras
para tocar em qualquer aparelho. É um acervo público sem fins lucrativos, feito
para guardar esse tipo de material. O GitHub Releases é a segunda opção: não
pede conta nova e o player já se recupera quando o endereço temporário vence,
mas não se sabe se o iPhone aceita o arquivo do jeito que o GitHub entrega.

Qualquer que seja a escolha, **suba primeiro só a Aula 001 e teste no
computador e no celular** antes de subir as outras 119.

### 7.3 Passo a passo no Internet Archive

**1. Junte os MP3 em uma pasta só.**

```powershell
python tools/curso.py envio
```

O comando copia os MP3 prontos para `audios/_envio/`, com os nomes
`aula-001.mp3` a `aula-120.mp3`. Ele pode ser repetido: só copia o que mudou.

**2. Crie uma conta** em <https://archive.org/account/signup>. É gratuita.

**3. Crie o item com a Aula 001.** Um "item" é a página que guarda os
arquivos. No site, clique em **Upload** e depois em **Upload Files**, e
arraste só o `aula-001.mp3`. Preencha:

| Campo | O que colocar |
| :--- | :--- |
| Page Title | `Espanhol em Áudio para IT/OT` |
| Page URL | O identificador, por exemplo `espanhol-audio-it-ot`. Só letras minúsculas, números e hífen. **Não muda depois.** Anote |
| Description | Uma frase sobre o curso e o endereço do site |
| Subject Tags | `espanhol, curso, áudio, português` |
| Collection | `Community audio` |
| Language | `Portuguese` |

Clique em **Upload and Create Your Item**. O arquivo pode levar de alguns
minutos a algumas horas para ficar disponível.

**4. Aponte o site para o item.** No `config.json`, com o seu identificador:

```json
{ "audioBase": "https://archive.org/download/espanhol-audio-it-ot/", "audioPastas": false }
```

**5. Confira e teste.**

```powershell
python tools/curso.py online     # compara os MP3 daqui com os que estão lá
python tools/curso.py indice     # atualiza a lista do site, consultando a hospedagem
python -m http.server 8000       # abra http://localhost:8000 e toque a Aula 001
```

O `online` precisa dizer "1 aula(s) online e iguais às daqui". No player,
teste tocar, avançar 15 segundos e arrastar a barra até o meio da aula. Depois
publique (passo 7) e repita o teste no celular.

**6. Suba as outras aulas.** Pelo site: na página do item, **Edit** e depois
**Upload files**. Ou pelo programa do próprio Internet Archive, que aguenta
melhor um envio grande:

```powershell
python -m pip install internetarchive
ia configure
ia upload espanhol-audio-it-ot (Get-ChildItem audios\_envio\*.mp3).FullName --checksum --retries 10
```

O `ia configure` pede o e-mail e a senha da conta, uma vez. A opção
`--checksum` pula os arquivos que já estão lá e iguais, então o comando pode
ser repetido se a rede cair. Rode `python tools/curso.py online` de tempos em
tempos, até ele mostrar as 120 aulas.

**7. Publique a lista.**

```powershell
python tools/curso.py indice
git add aulas.json config.json
git commit -m "Publica os áudios"
git push
```

O `indice` marca com áudio só as aulas que a hospedagem de fato entrega. Em
cerca de um minuto, o site publicado mostra o player nessas aulas.

### 7.4 Se a escolha for o GitHub Releases

1. Rode `python tools/curso.py envio`.
2. No repositório, abra **Releases** e **Draft a new release**. Em **Choose a
   tag**, escreva `audios-v1` e crie a tag. Título: `Áudios do curso`.
3. Arraste os MP3 de `audios/_envio/` para a área de arquivos e espere todos
   terminarem de subir. Clique em **Publish release**.
4. No `config.json`:

```json
{ "audioBase": "https://github.com/marceloasl99/espanhol-aulas-para-it/releases/download/audios-v1/", "audioPastas": false }
```

5. Siga os passos 5 e 7 da seção 7.3.

### 7.5 Quando uma aula for gerada de novo

Rode `python tools/curso.py envio`, suba o arquivo de novo com o mesmo nome (no
Internet Archive, o mesmo comando `ia upload`) e confira com
`python tools/curso.py online`. O navegador de quem já ouviu a aula pode
guardar a versão antiga por algum tempo.

## 8. Problemas comuns

| O que aparece | O que fazer |
| :--- | :--- |
| `PyTorch ... sem CUDA`, no `ambiente` | O PyTorch instalado não usa a placa. Rode `python -m pip uninstall -y torch torchaudio` e refaça o passo 4 da seção 2 |
| `O PyTorch não achou a placa NVIDIA` | O mesmo. Confira também se o ambiente `.venv-audio` está ativo e se o driver da placa está atualizado |
| `faltou memória na placa` | O script já diminui o lote sozinho. Se chegar a uma fala por vez e ainda faltar, feche outros programas que usam a placa ou use `--modelo 0.6B` |
| `duração fora do esperado, conferir`, ao lado de uma fala | A fala saiu curta ou longa demais mesmo depois de 3 tentativas. Ouça o arquivo. O `conferir` também vai olhar para ela |
| `Faltam as vozes de referência` | A pasta `vozes/qwen/` está incompleta. Rode `git pull`, ou crie as vozes com `python tools/audio.py vozes-qwen` (seção 3.1) |
| Erro ao importar `numpy` ou `transformers` | Pacotes de outra instalação do Python estão se misturando. Use o ambiente `.venv-audio` e confira se a variável `PYTHONPATH` está vazia (`$env:PYTHONPATH = ""`) |
| O download de um modelo para no meio | Rode o comando de novo: o download continua |
| A geração ficou lenta demais | Veja no Gerenciador de Tarefas se a placa está em uso. Se o `ambiente` mostra `com CUDA` e mesmo assim está lento, tente `--lote 8`, ou `--lote 1` |
| O site mostra "Áudio em breve" em uma aula que já subiu | Rode `python tools/curso.py online` e depois `indice`, e publique o `aulas.json` |
| O player mostra "Reconectando…" | O endereço temporário da hospedagem venceu. O player pede outro e continua do mesmo ponto |

Para testar o encaixe sem placa de vídeo, o script aceita `--dispositivo cpu`.
É lento demais para o curso: serve para gerar meia dúzia de falas.

## 9. O que foi testado e o que falta

**Testado em 01/01/2027, em um notebook sem placa NVIDIA**, com os modelos de
verdade rodando no processador:

- **A instalação:** o pacote `qwen-tts` 0.1.1 em ambiente separado, com
  Python 3.11 e PyTorch para processador.
- **O desenho das vozes:** o modelo `1.7B-VoiceDesign` criou as 4 vozes de
  referência pelo comando `vozes-qwen`. São as que estão em `vozes/qwen/`.
  Cada voz de 10 segundos levou cerca de 2 minutos.
- **A geração:** os dois tamanhos do modelo que imita a voz, o `1.7B-Base`
  (padrão) e o `0.6B-Base`, geraram as 8 primeiras falas da Aula 001 pelo
  comando `gerar`, em lotes, com as 4 vozes. A velocidade no processador ficou
  entre 0,1x e 0,2x o tempo real, o que não serve para o curso.
- **A conferência:** o comando `conferir`, com o modelo de transcrição
  `whisper-small`, ouviu essas falas. A semelhança média com o roteiro foi de
  99% e de 100%, e nenhuma fala foi apontada. As 4 vozes de referência também
  foram transcritas: 3 bateram em 100% com a frase pedida e a da Lucía, em 97%.
- **A montagem** do trecho gerado em MP3, com o volume das 4 vozes igualado.
- **O resto do caminho**, com um modelo de mentira que devolve um apito no
  lugar da voz: várias aulas de uma vez, parada e retomada, falta de memória
  na placa, fala curta demais refeita, troca de uma linha da tabela de
  pronúncia, descarte e nova geração de uma fala, MP3 antigo.
- **O site:** as 120 aulas abrem no Edge em tela de celular, e o resumo de
  cada uma cabe em 1 página A4.
- **O player,** no Edge e no Firefox, com os três jeitos de entregar o
  arquivo, incluindo o endereço temporário que vence no meio da aula.
- **Os comandos `envio`, `online` e `indice`,** com um servidor local e com
  arquivos de verdade do Internet Archive, do GitHub Releases e do Hugging
  Face.

**Não testado:**

- **A geração em placa NVIDIA:** a velocidade, a memória usada e o tamanho de
  lote que cabe em 8 GB.
- **A qualidade das vozes pelo ouvido.** Ninguém ouviu as vozes nem o trecho
  gerado. O modelo de transcrição confirma as palavras, e não o sotaque. Na
  voz de referência da Lucía, ele entendeu *llovía mucho* de outro jeito: pode
  ser o som de "ch" do `LL`, que é o esperado, ou um deslize da voz. Vale
  ouvir esse trecho.
- **A tabela de pronúncia** da seção 5.
- **Uma aula inteira.** O maior trecho gerado com o Qwen3-TTS tem 8 falas e
  1 minuto e meio.
- **O modelo de transcrição padrão** (`whisper-large-v3-turbo`). O teste usou
  o `whisper-small`, pelo mesmo caminho.
- **O envio para a hospedagem.** Nenhum arquivo do curso foi enviado.
- **O Safari e o iPhone.**

**Fatos medidos no player:**

- O Edge e o Chrome só começam a tocar um MP3 depois de receber cerca de 1 MB
  do arquivo (1 minuto de áudio a 128 kbps). Em uma rede lenta, isso é uma
  espera de alguns segundos antes de a aula começar. O Firefox começa com
  cerca de 50 KB.
- Quando o endereço temporário do arquivo vence, os dois navegadores param com
  erro ao avançar no áudio. O player do site pede o endereço de novo, até 2
  vezes, e continua do mesmo ponto.

## Anexo A. Gemini TTS, do Google

**Situação:** vozes aprovadas pelo ouvido em 01/01/2027. A geração está
pausada, por causa da cota gratuita.

O motor continua no script: `python tools/audio.py gerar 1 --motor gemini`.
Ele pede `python -m pip install "google-genai>=2.25.0"` e a chave no arquivo
`.env`, na raiz do projeto, na forma `GEMINI_API_KEY=...`.

### O que o teste mostrou

- O modelo usado foi o `gemini-3.8-flash-tts`.
- A lista de vozes tem sotaque por país. No código de idioma `es-419` há 53
  vozes marcadas como "Argentina Spanish" (30 femininas e 21 masculinas). Em
  `es-ES` há 22 vozes da Espanha, e em `pt-BR`, 107 vozes do Brasil. O código
  `es-AR` não traz nenhuma voz: as argentinas estão dentro de `es-419`.
- A velocidade é pedida em texto, no campo de estilo de cada fala. Isso atende
  a marca `[LENTO]`.
- A saída é WAV de 24 kHz, mono.
- Gerar 28 segundos de fala levou 10 segundos.
- Um pedido pode levar 2 vozes, cada uma com as suas falas.
- O narrador não lê sempre igual a sigla "ch" entre aspas: às vezes diz o som,
  às vezes "cê agá". As duas formas se entendem.

### O limite da cota gratuita

A cota gratuita do `gemini-3.8-flash-tts` é de **10 pedidos por dia**. O número
veio da mensagem de erro do próprio serviço, em 01/01/2027, e a cota volta à
meia-noite do horário do Pacífico (5h em Brasília). Na prática, passaram cerca
de 15 pedidos antes do bloqueio.

| Forma de agrupar | Pedidos por aula | Dias por aula, a 10 pedidos por dia |
| :--- | :--- | :--- |
| Um pedido por trecho entre pausas (padrão) | 34 a 52 | 4 a 6 |
| Um pedido por voz (`--agrupar voz`) | 81 a 101 | 9 a 11 |

Nos dois casos, as 120 aulas levariam mais de um ano. Dois testes para
diminuir o número de pedidos não funcionaram:

- **Juntar vários trechos em um pedido e cortar nas pausas.** As marcas
  `<long pause>`, mesmo repetidas, não criam um silêncio mais longo que os
  outros. Sem isso, não há como achar o ponto de corte com segurança.
- **Repetir o pedido sem esperar.** A biblioteca do Google esconde o erro de
  cota esgotada e fica esperando calada, por horas. O script desliga essa
  espera, mostra o erro e para.

O plano pago do Gemini não tem esse limite diário. Pela tabela de preços e
pelo consumo medido, o curso inteiro custaria entre 45 e 60 dólares. É uma
estimativa: nenhuma aula completa foi gerada para confirmar.

### Vozes aprovadas

| Personagem | Voz | Descrição dada pelo Google |
| :--- | :--- | :--- |
| Narrador | `pt-br-tutor-7` | professor brasileiro, 37 anos |
| Lucía | `es-419-tutor-10` | professora argentina, 39 anos |
| Martín | `es-419-techagent-10` | técnico de suporte argentino, 34 anos |
| Diego | `es-es-training-11` | apresentador espanhol, 31 anos |

As amostras aprovadas estão em `audios/amostras/`, no computador em que o
teste foi feito. Elas não estão no repositório.

### Conferência da pronúncia

Cada trecho foi entregue a um modelo que entende áudio (`gemini-3.8-flash`),
sem o texto original, com o pedido de transcrever e descrever os sons.

| Voz | Texto transcrito | `LL` e `Y` | `C` e `Z` | Sotaque apontado |
| :--- | :--- | :--- | :--- | :--- |
| Lucía | igual ao roteiro | som de "ch" | som de `S` | rioplatense, Buenos Aires |
| Martín | igual ao roteiro | som de "ch" | não havia no trecho | rioplatense |
| Diego | igual ao roteiro | som de "i" consonantal | som de `Z` espanhol | Espanha, Madri |
| Narrador | uma palavra diferente ("eles soam" no lugar de "ele soa") | não se aplica | não se aplica | português do Brasil |

Esta conferência é uma triagem feita por um modelo, e não a avaliação de um
falante nativo.

### Cuidados

- **A chave precisa vir de um projeto sem cobrança.** Um projeto ligado a uma
  conta pré-paga com saldo zero recusa todos os pedidos (erro 402) e não cai
  na cota gratuita.
- **A chave fica no arquivo `.env`**, que está no `.gitignore` e nunca sobe
  para o repositório.
- **Na cota gratuita, o Google usa o conteúdo enviado** para melhorar os
  produtos dele. O que é enviado é só o texto das aulas, que já é público.
- **Um pedido aceita no máximo 2 vozes.** Como a aula tem 4, as falas são
  geradas em grupos e a montagem junta tudo.
