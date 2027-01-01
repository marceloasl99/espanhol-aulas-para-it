# Registro de decisões do projeto

Este arquivo guarda o que foi decidido, o que mudou em relação ao plano original
(`plano-do-curso-de-espanhol-para-it-ot.md`) e por quê. Cada item tem um estado:
**aprovada**, **aguardando aprovação** ou **para depois**.

Última atualização: 31/12/2026.

---

## Decisões aprovadas

### D1. Os áudios ficam para uma etapa posterior
Primeiro saem o curso (roteiros e teoria), o site e a documentação. A forma de
gerar os áudios será escolhida depois. O edge-tts está descartado: a qualidade
ficou ruim.

### D2. A qualidade do áudio não pode ser ruim
O áudio publicado terá no mínimo 128 kbps. Se o tamanho não couber no GitHub,
os arquivos ficam hospedados em outro lugar.

### D3. A duração da aula é livre
Os 20 minutos do plano original eram uma sugestão inicial, e não uma regra.

### D4. Os 5 ajustes ao plano original serão feitos
Os 5 ajustes e os 3 achados novos foram aprovados em 31/12/2026. Os pontos de
espanhol foram conferidos nas fontes listadas no fim deste arquivo.

### D5. O repositório é público
O curso fica em um repositório público do GitHub, sem dados pessoais e sem
nomes de empresas reais.

### D6. Só o MP3 é guardado
Não há cópia sem perdas (WAV ou FLAC). O roteiro é a fonte: um áudio pode ser
gerado de novo a qualquer momento.

### D7. Modelos menores fazem o trabalho repetitivo
O modelo principal escreve o guia de estilo e as aulas-piloto e revisa o
espanhol. Modelos menores escrevem o site, os scripts e as demais aulas,
seguindo o guia e as aulas-piloto. O script `tools/curso.py` confere o formato
sem custo.

### D8. Toda aula tem revisão independente do espanhol
As três aulas-piloto foram revisadas por um segundo modelo, sem acesso às
minhas conclusões. Ele não achou erro de conjugação, mas fez 16 apontamentos,
todos corrigidos. Os mais importantes viraram regra no guia de estilo. A mesma
revisão vale para as 117 aulas restantes.

---

## Os 5 ajustes (aprovados em 31/12/2026)

### Ajuste 1. Duração e tamanho do roteiro
- **Antes:** áudios de 20 minutos, blocos com horário fixo (`00:00 – 03:00` etc.)
  e roteiros de 2.600 a 3.000 palavras em todas as fases.
- **Depois:**
  - Duração livre, entre 15 e 25 minutos, conforme o conteúdo da aula.
  - Os 5 blocos continuam na mesma ordem, com proporção aproximada em vez de
    horário: conceito (15%), exemplos e contraste (25%), diálogo (25%),
    treino ativo (25%) e desafio (10%).
  - Tamanho do roteiro: 1.800 a 2.400 palavras no básico; 2.000 a 3.000 no
    intermediário e no avançado. As faixas foram calibradas com as três
    aulas-piloto, que ficaram com 1.900 a 2.100 palavras e 17 a 18 minutos.
  - Nenhuma aula é esticada para bater meta de tempo.
  - O script de conferência estima a duração de cada roteiro, somando as
    palavras de cada idioma e as pausas.
- **Por quê:** no básico, o espanhol é falado devagar e há muitas pausas para
  repetir. Com 3.000 palavras, a aula passaria de 25 minutos.

### Ajuste 2. Aula 01, vogais
- **Antes:** "O som do espanhol: Alfabeto, vogais abertas e a diferença entre o
  `LL/Y` na Argentina (*sheísmo*) e na Espanha."
- **Depois:** "O som do espanhol: alfabeto, as 5 vogais (sempre iguais: sem som
  aberto ou fechado, sem nasal e sem enfraquecer no fim da palavra) e a
  diferença do `LL/Y` na Argentina (*sheísmo*) e na Espanha."
- **Por quê:** o espanhol tem só 5 sons de vogal. Não existe a diferença entre
  "é" e "ê" ou entre "ó" e "ô". Abrir a vogal, nasalizar e trocar o "o" final
  por "u" são justamente as marcas do sotaque brasileiro que a aula deve tirar.

### Ajuste 3. Aula 02, Z/C
- **Antes:** "`Z/C` (seseo argentino vs. ceceo espanhol)"
- **Depois:** "`Z/C` (seseo argentino vs. *distinción* espanhola)"
- **Por quê:** na maior parte da Espanha, `S` e `Z/C` têm sons diferentes
  (*casa* não soa como *caza*). O nome disso é *distinción*. O *ceceo* é outro
  fenômeno: pronunciar também o `S` com o som do `Z`, o que ocorre em partes da
  Andaluzia. A aula explica que muita gente chama tudo de "ceceo".

