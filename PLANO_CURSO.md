# 🇦🇷🇪🇸 Curso de Espanhol em Áudio: Do Básico ao Profissional (Foco IT/OT)

> **Versão corrigida da grade.** O plano original está em `plano-do-curso-de-espanhol-para-it-ot.md` e cada mudança está explicada em [`docs/DECISOES.md`](docs/DECISOES.md).

> **Projeto Open-Source de Áudio-Aulas + Material de Apoio (120 Episódios)**\
> Um curso progressivo, prático e focado em áudio, desenhado para brasileiros construírem uma base sólida de espanhol (gramática, pronúncia e conversação real) até alcançarem fluência profissional no ambiente de Engenharia, Automação Industrial, Redes e Cibersegurança (IT/OT) — pensado para ser ouvido no ônibus indo para o trabalho, com um resumo visual de 1 página por aula para consulta rápida.

---

## 🎯 Objetivos do Projeto

1. **Base Linguística Sólida (Sem "Portunhol"):** Dominar a gramática essencial, conjugações verbais, preposições, falsos cognatos e pronúncia real do espanhol com calma e repetição inteligente.
2. **Foco Regional Estratégico (80% Argentina / 20% Espanha):**
   * **Foco Principal (Espanhol Rioplatense - Argentina):** Domínio natural do *voseo* (*vos hablás, vos tenés*), fonética característica (*sheísmo/zheísmo* no `LL` e `Y`), vocabulário cotidiano e ritmo de fala real.
   * **Foco Secundário (Espanhol Peninsular - Espanha):** Compreensão do *vosotros*, uso do *pretérito perfecto* e diferenças de vocabulário (ex: *computadora* vs. *ordenador*, *agarrar* vs. *coger*, *auto* vs. *coche*).
3. **Progressão Equilibrada (120 Aulas):**
   * **Fase 1 – Básico (Aulas 01 a 50):** 50 aulas focadas em pronúncia, gramática base e sobrevivência real.
   * **Fase 2 – Intermediário (Aulas 51 a 90):** 40 aulas focadas em fluência, tempos verbais complexos, subjuntivo, espanhol nativo (AR/ES) e comunicação corporativa.
   * **Fase 3 – Avançado IT/OT (Aulas 91 a 120):** 30 aulas aplicando o idioma dominado ao universo de redes industriais, cibersegurança, IA e liderança.
4. **Aprendizado Sem Telas + Fixação Rápida:** Áudios de **15 a 25 minutos** para o trajeto de ônibus + **1 página de material de apoio** para revisar em 2 minutos no celular ou no computador.

> **Sobre os níveis (A1 a C1):** os rótulos indicam o nível do *conteúdo* de cada fase. As 120 aulas somam cerca de 40 horas de áudio: são uma base guiada, e chegar de fato a esses níveis pede prática fora do curso (conversa, leitura e escuta de nativos).

---

## 🎧 Metodologia: Estrutura de Cada Aula

Cada uma das 120 aulas será composta por **dois entregáveis**:

### 1. O Áudio-Aula (15 a 25 minutos — "Modo Ônibus")

A duração é livre: cada aula dura o que o conteúdo pede. Os 5 blocos vêm sempre nesta ordem.

| Bloco | Peso | Objetivo e Conteúdo |
| :--- | :---: | :--- |
| **1. Conceito do Dia** | 15% | Explicação clara e direta do ponto gramatical, fonético ou comunicativo da aula. |
| **2. Exemplos & Contraste (AR vs. ES)** | 25% | Aplicação prática da regra em frases reais, mostrando como se fala na Argentina e a diferença na Espanha. |
| **3. Diálogo / História em Contexto** | 25% | Um diálogo realista em espanhol (velocidade adaptada ao nível da aula) usando o tema do dia. |
| **4. Treino Ativo (*Shadowing* & Repetição)** | 25% | Prática guiada de pronúncia e fixação de 6 a 8 frases-chave, com pausas de 3 a 6 segundos para repetir. |
| **5. Desafio Rápido de Fechamento** | 10% | 3 mini-desafios de tradução ou resposta rápida para testar a retenção antes de o áudio acabar. |

