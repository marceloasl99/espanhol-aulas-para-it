# Revisão das aulas

As três aulas-piloto (001, 051 e 091) foram escritas à mão. As outras 117 foram
escritas por um modelo de linguagem a partir do guia de estilo, da grade e do
registro de conteúdo. Cada metade de módulo foi revisada por outro modelo, que
corrigiu as aulas e deixou um relatório. Todas passam no validador
`python tools/curso.py validar`.

O limite disso: nenhum falante nativo leu o curso. As dúvidas abaixo são os
pontos em que o próprio revisor não teve certeza. Correções são bem-vindas por
issue ou pull request.

Os relatórios completos estão em `docs/revisao/`. Eles citam arquivos de
trabalho da pasta `_producao/`, que não faz parte do repositório: o conteúdo
desses arquivos foi juntado em `docs/REGISTRO_DE_CONTEUDO.md`.

## 1. Números da revisão

Cada correção é um item com antes e depois no relatório. Uma troca repetida no
diálogo e na repetição conta como uma. As dúvidas em aberto são os itens da
seção 2, e não incluem os pontos das seções 3 e 4.

| Módulo | Aulas | Correções | Dúvidas em aberto | Relatórios |
| :--- | :--- | ---: | ---: | :--- |
| 01 | 002 a 010 | 64 | 5 | [A](revisao/modulo-01-A.md), [B](revisao/modulo-01-B.md) |
| 02 | 011 a 020 | 98 | 5 | [A](revisao/modulo-02-A.md), [B](revisao/modulo-02-B.md) |
| 03 | 021 a 030 | 66 | 3 | [A](revisao/modulo-03-A.md), [B](revisao/modulo-03-B.md) |
| 04 | 031 a 040 | 136 | 7 | [A](revisao/modulo-04-A.md), [B](revisao/modulo-04-B.md) |
| 05 | 041 a 050 | 59 | 4 | [A](revisao/modulo-05-A.md), [B](revisao/modulo-05-B.md) |
| 06 | 052 a 060 | 40 | 4 | [A](revisao/modulo-06-A.md), [B](revisao/modulo-06-B.md) |
| 07 | 061 a 070 | 38 | 7 | [A](revisao/modulo-07-A.md), [B](revisao/modulo-07-B.md) |
| 08 | 071 a 080 | 65 | 5 | [A](revisao/modulo-08-A.md), [B](revisao/modulo-08-B.md) |
| 09 | 081 a 090 | 51 | 4 | [A](revisao/modulo-09-A.md), [B](revisao/modulo-09-B.md) |
| 10 | 092 a 100 | 46 | 5 | [A](revisao/modulo-10-A.md), [B](revisao/modulo-10-B.md) |
| 11 | 101 a 110 | 58 | 4 | [A](revisao/modulo-11-A.md), [B](revisao/modulo-11-B.md) |
| 12 | 111 a 120 | 47 | 5 | [A](revisao/modulo-12-A.md), [B](revisao/modulo-12-B.md) |
| **Total** | **117 aulas** | **768** | **58** | **24 relatórios** |

## 2. Dúvidas para um falante nativo

### Módulo 01: aulas 002 a 010

- **Aula 004:** *¿Te puedo tratar de vos?* está correto, mas na Argentina também
  é muito comum *¿Te puedo tutear?*, mesmo para passar ao *vos*.
- **Aula 005:** *listo* com o sentido de esperto se entende na Argentina, mas lá
  parece mais comum dizer *inteligente* ou *vivo*.
- **Aula 005:** *La conexión está mal* está correto. Para algo que funciona mal,
  o argentino também diz muito *anda mal*.
- **Aula 006:** o texto trata *pizarrón* como a palavra argentina para o quadro
  branco, mas lá também se ouve *pizarra*.
- **Aula 008:** o apoio traz só *autobús* para o ônibus de viagem na Espanha,
  onde também se diz *autocar*.

### Módulo 02: aulas 011 a 020

- **Aula 012:** *¿Y escribís a tu familia?* está correto, mas na Argentina o
  natural é *¿Y le escribís a tu familia?*. O pronome só entra na aula 026.
- **Aula 014:** *La aplicación dice un número* se entende, mas o mais natural é
  *muestra un número*.
