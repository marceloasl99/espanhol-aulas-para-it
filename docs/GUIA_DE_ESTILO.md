# Guia de estilo: como escrever uma aula

Este guia é o contrato do curso. Toda aula, escrita por pessoa ou por IA, segue
estas regras. O script `tools/curso.py validar` confere as regras de formato.

Cada aula tem dois arquivos:

| Arquivo | Caminho | O que é |
| :--- | :--- | :--- |
| Roteiro | `roteiros/modulo-MM/aula-NNN-roteiro.md` | Tudo o que é falado no áudio |
| Apoio | `apoio/modulo-MM/aula-NNN-apoio.md` | Teoria resumida, no máximo 1 página A4 |

`MM` é o módulo com 2 dígitos e `NNN` é a aula com 3 dígitos. Os arquivos são
UTF-8. A grade das 120 aulas está em `PLANO_CURSO.md`.

---

## 1. O aluno

- Brasileiro adulto, profissional de tecnologia e automação industrial (IT/OT).
- Não sabe espanhol. O objetivo é falar o espanhol da **Argentina**.
- Ouve no ônibus, sem olhar para a tela. Depois revê a página de apoio em 2 minutos.
- Quer ser tratado como colega: tom direto, claro e leve, sem infantilizar e sem
  entusiasmo forçado.

## 2. As 4 vozes

O curso inteiro usa sempre as mesmas 4 vozes.

| Marca | Quem é | Papel |
| :--- | :--- | :--- |
| `[NARRADOR\|pt-BR]` | Guia brasileiro, sem nome | Explica em português |
| `[LUCÍA\|es-AR]` | Engenheira de redes, de Buenos Aires | Voz argentina principal: exemplos, treino e, nas fases 2 e 3, explicações em espanhol |
| `[MARTÍN\|es-AR]` | Técnico de automação, de Rosario | Segunda voz argentina, nos diálogos |
| `[DIEGO\|es-ES]` | Analista de cibersegurança, de Madri | Voz da Espanha, nos contrastes |

Regras das vozes:

1. **Toda palavra ou frase em espanhol que o aluno deve aprender é dita por uma
   voz nativa, em linha própria.** O narrador não pronuncia os exemplos.
   Ele pode dizer nomes de termos e nomes próprios (voseo, Buenos Aires).
2. Lucía e Martín falam sempre espanhol rioplatense. Diego fala sempre espanhol
   peninsular. Nenhum dos três fala português.
3. Diego aparece em todas as aulas, mas pouco: 1 a 3 contrastes por aula
   (cerca de 20% do espanhol nas aulas em que o contraste é o tema, menos nas demais).
4. As pessoas e situações são fictícias. Não usar nomes de empresas reais nem
   dados de pessoas reais.

O cenário é sempre o mesmo, para o curso ter continuidade:

- A empresa não tem nome: é *la empresa*. A Lucía trabalha em *la oficina de
  Buenos Aires*. O Martín chegou à empresa na Aula 001 e passa boa parte do
  tempo em *la planta* (a fábrica).
- O Diego trabalha em *la oficina de Madrid*, do mesmo grupo. Ele participa por
  chamada ou em visitas.
- O aluno é *el colega de Brasil*. Ele não tem voz: quando a cena pede uma fala
  dele, entra uma pausa para o aluno responder, e depois uma voz dá uma
  resposta possível.
- Ferramentas citadas na grade (Teams, Zoom, Slack, WhatsApp), protocolos e
  normas (Modbus, OPC UA, ISA/IEC 62443) podem ser ditos pelo nome. Fabricantes,
  clientes e fornecedores, não: é *el proveedor*, *el cliente*, *el fabricante*.

## 3. Formato do roteiro

O roteiro tem só quatro tipos de linha. Qualquer outra coisa é erro.

```text
# Aula 001 — Título da aula

## Bloco 1 — Conceito do dia

[NARRADOR|pt-BR] Uma fala do narrador, em uma linha só.

[LUCÍA|es-AR] [LENTO] Yo me llamo Lucía.

[PAUSA 4s]
```

1. **Título:** `# Aula NNN — Título` (uma vez, na primeira linha).
2. **Bloco:** os 5 títulos abaixo, exatamente assim e nesta ordem:
   - `## Bloco 1 — Conceito do dia`
   - `## Bloco 2 — Exemplos e contraste`
   - `## Bloco 3 — Diálogo`
   - `## Bloco 4 — Treino ativo`
   - `## Bloco 5 — Desafio rápido`