O áudio usa sempre as mesmas 4 vozes: um narrador brasileiro, duas vozes argentinas (Lucía e Martín) e uma voz espanhola (Diego). Todo espanhol a aprender é dito por voz nativa.

### 2. O Material de Apoio Didático (Máximo 1 Página / *Cheat Sheet*)

Um arquivo `.md` (fácil de renderizar no Player Web ou exportar como PDF de 1 página) contendo estritamente:

* **📌 Resumo da Regra (3 a 5 linhas):** A explicação visual da gramática ou conceito do dia.
* **🇦🇷 vs. 🇪🇸 Tabela Rápida:** Comparativo direto de conjugações ou vocabulário (Argentina vs. Espanha).
* **💬 5 Frases de Ouro:** As frases mais importantes do áudio com tradução.
* **⚠️ Alerta de Portunhol:** 1 ou 2 erros clássicos de brasileiros ligados ao tema da aula.
* **✍️ Mini-Treino (3 questões):** 3 exercícios relâmpago (preencher lacuna ou traduzir) com gabarito no rodapé.

---

## 💻 Estrutura do Repositório GitHub & Player Web

O site é hospedado gratuitamente no **GitHub Pages**, para ouvir direto do celular no trajeto:

```text
espanhol-aulas-para-it/
├── index.html              # Player Web responsivo (HTML/CSS/JS puro) + leitor do material de apoio
├── assets/                 # CSS e JavaScript do site
├── aulas.json              # Lista das 120 aulas (gerada por tools/curso.py)
├── config.json             # Endereço onde ficam os áudios
├── README.md               # Apresentação do projeto e link para o player
├── PLANO_CURSO.md          # Este documento com a grade das 120 aulas
├── docs/                   # Guia de estilo, guia de áudio, decisões e registro de conteúdo
├── roteiros/               # Roteiros completos (tudo o que é falado no áudio)
│   └── modulo-01/
│       └── aula-001-roteiro.md
├── apoio/                  # Material de apoio didático (máx. 1 página A4 por aula)
│   └── modulo-01/
│       └── aula-001-apoio.md
└── tools/                  # Scripts de conferência e de geração da lista de aulas
```

Os áudios são arquivos `.mp3` de 128 kbps mono (`modulo-01/aula-001.mp3`). Somados, eles passam do limite de 1 GB do GitHub Pages, então ficam hospedados fora do repositório, no endereço definido em `config.json`.

### Funcionalidades Recomendadas para o Player Web (`index.html`):

* **Botão "Ver Resumo (1 pág.)":** Abre o material de apoio da aula atual na própria tela, sem interromper o áudio.
* **Controle de Velocidade:** `0.85x`, `1.0x`, `1.25x`, `1.5x`.
* **Botões de Salto Rápido:** `-15s` e `+15s` para repetir facilmente os trechos de *shadowing*.
* **Progresso Salvo (`localStorage`):** Marcar aulas concluídas e salvar o minuto exato onde parou.
* **Filtro por Fase e Módulo:** Básico, Intermediário e Avançado.
* **Media Session API:** Controle pelos botões do fone Bluetooth e tela bloqueada do celular.

---

## 📚 Grade Curricular: As 120 Aulas

---

# 🟢 FASE 1: NÍVEL BÁSICO (A1–A2) — A Base Bem Feita (Aulas 01–50)

*Foco total em pronúncia, estrutura da língua, verbos essenciais, situações cotidianas e quebra do "portunhol".*