- **Aula 015:** *Prefiero estar acá* está correto. Para "ficar", o mais natural é
  *quedarme acá*.
- **Aula 015:** *Cierro el sistema viejo* se entende, mas para um equipamento ou
  servidor o comum é *apagar*.
- **Aula 018:** o alerta do apoio sobre *¿Qué es el problema?* é pouco típico de
  brasileiro. Um erro mais típico seria *¿Cuál sistema usan?*, mas *cuál* antes
  de nome é aceito em parte da América.

### Módulo 03: aulas 021 a 030

- **Aula 022:** *Voy por café* está certo, mas no dia a dia argentino parece mais
  comum *voy a buscar café*.
- **Aula 025:** *La necesitamos probar* se ouve na Argentina, mas há falantes que
  preferem só *necesitamos probarla*.
- **Aula 025:** *No lo sé* está correto, mas na conversa argentina *no sé*, sem o
  pronome, é mais frequente.

### Módulo 04: aulas 031 a 040

- **Aula 032:** a tabela do apoio dá *manzana* como o quarteirão na Espanha, mas
  para dar distância lá também se fala em *calles*.
- **Aula 034:** em *Es más barato, pero tiene seis meses de garantía*, ficaria
  mais claro dizer *solo seis meses*.
- **Aula 036:** *charlatán* por "tagarela" é corrente na Argentina, mas também
  pode significar enganador. Falta decidir se vale avisar o aluno.
- **Aula 036:** em *en casa de mis viejos amigos*, o começo pode confundir,
  porque na Argentina *mis viejos* sozinho quer dizer "meus pais".
- **Aula 038:** em *Ya le paso con el técnico*, na Argentina também se ouve *lo
  paso con*, e a cena usa *¿En qué lo puedo ayudar?*. Qual é preferível?
- **Aula 039:** na voz do Diego, *Permiso* sozinho é usual na Espanha? Para
  passar ou entrar, parecem mais comuns *perdón*, *con permiso* ou *¿se puede?*.
- **Aula 039:** *Entro en el portal* é correto, mas na Argentina é mais comum
  *entro al portal*.

### Módulo 05: aulas 041 a 050

- **Aula 044:** um madrilenho diria *¿llegaste bien a Buenos Aires?* se a chegada
  foi no mesmo dia, ou preferiria *¿has llegado bien?*? A cena não diz o dia.
- **Aula 045:** *Te vamos a invitar un asado*, sem preposição, é a forma
  argentina. A geral é *invitar a un asado*. Falta decidir se vale avisar.
- **Aula 047:** *en un rato* aparece como comum aos dois países, mas na Espanha o
  mais usual para o futuro é *dentro de un rato*.
- **Aula 048:** na segunda-feira, sobre um fato de sexta, o Diego diz *Pues has
  tenido suerte*. Muitos espanhóis diriam *tuviste suerte*.

### Módulo 06: aulas 052 a 060

- **Aula 055:** a Lucía diz *Estas formas son las más usadas en Argentina para
  prohibir o aconsejar*. Como a forma com força na última sílaba é muito
  frequente em Buenos Aires, a afirmação pode ser forte demais.
- **Aula 056:** *¿Querrías un café?* está correto, mas na conversa argentina é
  mais comum *¿Querés un café?*.
- **Aula 057:** o apoio marca *paré de fumar* como erro e pede *dejé de fumar*.
  *Parar de* existe em espanhol, mas *dejar de* é o usual para hábitos.
- **Aula 058:** em *La ventana fue aprobada*, o áudio não diz que é a janela de
  manutenção. Seria melhor *La ventana de mantenimiento fue aprobada*?

### Módulo 07: aulas 061 a 070

- **Aula 061:** a aula dá *que vos tengas* como forma cuidada e trata como
  informal a forma com a força no final. A frequência desta em Buenos Aires
  varia.
- **Aula 063:** *estoy segura* está no feminino porque quem fala é a Lucía. Vale
  avisar que um homem diz *seguro*?
- **Aula 064:** *esté conectada* está no feminino e o aluno repete a frase. Vale
  avisar que um homem diz *conectado*?
- **Aula 064:** *ni bien* é apresentado como bem argentino, mas também se ouve em
  países vizinhos, como o Uruguai.