3. **Fala:** `[VOZ|idioma] texto`, ou `[VOZ|idioma] [LENTO] texto` para fala devagar.
   Uma fala por linha, com linha em branco entre as falas.
4. **Pausa:** `[PAUSA Ns]` sozinha na linha, com `N` em segundos inteiros.

### Regras de escrita para áudio

- Frases curtas. Uma ideia por fala. No máximo 45 palavras por fala.
- Dentro da fala só entra texto corrido: sem negrito, itálico, listas, tabelas,
  emojis ou parênteses.
- Nada de referência visual ("como você vê", "na tabela abaixo"). O aluno não
  está olhando.
- Números por extenso, nos dois idiomas (*ciento noventa y dos*, "vinte").
- Sem abreviações ("etc.", "ex."). Siglas ficam como se escrevem (IP, VLAN, PLC);
  a pronúncia de cada sigla entra no léxico de `docs/AUDIO.md`.
- Para soletrar, escrever o nome das letras (*be larga*, *hache*).
- Espanhol com a ortografia completa: acentos, `ñ`, `¿` e `¡`.
- Palavras citadas dentro de uma fala ficam entre aspas duplas.

O gerador de voz trabalha fala por fala, com um idioma fixo para cada voz e sem
ver as falas vizinhas. Por isso:

- **Cada fala em um idioma só.** As vozes em espanhol não citam palavras em
  português. Se a comparação com o português for necessária, quem a faz é o
  narrador. O narrador só diz em espanhol nomes de termos e nomes próprios.
- **Cada fala se entende sozinha.** Nada de frase partida em duas falas.
  Palavras soltas vão em lista, com ponto entre elas (*Café. Hotel. Pero.*).
- **Sem símbolos.** Escrever *por ciento*, *arroba*, *barra*, *guion*, *punto
  com*. A pontuação é a simples: ponto, vírgula, dois-pontos, interrogação e
  exclamação.
- **Termo em inglês usado em espanhol** (*firewall*, *switch*, *uptime*) entra
  no léxico de `docs/AUDIO.md`, com a forma falada.

### O que vai em cada bloco

| Bloco | Peso | Conteúdo |
| :--- | :---: | :--- |
| 1. Conceito do dia | 15% | Abertura curta, gancho com a aula anterior e a regra do dia, explicada com clareza |
| 2. Exemplos e contraste | 25% | A regra em frases reais. Como se fala na Argentina e a diferença na Espanha |
| 3. Diálogo | 25% | Diálogo realista com o tema do dia. Depois, o que o aluno precisa notar |
| 4. Treino ativo | 25% | 6 a 8 frases-chave para repetir em voz alta, com pausas |
| 5. Desafio rápido | 10% | 3 mini-desafios com pausa para responder, a resposta, e o fecho da aula |

**Abertura (Bloco 1).** Uma fala curta com o número e o tema da aula. Nada de
introdução longa. Nas fases 1 e 2 abre o narrador; na fase 3 abre a Lucía, em espanhol.

**Diálogo (Bloco 3).** Situações de trabalho e de viagem de um profissional de
IT/OT. Depois do diálogo, o narrador (ou a Lucía, na fase 3) comenta 3 a 5 pontos.
Na fase 1, o narrador também diz o que cada trecho significa.

**Treino ativo (Bloco 4).** Cada frase segue este padrão:

```text
[NARRADOR|pt-BR] Frase um.

[LUCÍA|es-AR] [LENTO] Hoy llueve mucho.

[PAUSA 4s]

[LUCÍA|es-AR] Hoy llueve mucho.

[PAUSA 4s]
```

A pausa tem de 3 a 6 segundos: quanto mais longa a frase, maior a pausa.

**Desafio rápido (Bloco 5).** Cada desafio segue este padrão, e o bloco termina
com o fecho: uma fala de resumo, o tema da próxima aula e a despedida.

```text
[NARRADOR|pt-BR] Desafio um. Como você diz: "Hoje chove muito"?

[PAUSA 5s]

[LUCÍA|es-AR] Hoy llueve mucho.
```

### Tamanho, duração e idiomas por fase

A duração é livre, entre **15 e 25 minutos**. Nenhuma aula é esticada para bater meta.

| Fase | Aulas | Palavras no roteiro | Idiomas |
| :--- | :---: | :---: | :--- |
| 1. Básico | 001–050 | 1.800 a 2.400 | Explicação em português. Espanhol nos exemplos, no diálogo e no treino. Até a aula 020, o diálogo é todo `[LENTO]` |
| 2. Intermediário | 051–090 | 2.000 a 3.000 | Explicação mista: o narrador cuida dos pontos difíceis e a Lucía explica o resto em espanhol claro. Diálogo em velocidade natural |
| 3. Avançado IT/OT | 091–120 | 2.000 a 3.000 | A Lucía conduz em espanhol. O narrador fala no máximo 10% das palavras, só em notas de vocabulário |

