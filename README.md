# 🇦🇷🇪🇸 Espanhol em Áudio para IT/OT

Curso aberto de espanhol para brasileiros, em 120 aulas de áudio, do básico ao
profissional. O foco é o **espanhol da Argentina** (80%), com contrastes com a
Espanha (20%), aplicado ao trabalho em tecnologia, automação industrial, redes
e cibersegurança.

Cada aula tem um áudio de 15 a 25 minutos, feito para ouvir no ônibus, e uma
página de teoria para rever em 2 minutos.

**▶️ Site do curso:** <https://marceloasl99.github.io/espanhol-aulas-para-it/>

## Situação atual

| Parte | Situação |
| :--- | :--- |
| Grade das 120 aulas | Pronta ([`PLANO_CURSO.md`](PLANO_CURSO.md)) |
| Site com player e teoria | Pronto |
| Aulas-piloto (001, 051 e 091) | Prontas: roteiro e teoria |
| Outras 117 aulas | A escrever, depois da aprovação das aulas-piloto |
| Áudios | A gerar. A forma de gravação ainda será escolhida ([`docs/AUDIO.md`](docs/AUDIO.md)) |

Enquanto o áudio de uma aula não existe, o site mostra "Áudio em breve" e a
aula pode ser estudada pelo roteiro e pela teoria.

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
rápido. O áudio usa sempre as mesmas 4 vozes: um narrador brasileiro, dois
argentinos (Lucía e Martín) e um espanhol (Diego).

Os níveis (A1 a C1) indicam o nível do conteúdo de cada fase. As 120 aulas
somam cerca de 40 horas: são uma base guiada, e chegar de fato a esses níveis
pede prática fora do curso.

## Como usar o site

1. Abra o site no celular e escolha a aula.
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
docs/                 Guia de estilo, guia de áudio, decisões e registro de conteúdo
tools/curso.py        Conferência das aulas e geração da lista do site
```

| Documento | Para que serve |
| :--- | :--- |
| [`docs/GUIA_DE_ESTILO.md`](docs/GUIA_DE_ESTILO.md) | As regras para escrever uma aula: formato, vozes, tamanho e idiomas |
| [`docs/AUDIO.md`](docs/AUDIO.md) | Formato dos áudios, hospedagem e como eles serão gerados |
| [`docs/DECISOES.md`](docs/DECISOES.md) | O que foi decidido no projeto e por quê |
| [`docs/REGISTRO_DE_CONTEUDO.md`](docs/REGISTRO_DE_CONTEUDO.md) | O que cada aula já ensinou, para manter a progressão |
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

## Como publicar no GitHub Pages

1. No repositório, abra **Settings** e depois **Pages**.
2. Em **Source**, escolha **Deploy from a branch**.
3. Em **Branch**, escolha `main` e a pasta `/ (root)`, e salve.
4. Em cerca de um minuto, o site aparece no endereço do topo deste arquivo.

O arquivo `.nojekyll` faz o GitHub servir os arquivos `.md` como estão.

## Licença

A definir. Enquanto não houver um arquivo de licença, todos os direitos são
reservados aos autores.