### Módulo 1: Sons, Sobrevivência e o Básico do Espanhol (Aulas 01–10)

 1. **Aula 01:** O som do espanhol: alfabeto, as 5 vogais (sempre iguais: sem som aberto ou fechado, sem nasal e sem enfraquecer no fim da palavra), o `B/V` com um som só e a diferença do `LL/Y` na Argentina (*sheísmo*) e na Espanha.
 2. **Aula 02:** Consoantes que enganam brasileiros: `J`, `G`, `R/RR`, `Z/C` (seseo argentino vs. *distinción* espanhola), `Ñ` e dois vícios de sotaque: `TI/DI` e `L` final.
 3. **Aula 03:** Cumprimentos, despedidas e apresentações pessoais (formal e informal).
 4. **Aula 04:** Pronomes pessoais: Entendendo *Yo, Vos, Tú, Usted, Nosotros, Ustedes* e *Vosotros*.
 5. **Aula 05:** Os verbos **SER** e **ESTAR**: Conjugação no presente (incluindo *vos sos*) e quando usar cada um.
 6. **Aula 06:** O verbo **HAY** (haver/existir) vs. **ESTÁ/ESTÁN** — descrevendo lugares e ambientes.
 7. **Aula 07:** Artigos definidos e indefinidos (*el, la, los, las, un, una*) e o artigo neutro **LO**.
 8. **Aula 08:** Gênero e número: Palavras que mudam de gênero do português para o espanhol (*el viaje, la leche, el puente, la computadora*).
 9. **Aula 09:** Números, datas, meses, dias da semana e como falar as horas em espanhol.
10. **Aula 10:** Revisão prática do Módulo 1: Apresentando-se e falando dados básicos sem cair no portunhol.

### Módulo 2: Presente do Indicativo e Rotina (Aulas 11–20)

11. **Aula 11:** Presente regular (verbos terminados em `-AR`): *Trabajar, hablar, escuchar* — e a regra de ouro do *voseo* argentino.
12. **Aula 12:** Presente regular (verbos terminados em `-ER` e `-IR`): *Comer, aprender, vivir, escribir*.
13. **Aula 13:** Verbos irregulares essenciais (Parte 1): *Tener, Hacer, Ir, Venir*.
14. **Aula 14:** Verbos irregulares essenciais (Parte 2): *Poder, Querer, Saber, Conocer, Decir*.
15. **Aula 15:** Verbos com mudança vocálica (*E→IE*, *O→UE*): *Empezar, entender, volver, dormir* (e como o *voseo* facilita a vida).
16. **Aula 16:** Verbos reflexivos (*levantarse, llamarse, conectarse, darse cuenta*) para falar da rotina diária.
17. **Aula 17:** Verbos como **GUSTAR**, *encantar, interesar, parecer* e *faltar* (por que não se diz *"yo gusto"*).
18. **Aula 18:** Perguntas essenciais: *¿Qué?, ¿Cuál?, ¿Quién?, ¿Dónde?, ¿Cuándo?, ¿Por qué?* e *¿Cuánto?*.
19. **Aula 19:** Falando da rotina de trabalho e transporte: Do café da manhã ao trajeto de ônibus.
20. **Aula 20:** Revisão prática do Módulo 2: Descrevendo um dia inteiro no presente.

### Módulo 3: Preposições, Pronomes e Falsos Cognatos (Aulas 21–30)

21. **Aula 21:** **MUY** vs. **MUCHO**: Nunca mais erre a diferença entre intensidade e quantidade.
22. **Aula 22:** **POR** vs. **PARA**: As regras práticas que resolvem 90% das dúvidas.
23. **Aula 23:** Preposições de lugar e tempo: *En, a, de, desde, hasta, hacia, entre, sobre*.
24. **Aula 24:** Possessivos (*mi, tu, su, nuestro*) e demonstrativos (*este, ese, aquel* / *acá, ahí, allá*).
25. **Aula 25:** Pronomes de Objeto Direto (*lo, la, los, las*): Substituindo substantivos com naturalidade.
26. **Aula 26:** Pronomes de Objeto Indireto (*me, te, le, nos, les*): *"Te mando el archivo"*, *"Le digo al equipo"*.
27. **Aula 27:** Falsos Cognatos Clássicos (Parte 1): *Acordar, carpeta, oficina, apellido, rato, exquisito*.
28. **Aula 28:** Falsos Cognatos Clássicos (Parte 2): *Embarazada, borracha, cena, salsa, largo, estafa*.
29. **Aula 29:** Comparativos e Superlativos: *Más que, menos que, tan... como, mejor, peor, mayor, menor*.
30. **Aula 30:** Revisão prática do Módulo 3: Corrigindo os 15 erros mais comuns de brasileiros falando espanhol.

