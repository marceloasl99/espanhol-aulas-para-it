# Aula 107 — Sala de crisis: informar, contener y aislar bajo presión

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! Esta es la clase ciento siete. La vez pasada hicimos preguntas con calma, sentados y con tiempo. Hoy no hay tiempo: algo está pasando ahora mismo en la red.

[LUCÍA|es-AR] La sala de crisis, o war room, es el lugar, físico o virtual, donde se junta la gente que decide y la gente que actúa mientras dura el incidente.

[LUCÍA|es-AR] Lo primero son los roles. Hay un líder del incidente que ordena la conversación y toma decisiones. Hay alguien que anota todo con la hora. Y hay técnicos que investigan y contienen.

[LUCÍA|es-AR] También hay una persona que comunica hacia afuera de la sala. Así los técnicos no tienen que contestar veinte mensajes mientras trabajan.

[LUCÍA|es-AR] La regla de hoy es cómo informar. Siempre en este orden: qué sabemos, qué sospechamos, qué no sabemos todavía, qué estamos haciendo y cuándo volvemos a informar.

[NARRADOR|pt-BR] A hora marcada para o próximo informe é o detalhe que mais acalma uma sala. Quem pergunta o tempo todo costuma parar quando sabe quando terá resposta.

[LUCÍA|es-AR] En una crisis el idioma se vuelve corto. Frases de pocas palabras, verbos claros y una persona responsable de cada acción. Nada de "alguien debería revisar". Se dice quién revisa.

[LUCÍA|es-AR] Por eso hoy vas a escuchar mucho el imperativo: aislá, cortá, anotá, no apagues, esperá. No es mala educación. Bajo presión, la orden clara ayuda a todos.

[LUCÍA|es-AR] Y una advertencia desde el principio. En una planta no se corta todo por reflejo. Un corte mal hecho puede dejar al operador sin pantallas y crear un peligro físico.

[LUCÍA|es-AR] Antes de cualquier incidente, conviene tener la lista de teléfonos impresa. Si la red está caída, la agenda guardada en el servidor no sirve para nada.

[LUCÍA|es-AR] Y elegí de antemano el canal de emergencia, una llamada o un grupo que no dependa de los sistemas de la empresa. En la crisis no se improvisa dónde hablar.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Empecemos por declarar el incidente. Una frase útil: declaramos un incidente de seguridad a las tres y diez. Desde ahora, yo coordino.

[LUCÍA|es-AR] Después, los hechos. Confirmado: hay archivos cifrados en dos servidores de oficina. Cifrado quiere decir que ya no se pueden abrir sin la clave.

[LUCÍA|es-AR] Sospechado: creemos que el atacante entró por una cuenta de acceso remoto. Y desconocido: no sabemos todavía si llegó a la red de planta.

[LUCÍA|es-AR] Cuando hay un programa que cifra los datos y pide plata para devolverlos, se llama ransomware. También vas a escuchar secuestro de datos.

[DIEGO|es-ES] En España decimos ransomware igual, y también secuestro de datos. Lo que cambia es el dinero: donde Lucía dice plata, nosotros decimos pasta, en confianza, o dinero en un informe.

[LUCÍA|es-AR] Ahora, contener. Contener es evitar que el daño se extienda. Erradicar es sacar al atacante. Y recuperar es volver a la operación normal. Son tres momentos distintos.

[LUCÍA|es-AR] Para contener en una planta, la medida típica es cortar la comunicación entre la red de oficina y la red industrial, en el firewall de la frontera.

[LUCÍA|es-AR] Así la planta sigue produciendo con su control local, si el diseño lo permite. Eso se tiene que haber probado antes, no en plena crisis.

[LUCÍA|es-AR] Fijate en cómo damos las órdenes. Aislá el servidor de archivos. Cortá el acceso remoto de todos los proveedores. Bloqueá esa cuenta ahora.

[DIEGO|es-ES] Yo diría: aísla el servidor de ficheros, corta el acceso remoto de todos los proveedores y bloquea esa cuenta ahora. En informática decimos mucho fichero, aunque archivo también se usa aquí.

[LUCÍA|es-AR] Aislar un equipo no es lo mismo que apagarlo. Si lo apagás, podés perder información que está en la memoria y que sirve para investigar.