### Ajuste 4. Marcação de vozes no roteiro
- **Antes:** o roteiro só previa a marca `[PAUSA 4s]`.
- **Depois:**
  - Toda fala começa com a voz e o idioma: `[NARRADOR|pt-BR]`, `[LUCÍA|es-AR]`,
    `[MARTÍN|es-AR]`, `[DIEGO|es-ES]`.
  - Elenco fixo de 4 vozes no curso inteiro:
    - **NARRADOR (pt-BR):** explica em português.
    - **LUCÍA (es-AR):** voz argentina principal. Dá os exemplos e conduz as
      explicações em espanhol nas fases 2 e 3.
    - **MARTÍN (es-AR):** segunda voz argentina, para os diálogos.
    - **DIEGO (es-ES):** voz da Espanha, para os contrastes.
  - Toda palavra ou frase em espanhol que o aluno deve aprender é dita por uma
    voz nativa, em linha própria. O narrador não pronuncia os exemplos.
  - Marcas de apoio: `[PAUSA Ns]` para o aluno repetir e `[LENTO]` para fala
    devagar no básico.
- **Por quê:** uma mesma voz lendo português e espanhol misturados é a causa
  mais comum de áudio sintético ruim. Com a voz e o idioma marcados, o roteiro
  serve para qualquer ferramenta de voz e também para gravação com pessoas.

### Ajuste 5. Formato e hospedagem dos áudios
- **Antes:** MP3 de 64 a 96 kbps mono, na pasta `audios/` do repositório.
- **Depois:**
  - MP3 de 128 kbps, mono, 44,1 kHz.
  - Só o MP3 é guardado (decisão D6).
  - O site lê o endereço dos áudios de um campo de configuração. Trocar a
    hospedagem é mudar uma linha.
  - Enquanto o arquivo não existir, a aula mostra "Áudio em breve" e a teoria
    funciona normalmente.
- **Por quê:** a 128 kbps, uma aula de 20 minutos tem cerca de 19 MB e o curso
  todo, cerca de 2,3 GB. O GitHub Pages aceita sites de até 1 GB. Mesmo a
  64 kbps o curso não caberia (1,15 GB).
- **Nota sobre a qualidade:** para voz em mono, 128 kbps já está no topo; acima
  disso a diferença não se ouve. O que define a qualidade é a voz e a gravação
  original, e não a compressão.

---

## Achados novos na releitura (aprovados em 31/12/2026)

### E1. Três vícios de sotaque brasileiro que faltam na grade
- **B/V:** em espanhol os dois têm o mesmo som. Entra na Aula 01, junto do
  alfabeto (a Argentina diz *be larga* e *ve corta*; a Espanha diz *uve*).
- **TI/DI:** não viram "tchi" e "dji" (*tío*, *día*). Entra na Aula 02.
- **L final:** não vira "u" (*Brasil*, *hotel*, *mal*). Entra na Aula 02.

### E2. Aula 28, "soporte"
*Soporte* significa o mesmo que "suporte" em português, então não é falso
cognato. Proposta: trocar por *largo* (= comprido), um dos erros mais comuns
de brasileiros.

### E3. Rótulos de nível (A1 a C1)
As 120 aulas somam cerca de 40 horas de áudio. Sozinhas, elas não levam ao C1.
Proposta: manter os rótulos como nível do conteúdo de cada fase e dizer no
README, com honestidade, que o curso é uma base guiada e pede prática fora dele.

---

## Para depois

- **Como gerar os áudios:** a escolher (sem edge-tts). Os roteiros já saem
  prontos para qualquer opção, por causa do Ajuste 4.
- **Onde hospedar os áudios:** a escolher. Opções a avaliar: GitHub Releases,
  Cloudflare R2 e Internet Archive.

---

## Fontes usadas na conferência

- Seseo, ceceo e distinción: Real Academia Española, *Diccionario panhispánico
  de dudas*, verbetes [seseo](https://www.rae.es/dpd/seseo) e
  [ceceo](https://www.rae.es/dpd/ceceo).
- B e V com o mesmo som e os nomes das letras: Real Academia Española,
  *Diccionario panhispánico de dudas*, verbetes [b](https://www.rae.es/dpd/b) e
  [v](https://www.rae.es/dpd/v).
- Limite de 1 GB por site: [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits).