### Módulo 4: Vida Cotidiana e Situações Reais (Aulas 31–40)

31. **Aula 31:** No restaurante e no café: Pedindo comida, *medialunas*, café e a conta (Argentina vs. Espanha).
32. **Aula 32:** Transporte e direções: Pegando ônibus (*colectivo/autobús*), metrô (*subte/metro*), táxi e pedindo endereços.
33. **Aula 33:** Aeroporto, hotel e viagens a trabalho: *Check-in*, imigração e imprevistos de viagem.
34. **Aula 34:** Compras, dinheiro e pagamentos: Preços, cartão, troco e negociando em lojas.
35. **Aula 35:** Saúde e bem-estar: Falando de sintomas, farmácia e explicando que não está se sentindo bem.
36. **Aula 36:** Família, amigos e hobbies: Descrevendo pessoas (físico e personalidade) e tempo livre.
37. **Aula 37:** Clima, estações do ano e a casa: Descrevendo ambientes e o tempo lá fora.
38. **Aula 38:** Ao telefone e no WhatsApp: Atendendo ligações, deixando recados e soletrando e-mails/nomes.
39. **Aula 39:** Pedindo ajuda, favores e esclarecimentos com educação (*"¿Me podrías ayudar?"*, *"¿Cómo se dice?"*).
40. **Aula 40:** Revisão prática do Módulo 4: Uma viagem de negócios simulada do aeroporto ao jantar.

### Módulo 5: Passado e Futuro Essenciais (Aulas 41–50)

41. **Aula 41:** Futuro próximo (**IR A + infinitivo**): Falando de planos, metas e próximos passos.
42. **Aula 42:** Gerúndio (*Estar + -ando/-iendo*): Falando do que está acontecendo agora (*"Estoy revisando el servidor"*).
43. **Aula 43:** **Pretérito Indefinido** (Passado simples — Regulares): Ações concluídas no passado (*ayer trabajé, hablé, comí*).
44. **Aula 44:** **Pretérito Indefinido** (Irregulares mais usados): *Fui, estuve, tuve, hice, dije, pude, puse, vine*.
45. **Aula 45:** **Pretérito Perfecto Compuesto** (*he trabajado, he hecho*): Por que a Espanha usa muito e a Argentina quase não usa.
46. **Aula 46:** **Pretérito Imperfecto** (*trabajaba, tenía, era, iba*): Descrevendo hábitos passados e cenários.
47. **Aula 47:** Expressões de tempo no passado e futuro: *Ayer, anteayer, la semana pasada, recién, pasado mañana, dentro de poco*.
48. **Aula 48:** Contando o que aconteceu: Narrando um imprevisto no trabalho ou no fim de semana.
49. **Aula 49:** Treino de escuta ativa: Entendendo nativos falando sobre o passado e o futuro.
50. **Aula 50:** Revisão Geral do Nível Básico: Diálogo completo misturando presente, passado e futuro.

---

# 🟡 FASE 2: NÍVEL INTERMEDIÁRIO (B1–B2) — Fluência, Gramática Sólida e Trabalho (Aulas 51–90)

*Foco em conectar ideias com fluidez, dominar tempos verbais avançados, falar espanhol natural e atuar com segurança no dia a dia corporativo.*

### Módulo 6: Dominando os Tempos Verbais e o Imperativo (Aulas 51–60)