[LUCÍA|es-AR] Por eso la orden es: desconectalo de la red, pero no lo apagues. Y si alguien ya quiere reiniciarlo, decile: esperá, primero guardamos la evidencia.

[LUCÍA|es-AR] En el caso de un PLC o de una pantalla de operación, la decisión no es solo de seguridad. Se consulta con producción y con quien conoce el proceso.

[LUCÍA|es-AR] La pregunta correcta es: ¿qué pasa con el proceso si desconectamos esto? Si nadie lo sabe, no se toca todavía.

[LUCÍA|es-AR] Para el registro usamos una bitácora, una lista con hora, acción y responsable. Por ejemplo: tres y veinticinco, Martín cortó el acceso remoto.

[NARRADOR|pt-BR] A palavra que a Lucía usou para esse diário do incidente é comum na Argentina. Ela vem do diário de bordo dos navios.

[LUCÍA|es-AR] Y cuando pedís algo, cerrás el circuito. Yo digo: Martín, cortá el enlace y avisame. Y Martín repite: corto el enlace y te aviso.

[LUCÍA|es-AR] Si algo no está claro, se pregunta en voz alta. ¿A qué servidor te referís? Es mejor perder cinco segundos que apagar el equipo equivocado.

[LUCÍA|es-AR] El informe corto suena así. Confirmado: dos servidores afectados. Sospechado: entrada por acceso remoto. Desconocido: el estado de la planta. En curso: bloqueo de cuentas. Próximo informe a las cuatro.

[LUCÍA|es-AR] No mezcles hechos con teorías. Si alguien dice "fue un correo", preguntá: ¿está confirmado o lo sospechamos? Con una pregunta ordenás la sala.

[LUCÍA|es-AR] Si la discusión se va por las ramas, cortala con respeto: eso lo vemos después, ahora contengamos. La investigación de fondo puede esperar unas horas.

[LUCÍA|es-AR] Los turnos también importan. Una crisis puede durar días. Nadie decide bien después de dieciocho horas sin dormir, así que hay que relevar a la gente.

[LUCÍA|es-AR] El relevo se hace hablando y por escrito: qué está hecho, qué falta y qué no hay que tocar. Quien entra repite lo que entendió.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Es domingo, las tres de la mañana. El monitoreo avisó que hay tráfico raro desde un servidor de oficina hacia el historiador. Yo coordino, Martín está en la planta y Diego se conecta desde Madrid.

[LUCÍA|es-AR] Martín, ¿me escuchás? Declaramos un incidente. Yo coordino y vos tomás la parte de planta.

[MARTÍN|es-AR] Te escucho. Estoy en la sala de control. Las pantallas funcionan normal.

[LUCÍA|es-AR] Bien. Resumo. Confirmado: dos servidores de oficina tienen archivos cifrados. Sospechado: alguien entró por acceso remoto. No sabemos si tocaron la planta.

[DIEGO|es-ES] Veo vuestros registros desde aquí. Hay conexiones desde el servidor de archivos hacia el historiador desde las dos menos cuarto.

[LUCÍA|es-AR] Entonces la frontera está en riesgo. Martín, ¿qué pasa con la línea si cortamos el enlace entre oficina y planta?

[MARTÍN|es-AR] La línea sigue. Perdemos los reportes a la oficina y el envío de órdenes. Con el turno de las seis, habría que cargar las órdenes a mano.

[LUCÍA|es-AR] Es un costo aceptable. ¿La jefa de turno está de acuerdo?

[MARTÍN|es-AR] Está al lado mío. Dice que sí, que lo cortemos.

[LUCÍA|es-AR] Perfecto. Martín, cortá el enlace en el firewall de frontera y avisame. No apagues ningún equipo.

[MARTÍN|es-AR] Corto el enlace en el firewall y te aviso. No apago nada.

[LUCÍA|es-AR] Diego, bloqueá las cuentas de acceso remoto de los proveedores. Todas, sin excepción.

[DIEGO|es-ES] De acuerdo. Bloqueo todas las cuentas remotas. ¿Dejo la de guardia del integrador?