O validador estima a duração assim: narrador a 145 palavras por minuto, espanhol
a 150, espanhol `[LENTO]` a 100, mais as pausas e meio segundo entre as falas.

## 4. Regras de espanhol

- **Variante principal: rioplatense.** Voseo sempre (*vos tenés*, *vos sos*,
  *vení*, *decime*), *ustedes* no plural e vocabulário argentino
  (*computadora*, *celular*, *auto*, *colectivo*, *subte*, *acá*, *recién*).
- **Espanha só como contraste**, na voz do Diego: *tú* e *vosotros*, *ordenador*,
  *móvil*, *coche*, pretérito perfecto (*he hecho*).
- Registro profissional e cordial. Gíria argentina só a partir do Módulo 8, onde
  ela é o tema. Palavrão não entra.
- Palavras com sentido diferente entre os países recebem aviso (por exemplo,
  *coger* é neutro na Espanha e vulgar na Argentina).
- **Progressão:** usar só a gramática já ensinada até aquela aula, conforme o
  `PLANO_CURSO.md`. Vocabulário novo pode aparecer no diálogo, desde que seja
  explicado em seguida.
- **Fase 3:** o conteúdo técnico de IT/OT precisa estar correto. Na dúvida sobre
  um termo, preferir o que se usa de fato no trabalho na Argentina e registrar a
  variante da Espanha.

### Cuidados aprendidos nas aulas-piloto

- **Regra com "sempre" ou "nunca" precisa ser conferida.** Se houver exceção que aparece na própria aula, ela tem de ser dita (exemplo: o `Y` soa "ch" na Argentina, menos quando é vogal, como em *hoy* e *soy*).
- **Contraste Argentina e Espanha muda uma coisa por vez.** Se a diferença é o tempo do verbo, as outras palavras da frase ficam iguais.
- **Só é regional o que é regional de fato.** Se a forma existe nos dois países, a tabela diz isso.
- **Comparação com o português só quando o som é o mesmo.** Palavra parecida não é palavra igual.
- **Toda aula passa por uma revisão independente do espanhol** antes de ser publicada.

## 5. Formato do apoio (1 página A4)

Limites: **no máximo 350 palavras**, tabela com até 7 linhas e 3 colunas, frases
curtas. Os 5 títulos são exatamente estes, nesta ordem:

```markdown
# Aula 001 — Título da aula

*Fase 1 · Módulo 1 — Nome do módulo*

## 📌 Resumo da regra

De 3 a 5 linhas com a regra do dia.

## 🇦🇷 vs. 🇪🇸 Tabela rápida

| | 🇦🇷 Argentina | 🇪🇸 Espanha |
| :--- | :--- | :--- |
| item | forma argentina | forma espanhola |

## 💬 5 frases de ouro

1. **Frase em espanhol.** — Tradução.

## ⚠️ Alerta de portunhol

- ❌ *errado* → ✅ **certo**: explicação em uma linha.

## ✍️ Mini-treino

1. Pergunta.

**Gabarito:** 1) resposta · 2) resposta · 3) resposta
```

- As 5 frases de ouro saem do roteiro, de preferência do Treino ativo.
- O alerta de portunhol traz 1 ou 2 erros típicos de brasileiros no tema da aula.
- O mini-treino tem exatamente 3 questões (preencher lacuna ou traduzir).
- Markdown permitido: títulos, parágrafo, negrito, itálico, `código`, listas,
  tabela e citação. Sem imagens e sem HTML.

## 6. Registro de conteúdo

Ao terminar uma aula, acrescentar uma entrada em `docs/REGISTRO_DE_CONTEUDO.md`
com: regra ensinada, frases-chave, vocabulário novo e contrastes Argentina e
Espanha. Antes de escrever uma aula, ler o registro das anteriores, para
reaproveitar vocabulário e não repetir nem adiantar conteúdo.

## 7. Conferência antes de entregar

1. `python tools/curso.py validar NNN` sem erros.
2. Todo espanhol revisado: conjugação do voseo, acentos, `¿` e `¡`.
3. Gabarito do mini-treino conferido com as perguntas.
4. Nenhum exemplo em espanhol na boca do narrador.
5. Entrada nova no registro de conteúdo.
6. `python tools/curso.py indice` para atualizar a lista do site.