51. **Aula 51:** O grande duelo do passado: **Indefinido vs. Imperfecto** na prática (*"Estaba configurando cuando se cortó la luz"*).
52. **Aula 52:** **Pretérito Pluscuamperfecto** (*había hecho, había visto*): O passado antes do passado.
53. **Aula 53:** **Futuro Simples** (*hablaré, tendré, haré, podré*): Previsões, promessas e suposições (*"¿Qué hora será?"*).
54. **Aula 54:** **Imperativo Afirmativo** (Argentina *vos*: *vení, decime, hacelo, fijate* vs. Espanha *tú/vosotros*).
55. **Aula 55:** **Imperativo Negativo** (*no vengas, no digas, no te preocupes*) e uso com pronomes.
56. **Aula 56:** **Condicional Simples** (*me gustaría, podría, debería, haría*): Polidez, conselhos e hipóteses.
57. **Aula 57:** Perífrases verbais de ouro: *Acabar de, volver a, dejar de, llevar + gerúndio, seguir + gerúndio*.
58. **Aula 58:** Voz passiva e o uso do **"SE" impessoal/passivo** (*"Se necesita", "Se cayó el sistema", "Se rompió"*).
59. **Aula 59:** Combinando pronomes (*se lo, se la, me lo, te lo*): *"Te lo mando ahora"*, *"Se lo expliqué ayer"*.
60. **Aula 60:** Revisão prática do Módulo 6: Dando instruções, conselhos e explicando causas e efeitos.

### Módulo 7: O Subjuntivo Descomplicado e Conectores (Aulas 61–70)

61. **Aula 61:** Desmistificando o **Presente do Subjuntivo**: Como conjugar sem sofrimento (a troca de vogais).
62. **Aula 62:** Subjuntivo para desejos, pedidos e recomendações (*"Quiero que revises...", "Te recomiendo que hagas..."*).
63. **Aula 63:** Subjuntivo para dúvidas, opiniões negativas e emoções (*"No creo que sea...", "Es importante que sepamos..."*).
64. **Aula 64:** Subjuntivo com expressões de tempo: **Cuando + Subjuntivo** para o futuro (*"Cuando llegues, avisame"*).
65. **Aula 65:** **Imperfecto do Subjuntivo** (*si tuviera, si pudiera, si fuera*): Construindo hipóteses e situações irreais.
66. **Aula 66:** Conectores de contraste e oposição: *Sin embargo, aunque, a pesar de, no obstante, en cambio*.
67. **Aula 67:** Conectores de causa, consequência e organização: *Por lo tanto, así que, ya que, puesto que, en primer lugar*.
68. **Aula 68:** Expressando opinião, concordância e discordância educada (*"Estoy de acuerdo", "No lo veo así", "Depende"*).
69. **Aula 69:** Discurso indireto: Reportando o que outra pessoa disse em uma reunião (*"Me dijo que iba a..."*).
70. **Aula 70:** Revisão prática do Módulo 7: Debatendo prós e contras de uma decisão usando subjuntivo e conectores.

### Módulo 8: Espanhol Real (Argentina vs. Espanha) e Fluência Natural (Aulas 71–80)

71. **Aula 71:** Dicionário de sobrevivência na Argentina (Parte 1): *Dale, bárbaro, laburo, quilombo, che, ni hablar, fijate*.
72. **Aula 72:** Dicionário de sobrevivência na Argentina (Parte 2): *Mirá, viste, posta, re, chamuyo, bancar, zafar*.
73. **Aula 73:** Dicionário de sobrevivência na Espanha: *Vale, genial, curro, tío, ordenador, fichero, coger, en plan*.
74. **Aula 74:** *Muletillas* (conectores de fala natural) para ganhar tempo enquanto pensa: *Bueno, a ver, digamos, o sea, la verdad es que...*.
75. **Aula 75:** Expressões idiomáticas muito usadas no trabalho (*"Ponerse las pilas", "Ir al grano", "Dar la cara", "Estar al tanto"*).
76. **Aula 76:** Pronúncia rápida e reduções reais: Como os argentinos "comem" o `S` final e conectam palavras na fala rápida.
77. **Aula 77:** Formalidade vs. Informalidade: Quando usar *vos*, *tú* ou *usted* em ambientes profissionais da América Latina e Espanha.
78. **Aula 78:** Humor, ironia e *small talk* corporativo: Conversa leve antes da reunião (clima, futebol, viagens, mate, café).
79. **Aula 79:** Lidando com mal-entendidos culturais e linguísticos sem constrangimento.
80. **Aula 80:** Revisão prática do Módulo 8: Bate-papo natural em velocidade real entre colegas da Argentina e da Espanha.