- **Aula 065:** o apoio marca *si tuviese* como raro na Argentina. Ele aparece na
  escrita e na fala formal, e "menos comum" também serviria.
- **Aula 066:** na fala do Diego, *mi coche se rompió* está correto, mas na
  Espanha também é muito comum *se averió* ou *se me estropeó*.
- **Aula 067:** a aula não diz que na Espanha a UPS costuma se chamar SAI. Vale
  acrescentar esse contraste?

### Módulo 08: aulas 071 a 080

- **Aula 072:** *re cansada* e *re bueno* seguem o uso informal argentino. A
  norma acadêmica prefere o prefixo junto, como em *recansada*.
- **Aula 073:** o aluno repete *Voy a coger el tren* em voz alta. O aviso sobre o
  sentido vulgar vem antes. Vale repeti-lo junto da frase?
- **Aula 073:** *mi jefa es una mina muy copada*: *mina* aplicada à chefe pode
  soar desrespeitosa no trabalho, mesmo com o aviso de que é muito informal.
- **Aula 074:** *la otra semana* é coloquial e um pouco ambíguo. *La semana que
  viene* seria mais claro.
- **Aula 078:** *¡Qué calor que hace hoy!* é coloquial. Em texto formal se
  prefere a forma sem o segundo *que*.

### Módulo 09: aulas 081 a 090

- **Aula 084:** *los cascos* pode soar mais informal na Espanha que *los
  auriculares*. O roteiro só traz *cascos*.
- **Aula 088:** no apoio, *el estudio* como equivalente espanhol de *el
  relevamiento* é genérico. Para sinal de rede, *estudio de cobertura*?
- **Aula 088:** o Martín fala em *antenas*. Em linguagem técnica seriam *puntos
  de acceso*.
- **Aula 089:** o apoio recusa "fica bem para mim" ao pé da letra, mas *me queda
  bien* para horários se ouve em parte da América Latina.

### Módulo 10: aulas 092 a 100

- **Aula 092:** nos exemplos, o *servidor de reportes* inicia a conexão com o
  *historiador*, e a aula não diz em que zona está. Se for no escritório, o
  exemplo contraria a política ensinada.
- **Aula 093:** *parchear los dos extremos*, para cabos, usa o verbo que nas
  aulas 094 e 098 é aplicar um patch. Na Argentina também se ouve *patchear*.
- **Aula 094:** a aula usa *las HMI*, por coerência com as seguintes. Na
  Argentina também se usa *los HMI*, para o equipamento.
- **Aula 096:** *piso de planta* é decalque do inglês, corrente na indústria
  latino-americana, e dá título à aula. É natural na Argentina?
- **Aula 097:** *tenés un punto* é decalque do inglês. A forma neutra é *en eso
  tenés razón*. Quanto se usa na Argentina?

### Módulo 11: aulas 101 a 110

- **Aula 101:** *paro de emergencia* e *parada de emergencia* se usam na
  Argentina. Qual é a forma mais comum?
- **Aula 101:** a norma de segurança industrial é apresentada em quatro grupos, a
  divisão clássica. Partes mais novas da série vão além deles.
- **Aula 109:** *tal cual* para concordar também aparece na fala informal da
  Espanha, e o texto diz que lá costuma significar sem mudanças.
- **Aula 109:** *simulacro de mesa* se entende, mas a forma mais documentada é
  *ejercicio de mesa*. Qual é a mais comum na Argentina?

### Módulo 12: aulas 111 a 120

- **Aula 113:** na fala do Diego, *habéis estado muy claros* se usa para avaliar
  uma atuação, mas *habéis sido muy claros* é o mais geral.
- **Aula 116:** a aula dá *no me da* como uso da Argentina, sem dizer que é
  exclusivo. *No me da tiempo* também se usa na Espanha.
- **Aula 117:** em *si alguien lo hubiera vuelto atrás*, o uso é coloquial, comum
  na informática argentina. A forma neutra é *lo hubiera revertido*.
- **Aula 119:** a aula diz que *en plan* se ouve entre jovens na Argentina. É
  mesmo frequente?
- **Aula 119:** *ni hablar* na Argentina pode ser um sim enfático ou uma recusa,
  conforme o contexto. O texto diz "suele ser", como a aula 071.