[LUCÍA|es-AR] No. Si la necesitamos, la volvemos a habilitar con aprobación mía.

[DIEGO|es-ES] Vale, queda bloqueada. Apunto la hora: las tres y dieciocho.

[MARTÍN|es-AR] Enlace cortado. La línea sigue andando. El historiador dejó de recibir conexiones de afuera.

[LUCÍA|es-AR] Anotado. Ahora, verificación. ¿Alguien vio cambios en los programas de los PLC?

[MARTÍN|es-AR] Todavía no comparé. Lo hago con las copias del repositorio, sin escribir nada en los equipos.

[LUCÍA|es-AR] Exacto, solo leer. Tenés treinta minutos.

[DIEGO|es-ES] Lucía, hay otra cosa. Un operador me acaba de escribir que quiere reiniciar el servidor cifrado para ver si se arregla.

[LUCÍA|es-AR] Que no lo haga. Decile que lo deje prendido, desconectado de la red, y que no toque nada.

[DIEGO|es-ES] Se lo digo ahora mismo.

[LUCÍA|es-AR] Informe en treinta minutos, a las tres y cincuenta. Hasta entonces, mensajes solo por el canal de crisis.

[MARTÍN|es-AR] Entendido. ¿Y si la jefa de turno pregunta antes?

[LUCÍA|es-AR] Decile lo que sabemos y lo que no, y que a las tres y cincuenta hay novedades. No adelantes conclusiones.

[DIEGO|es-ES] Una cosa más: no uséis el correo de la empresa para coordinar. Si han entrado, pueden estar leyéndolo.

[LUCÍA|es-AR] Buen punto. Usamos el canal de emergencia que está fuera de la red afectada.

[LUCÍA|es-AR] Son las tres y cincuenta. Informe. Martín, ¿qué encontraste en los programas?

[MARTÍN|es-AR] Comparé los tres PLC de la envasadora con el repositorio. Coinciden. No vi cambios.

[LUCÍA|es-AR] ¿Y la estación de ingeniería?

[MARTÍN|es-AR] Eso no lo puedo asegurar. Estuvo conectada toda la noche. La desconecté de la red y la dejé prendida.

[DIEGO|es-ES] Mi equipo puede analizarla por la mañana. No la toquéis hasta entonces.

[LUCÍA|es-AR] De acuerdo. Queda como sospechosa. Confirmado: la línea funciona y los programas revisados no cambiaron. No confirmado: la estación de ingeniería.

[MARTÍN|es-AR] La jefa de turno pregunta si pueden seguir produciendo.

[LUCÍA|es-AR] Sí, con control local y sin usar pendrives ni notebooks externas. Si ven algo raro en las pantallas, que llamen enseguida.

[DIEGO|es-ES] Yo avisaré a dirección a las ocho. ¿Me pasáis un resumen antes?

[LUCÍA|es-AR] Te lo mando a las siete, con lo que sepamos a esa hora. Próximo informe de sala, a las cuatro y media.

[LUCÍA|es-AR] Repasemos cuatro cosas. La primera: empecé diciendo quién coordina. En una crisis, eso evita órdenes cruzadas.

[LUCÍA|es-AR] La segunda: antes de cortar, pregunté qué pasaba con la línea y quién lo autorizaba. Contener también es cuidar el proceso.

[LUCÍA|es-AR] La tercera: Martín repitió la orden. Ese eco confirma que se entendió.

[LUCÍA|es-AR] La cuarta: el subjuntivo en "que no lo haga" y "que no toque nada". Es la forma de dar una orden para alguien que no está en la sala.

[LUCÍA|es-AR] Escuchá otra vez el momento del corte.

[LUCÍA|es-AR] Perfecto. Martín, cortá el enlace en el firewall de frontera y avisame. No apagues ningún equipo.

[MARTÍN|es-AR] Corto el enlace en el firewall y te aviso. No apago nada.

[MARTÍN|es-AR] Enlace cortado. La línea sigue andando. El historiador dejó de recibir conexiones de afuera.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca. Ocho frases de sala de crisis. Repetí con voz firme y sin apurarte. La calma también se contagia.

[LUCÍA|es-AR] Frase uno. Tomar el mando.