### Módulo 9: Comunicação Corporativa e Reuniões (Aulas 81–90)

81. **Aula 81:** Reuniões remotas (Teams/Zoom): Compartilhar tela, problemas de áudio, abrir e encerrar *calls*.
82. **Aula 82:** Escrevendo e ditando e-mails profissionais em espanhol (abertura, corpo, cobrança educada e encerramento).
83. **Aula 83:** Comunicação ágil em chats corporativos (Slack/Teams): Mensagens diretas, claras e educadas.
84. **Aula 84:** Vocabulário geral de escritório e TI: *Computadora/ordenador, pantalla, teclado, contraseña, archivo, carpeta, red*.
85. **Aula 85:** Gerenciando prazos, atrasos e prioridades com diplomacia (*"Se nos complicó", "Lo priorizamos para hoy"*).
86. **Aula 86:** Fazendo apresentações estruturadas: Introduzir slides, mudar de tópico e abrir para perguntas.
87. **Aula 87:** Explicando problemas técnicos simples para pessoas não técnicas sem perder a paciência.
88. **Aula 88:** Alinhamento de projetos: Definindo escopo, responsáveis (*encargados*), riscos e próximos passos.
89. **Aula 89:** Negociando agendas, entregas e expectativas com equipes de outros países.
90. **Aula 90:** Revisão Geral do Nível Intermediário: Simulação completa de uma reunião de alinhamento entre Brasil, Argentina e Espanha.

---

# 🔴 FASE 3: NÍVEL AVANÇADO (B2+ / C1) — Aplicação Profissional em IT/OT e Liderança (Aulas 91–120)

*Agora com o idioma dominado, aplicamos o espanhol ao seu universo técnico e executivo.*

### Módulo 10: Redes Industriais, Automação e Chão de Fábrica (Aulas 91–100)

 91. **Aula 91:** Fundamentos de redes em espanhol: IP, sub-redes, roteamento, switches, VLANs e fibra óptica.
 92. **Aula 92:** Firewalls na fronteira TI/OT: Regras, políticas, ACLs e liberação de portas.
 93. **Aula 93:** Troubleshooting ao vivo: Latência, perda de pacotes, *dumps* de rede e janelas de manutenção.
 94. **Aula 94:** Modelo Purdue e Microsegmentação: Explicando os Níveis 0 a 5 e a DMZ Industrial com clareza.
 95. **Aula 95:** Descrevendo diagramas e topologias de rede verbalmente durante uma apresentação de tela.
 96. **Aula 96:** Vocabulário de chão de fábrica: Planta, linha de produção, CLPs (PLCs), SCADA/HMI e parada programada.
 97. **Aula 97:** Protocolos industriais (Modbus, OPC UA, PROFINET) e o dilema entre disponibilidade (*uptime*) e segurança.
 98. **Aula 98:** Hardening de ativos legados e gestão de mudanças em estações de engenharia.
 99. **Aula 99:** Alta disponibilidade, redundância e conectividade de plantas remotas.
100. **Aula 100:** Revisão prática do Módulo 10: Chamado de suporte urgente por queda de comunicação na linha de produção.

### Módulo 11: Cibersegurança Industrial, Identidade e Gestão de Crises (Aulas 101–110)