## 3. Pontos para ouvir no áudio

### Vozes, ditado e entonação

- **Aula 002:** o narrador diz "mate" em português. Conferir se soa como o nome
  da bebida argentina.
- **Aulas 017, 019 e 020:** "mate", "milanesa", "paella" e "medialunas" ficam na
  voz do narrador, assim como pronomes citados como termos.
- **Aulas 031 a 035:** o narrador diz verbos e palavras em espanhol, como
  *coger*, *doler*, *gustar*, *cortado* e *medialunas*, com sotaque brasileiro.
- **Aula 033:** *check-in* e *wifi* aparecem na fala em português.
- **Aulas 036 a 039:** palavras gramaticais, como *hay*, *hace*, *mucho* e *muy*,
  ficam na voz do narrador.
- **Aula 038:** há sobrenome soletrado, e-mail ditado e o nome da letra V.
  Conferir se a voz separa bem letras e sinais.
- **Aula 010:** o e-mail ditado, com *arroba* e *punto*, precisa soar sinal por
  sinal.
- **Aula 066:** na frase oito do treino, a Lucía diz *Estaba cansado*, no
  masculino. Se incomodar no áudio, passar a frase para o Martín.
- **Aula 076:** as reduções *Tá*, *pa'*, *cansao* e *terminao* podem sair mal em
  voz sintética.
- **Aula 077:** o narrador cita *te*, *tu*, *le*, *lo*, *la* e *su*.
- **Aula 078:** em *¿Me estás cargando? Sí, te estoy cargando*, a brincadeira
  depende da entonação.
- **Aula 099:** o narrador avisa que o duplo L de *falla* soa como "ch". Conferir
  se a voz argentina faz esse som.

### Léxico de áudio a conferir

- **Aulas 025, 053, 064, 065 e 084:** *internet* não tem forma especial
  registrada. Na 025, o revisor sugere "internét".
- **Aulas 041 e 043:** *switches*, no plural, sugerido como "suiches".
- **Aula 053:** *router*, falado "ruter".
- **Aula 074:** *backup* ("bácap") e *patchera* ("pachera") faltam no léxico da
  aula.
- **Aulas 082 e 085:** *a full*, falado "a ful".
- **Aulas 083 e 105:** *chat*, com o "ch" espanhol.
- **Aula 084:** *clic*, só para conferir a leitura.
- **Aula 087:** *mails*, falado "meils".
- **Aula 093:** *Purdue*, falado "pérdiu".
- **Aula 097:** *antivirus* é palavra espanhola e se lê como se escreve.
- **Aula 106:** "assessment", na voz do narrador, sugerido como "assésment".
- **Aula 112:** *switch* ("suich") e *firewall* ("fáiruol").
- **Aula 117:** *switch* ("suich") aparece no diálogo e falta no léxico da aula.

## 4. Diferenças em relação ao guia de estilo

- **Treino ativo com mais de 8 frases:** 9 nas aulas 027 e 028, e 10 nas aulas
  029 e 030. O guia pede de 6 a 8.
- **Quarto desafio, de bônus:** aulas 031, 032, 033 e 035. O guia pede três.
- **Pausas de 7 segundos no treino:** aulas 096, 097 e 100. O guia fala em 3 a 6.
- **Contraste que muda mais de uma coisa:** aulas 019, 053 e 104. O guia pede uma
  por vez.
- **Gíria antes do Módulo 8:** *che* aparece nas aulas 027 e 028, com explicação.
- **Gramática antes da aula própria:** aula 018 (pronome e imperfeito em frases
  prontas) e aula 050 (*traje*). O perfeito do subjuntivo, das aulas 108 a 110,
  não tem aula na grade.
- **Fecho com "Até lá" seguido de tarefa:** aulas 053, 054 e 055.
- **Termos em espanhol na voz do narrador:** aulas 031 a 039 e 077, mantidos como
  nomes de termos.
- **Forma da Espanha fora da voz do Diego:** na aula 115, a Lucía cita *mándame
  el informe*.
- **Palavras citadas sem aspas:** nas aulas 116 a 120, o revisor só pôs aspas
  onde a falta delas atrapalhava a leitura.