[LUCÍA|es-AR] [LENTO] Declaramos un incidente. Desde ahora, yo coordino.

[PAUSA 5s]

[LUCÍA|es-AR] Declaramos un incidente. Desde ahora, yo coordino.

[PAUSA 5s]

[LUCÍA|es-AR] Frase dos. El estado.

[LUCÍA|es-AR] [LENTO] Todavía no sabemos si llegó a la red de planta.

[PAUSA 5s]

[LUCÍA|es-AR] Todavía no sabemos si llegó a la red de planta.

[PAUSA 5s]

[LUCÍA|es-AR] Frase tres. La pregunta clave.

[LUCÍA|es-AR] [LENTO] ¿Qué pasa con el proceso si desconectamos este equipo?

[PAUSA 5s]

[LUCÍA|es-AR] ¿Qué pasa con el proceso si desconectamos este equipo?

[PAUSA 5s]

[LUCÍA|es-AR] Frase cuatro. El corte.

[LUCÍA|es-AR] [LENTO] Cortá el enlace entre la oficina y la planta, y avisame.

[PAUSA 5s]

[LUCÍA|es-AR] Cortá el enlace entre la oficina y la planta, y avisame.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cinco. La evidencia.

[LUCÍA|es-AR] [LENTO] Desconectalo de la red, pero no lo apagues.

[PAUSA 5s]

[LUCÍA|es-AR] Desconectalo de la red, pero no lo apagues.

[PAUSA 5s]

[LUCÍA|es-AR] Frase seis. El registro.

[LUCÍA|es-AR] [LENTO] Anotá la hora, la acción y quién la hizo.

[PAUSA 5s]

[LUCÍA|es-AR] Anotá la hora, la acción y quién la hizo.

[PAUSA 5s]

[LUCÍA|es-AR] Frase siete. Alguien que no está.

[LUCÍA|es-AR] [LENTO] Decile que no toque nada hasta que lleguemos.

[PAUSA 5s]

[LUCÍA|es-AR] Decile que no toque nada hasta que lleguemos.

[PAUSA 5s]

[LUCÍA|es-AR] Frase ocho. El próximo informe.

[LUCÍA|es-AR] [LENTO] En treinta minutos volvemos a informar, haya o no haya novedades.

[PAUSA 6s]

[LUCÍA|es-AR] En treinta minutos volvemos a informar, haya o no haya novedades.

[PAUSA 6s]

[LUCÍA|es-AR] Muy bien. Ahora armá en voz alta tu propio informe de estado, con lo confirmado, lo sospechado y lo desconocido de un problema reciente de tu trabajo.

[PAUSA 6s]

[LUCÍA|es-AR] Si te salió en menos de un minuto, ya tenés el formato. La idea no es hablar mucho, es que todos entiendan lo mismo.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos. Respondé en la pausa y compará.

[LUCÍA|es-AR] Desafío uno. Un director llama a la sala y pregunta si ya está todo resuelto. No lo está. Contestale.

[PAUSA 8s]

[LUCÍA|es-AR] Todavía no. Contuvimos el problema y estamos investigando. A las cuatro y media le doy un informe.

[LUCÍA|es-AR] Desafío dos. Martín quiere apagar un servidor afectado. Frenalo y explicale por qué.

[PAUSA 8s]

[LUCÍA|es-AR] No lo apagues. Desconectalo de la red, así guardamos la evidencia que está en la memoria.

[LUCÍA|es-AR] Desafío tres. Pedile a Diego que bloquee una cuenta y que te avise.

[PAUSA 6s]

[LUCÍA|es-AR] Diego, bloqueá esa cuenta y avisame cuando esté.

[DIEGO|es-ES] En España te diríamos: Diego, bloquea esa cuenta y avísame cuando esté.

[LUCÍA|es-AR] Resumen. Definí quién coordina, informá lo que sabés y lo que no, contené sin crear un peligro, no apagues lo que conviene investigar y anotá todo con hora.

[LUCÍA|es-AR] En la próxima clase subimos un piso: cómo explicarle a la dirección, que no es técnica, qué pasó y qué significa para el negocio. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau! Y ojalá nunca necesites la sala de verdad.

[DIEGO|es-ES] ¡Hasta la próxima!