101. **Aula 101:** Normativa ISA/IEC 62443 em espanhol: Zonas, Conduítes e Níveis de Segurança (*Security Levels*).
102. **Aula 102:** Defesa em profundidade, inventário de ativos OT e monitoramento passivo de tráfego.
103. **Aula 103:** Acesso Remoto Seguro (SRA) e PAM: Controlando fornecedores externos sem travar a operação.
104. **Aula 104:** Arquitetura Zero Trust aplicada a ambientes industriais.
105. **Aula 105:** Identidade e Acesso (IAM/SSO/MFA): Explicando SAML/OIDC e eliminando senhas compartilhadas na fábrica.
106. **Aula 106:** Auditorias e *assessments*: Fazendo perguntas técnicas difíceis com diplomacia e postura consultiva.
107. **Aula 107:** *War Room* (Sala de Crise): Reportando incidentes, coordenando contenção e isolando a rede OT sob pressão.
108. **Aula 108:** Comunicando o impacto de um incidente cibernético para a diretoria não técnica.
109. **Aula 109:** Planos de Resposta a Incidentes, Backup/DRP e reuniões de *Post-Mortem* (Lições Aprendidas).
110. **Aula 110:** Revisão prática do Módulo 11: Simulação de crise de segurança com equipes da Argentina e da Espanha.

### Módulo 12: Inteligência Artificial, Liderança e Fluência Executiva (Aulas 111–120)

111. **Aula 111:** IA na Indústria 4.0: Manutenção preditiva, automação inteligente e riscos em ambientes OT.
112. **Aula 112:** Governança de IA, *Shadow AI* e uso seguro de assistentes de IA para análises e documentação técnica.
113. **Aula 113:** Traduzindo risco técnico em impacto de negócio (custo de parada, segurança e reputação).
114. **Aula 114:** Defendendo orçamentos (*presupuestos*) e projetos de cibersegurança para diretores financeiros.
115. **Aula 115:** Diferenças culturais na negociação: Estilo direto da Espanha vs. estilo relacional da Argentina.
116. **Aula 116:** Lidando com objeções difíceis em reuniões (*"Eso nunca pasó acá"*, *"Es muy caro"*, *"No tenemos tiempo"*).
117. **Aula 117:** Dando e recebendo *feedback* técnico construtivo e conduzindo entrevistas/mentorias em espanhol.
118. **Aula 118:** Apresentando KPIs, métricas de maturidade e *roadmaps* anuais de segurança.
119. **Aula 119:** Revisão geral de expressões de ouro (Argentina & Espanha) para soar natural, fluente e confiante.
120. **Aula 120:** Encerramento do curso: Simulação executiva final — Apresentando um plano estratégico completo de Segurança OT e Governança de IA para a América Latina e Europa.

---

## 🤖 Como gerar cada aula

Cada aula tem **sempre 2 arquivos**: o roteiro de áudio (`aula-NNN-roteiro.md`) e o material de apoio de 1 página (`aula-NNN-apoio.md`).

As regras completas (formato, vozes, tamanho, idiomas por fase e conferência) estão em [`docs/GUIA_DE_ESTILO.md`](docs/GUIA_DE_ESTILO.md). Em resumo:

* **Tamanho do roteiro:** 1.800 a 2.400 palavras no básico; 2.000 a 3.000 no intermediário e no avançado.
* **Idiomas:** explicação em português no básico, mista no intermediário e 90% a 100% em espanhol no avançado.
* **Variante regional:** 80% espanhol rioplatense (Argentina, com *voseo* natural) e 20% de contrastes com a Espanha.
* **Marcações de áudio:** toda fala começa com a voz e o idioma, como `[LUCÍA|es-AR]`, e as pausas usam `[PAUSA 4s]`.
* **Apoio:** limite estrito de 1 página A4, com resumo da regra, tabela AR vs. ES, 5 frases de ouro, alerta de portunhol e 3 exercícios com gabarito.
