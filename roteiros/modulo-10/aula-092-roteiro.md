# Aula 092 — Firewalls en la frontera entre TI y OT

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! ¿Cómo andás? Clase noventa y dos. La vez pasada armamos el diseño de red de una línea nueva y dijimos que el firewall rutea entre las VLAN. Hoy nos quedamos en ese firewall.

[LUCÍA|es-AR] El tema es la frontera entre TI y OT, es decir, entre la red de oficina y la red de planta. Vamos a hablar de reglas, de políticas, de listas de acceso y de cómo pedir que te abran un puerto.

[LUCÍA|es-AR] Son tres objetivos. Primero, leer una regla de firewall en una frase clara. Segundo, distinguir una política de una regla. Y tercero, hacer un pedido completo, para que no te lo devuelvan con diez preguntas.

[LUCÍA|es-AR] Empecemos por la idea central. Una regla dice quién puede hablar con quién, por qué puerto, y si el tráfico se permite o se bloquea.

[LUCÍA|es-AR] Entonces, toda regla tiene un origen, un destino, un protocolo, un puerto y una acción. Si falta uno de esos datos, la conversación no avanza.

[NARRADOR|pt-BR] Uma nota de gênero. A palavra que traduz "origem" é masculina em espanhol, ao contrário do português. Já a palavra para a regra é feminina, como em português.

[LUCÍA|es-AR] [LENTO] El origen. El destino. El protocolo. El puerto. La acción.

[LUCÍA|es-AR] Y la política es el criterio general. Por ejemplo: desde la oficina no se accede directamente a los PLC. Las reglas son la forma concreta de cumplir esa política.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Vamos a los verbos. Para las reglas usamos permitir, bloquear y denegar. El firewall permite el tráfico, lo bloquea o lo deniega. Bloquear es lo que decimos hablando. Denegar aparece más en la configuración.

[LUCÍA|es-AR] La política más común en una frontera así se llama denegar por defecto. Escuchá la frase completa.

[LUCÍA|es-AR] [LENTO] Todo lo que no está permitido de forma explícita se bloquea.

[LUCÍA|es-AR] Fijate en el final: se bloquea. Usamos el se impersonal, como en la clase cincuenta y ocho, porque no importa quién bloquea. Importa qué pasa con el tráfico.

[LUCÍA|es-AR] La lista de control de acceso, o ACL, es un conjunto de reglas en orden. Se lee de arriba hacia abajo, y la primera regla que coincide es la que se aplica.

[LUCÍA|es-AR] Por eso el orden importa. Podemos decir: esa regla quedó tapada por una anterior. O sea, nunca se llega a evaluar.

[LUCÍA|es-AR] Ahora, una regla leída en voz alta. Escuchá cómo la diría en una reunión.

[LUCÍA|es-AR] [LENTO] Permitimos tráfico desde el servidor de reportes hacia el historiador, por TCP, puerto cuatrocientos cuarenta y tres.

[LUCÍA|es-AR] El historiador es el servidor que guarda los datos del proceso a lo largo del tiempo. Muchos colegas le dicen historian, en inglés.

[LUCÍA|es-AR] Fijate en las dos preposiciones: desde, para el origen, y hacia, para el destino. Con eso la regla se entiende aunque nadie vea la pantalla.

[LUCÍA|es-AR] Para pedir una apertura, en Argentina decimos abrir un puerto o habilitar un puerto. Habilitar suena un poco más formal y se usa mucho en los tickets.

[LUCÍA|es-AR] Y cuando pedís algo a otro equipo, suele aparecer el subjuntivo. Necesito que habiliten el puerto. ¿Pueden revisar que la regla esté activa?

[DIEGO|es-ES] En España, al firewall muchas veces lo llamamos cortafuegos, sobre todo por escrito. Hablando, decimos firewall igual que vosotros.

[DIEGO|es-ES] Nosotros pedimos que nos abran un puerto o que nos lo habiliten. Y cuando un permiso tiene fecha límite, decimos que caduca.

[LUCÍA|es-AR] Acá decimos más bien que vence. La regla vence el viernes. Las dos palabras se entienden en los dos países, pero cada uno tiene su costumbre.

[LUCÍA|es-AR] Tres expresiones para reglas peligrosas. Una regla abierta: permite demasiado. Una regla any any: cualquier origen con cualquier destino. Y una regla huérfana: nadie sabe quién la pidió ni para qué.

[LUCÍA|es-AR] Para revisar usamos los registros, que casi todos llaman logs. Hay que mirar los logs para ver qué está bloqueando el firewall.

[LUCÍA|es-AR] Y una palabra que en Argentina usamos todos los días: chequear. Chequeá los logs. Chequeá si la regla tiene tráfico.

[DIEGO|es-ES] Nosotros diríamos comprobar. Comprueba los logs. Y de una regla sin tráfico decimos que no tiene coincidencias.

[NARRADOR|pt-BR] Um aviso. Para dizer que o tráfego não se encaixa em nenhuma regra, o brasileiro pensa no verbo "bater": o tráfego não bate com a regra. Em espanhol técnico, o verbo natural é o que significa "coincidir".

[LUCÍA|es-AR] [LENTO] El tráfico no coincide con ninguna regla.

[LUCÍA|es-AR] Un detalle más de la frontera. Los firewalls modernos recuerdan las conexiones. Si permitís que un equipo inicie la conexión, la respuesta vuelve sola. No hace falta otra regla para la vuelta.

[LUCÍA|es-AR] Por eso, cuando pedís una apertura, aclarás quién inicia la comunicación. Podés decir: la conexión la inicia el servidor de reportes, no el historiador.

[LUCÍA|es-AR] Sigamos con las políticas entre zonas. Podemos pensar en tres zonas: la oficina, la DMZ y la planta. La regla de oro es que la oficina y la planta no se hablan directamente.

[LUCÍA|es-AR] [LENTO] La oficina habla con la DMZ, y la planta habla con la DMZ.

[LUCÍA|es-AR] La DMZ es una zona intermedia. La vemos a fondo en la clase noventa y cuatro. Por ahora alcanza con decir que es el lugar donde las dos redes intercambian datos sin tocarse.

[LUCÍA|es-AR] También hay que hablar del sentido del tráfico. Decimos tráfico entrante y tráfico saliente. Entrante es el que llega a una zona. Saliente es el que sale de ella.

[LUCÍA|es-AR] En un ticket podrías escribir y decir: se bloquea todo el tráfico entrante hacia la planta, salvo las excepciones aprobadas.

[LUCÍA|es-AR] La palabra salvo es muy útil. Significa con la excepción de. Salvo el historiador. Salvo los equipos de ingeniería. Salvo en la ventana de mantenimiento.

[DIEGO|es-ES] En España usamos mucho salvo y también excepto. Y cuando un cambio en el cortafuegos tiene que pasar por un comité, decimos que hay que elevar una petición de cambio.

[LUCÍA|es-AR] Acá solemos decir pedido de cambio, o directamente ticket. Levantar un ticket, abrir un ticket, cargar un ticket. Las tres formas se escuchan.

[LUCÍA|es-AR] Un pedido completo suena así. Escuchá los datos en orden.

[LUCÍA|es-AR] [LENTO] Necesitamos habilitar el acceso del servidor de reportes al historiador, porque calidad tiene que ver los datos de cada turno.

[LUCÍA|es-AR] Después agregás quién es el responsable y hasta cuándo hace falta. Por ejemplo: el responsable es el jefe de calidad y el permiso se revisa en seis meses.

[LUCÍA|es-AR] Y no te olvides de la vuelta atrás. Si la regla nueva rompe algo, la deshabilitamos. Deshabilitar es apagar la regla sin borrarla, y es mucho más seguro.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Martín necesita que el área de producción vea datos de la planta desde la oficina. Me pide una apertura, y Diego revisa el pedido desde Madrid.

[MARTÍN|es-AR] Lucía, necesito un favor. Los de producción no pueden ver el tablero de indicadores desde la oficina. ¿Me abrís el puerto?

[LUCÍA|es-AR] Puede ser, pero contame un poco más. ¿Qué puerto, desde dónde y hacia dónde?

[MARTÍN|es-AR] Mirá, las computadoras de producción tienen que llegar al historiador de la planta.

[LUCÍA|es-AR] ¿Todas las computadoras de la oficina, directo al historiador? Eso no lo puedo habilitar. Va contra la política.

[MARTÍN|es-AR] Uh. ¿Y qué hacemos? El gerente quiere los indicadores el lunes.

[LUCÍA|es-AR] Hay otra forma. El historiador le manda una copia de los datos a un servidor en la DMZ, y la oficina consulta esa copia. Nadie entra a la planta.

[MARTÍN|es-AR] Me gusta. Entonces son dos reglas, ¿no?

[LUCÍA|es-AR] Exacto. Una desde el historiador hacia el servidor de la DMZ. Otra desde la red de producción de la oficina hacia ese mismo servidor, por el cuatrocientos cuarenta y tres.

[MARTÍN|es-AR] ¿Lo anoto en el ticket?

[LUCÍA|es-AR] Sí, y poné el motivo, el responsable y la fecha de revisión. Si no, en un año tenemos otra regla huérfana.

[MARTÍN|es-AR] Dale. Ahí se sumó Diego.

[DIEGO|es-ES] Hola a los dos. He leído el ticket hace un momento. La idea me parece bien, pero tengo dos preguntas.

[LUCÍA|es-AR] Decinos.

[DIEGO|es-ES] La primera: ¿quién inicia la conexión entre el historiador y el servidor de la DMZ?

[MARTÍN|es-AR] El historiador. Empuja los datos hacia afuera.

[DIEGO|es-ES] Perfecto. Entonces no abráis nada desde la DMZ hacia la planta. La segunda: ¿qué puerto usa esa réplica?

[MARTÍN|es-AR] Eso no lo sé. Le pregunto al proveedor y te confirmo.

[DIEGO|es-ES] Vale. Y os pido una cosa: que la regla de la oficina sea solo para el grupo de producción, no para toda la red.

[LUCÍA|es-AR] De acuerdo. La limitamos a ese grupo. ¿Aprobás el cambio así?

[DIEGO|es-ES] Lo apruebo cuando tenga el puerto confirmado. Mientras tanto, dejadlo en estado pendiente.

[LUCÍA|es-AR] Perfecto. Martín, apenas te conteste el proveedor, avisame.

[MARTÍN|es-AR] Dale, te aviso.

[LUCÍA|es-AR] Y otra cosa, Martín: cuando la regla esté activa, probemos juntos. Quiero ver en los logs que el tráfico pasa por donde tiene que pasar.

[MARTÍN|es-AR] ¿Y si el tablero no carga?

[LUCÍA|es-AR] Miramos qué se está bloqueando. Pero no abrimos una regla any any para probar, ¿estamos?

[MARTÍN|es-AR] Estamos. Nada de atajos.

[LUCÍA|es-AR] Miremos cuatro cosas del diálogo. La primera: Martín empezó con "¿me abrís el puerto?". Es informal y está bien entre colegas, pero faltaban datos. Yo respondí preguntando origen, destino y puerto.

[LUCÍA|es-AR] La segunda: para decir que no sin pelear, dije "eso no lo puedo habilitar" y enseguida "hay otra forma". Primero el límite, después la alternativa.

[LUCÍA|es-AR] La tercera: Diego dijo "he leído el ticket hace un momento". Nosotros diríamos "recién leí el ticket". Es la diferencia de la clase cuarenta y cinco.

[LUCÍA|es-AR] Y la cuarta: "cuando tenga el puerto confirmado" y "apenas te conteste el proveedor". Después de cuando y de apenas, si hablamos del futuro, va el subjuntivo.

[NARRADOR|pt-BR] Uma nota de vocabulário. A expressão usada para "assim que" é a palavra que, em português, lembra "apenas". Aqui ela não tem o sentido de "somente": marca o momento em que algo acontece.

[LUCÍA|es-AR] [LENTO] Apenas te conteste el proveedor, avisame.

[LUCÍA|es-AR] Ahora escuchá otra vez la parte de Diego, y prestá atención a sus dos preguntas.

[DIEGO|es-ES] La primera: ¿quién inicia la conexión entre el historiador y el servidor de la DMZ?

[MARTÍN|es-AR] El historiador. Empuja los datos hacia afuera.

[DIEGO|es-ES] Perfecto. Entonces no abráis nada desde la DMZ hacia la planta. La segunda: ¿qué puerto usa esa réplica?

[MARTÍN|es-AR] Eso no lo sé. Le pregunto al proveedor y te confirmo.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca a vos. Son ocho frases para el día a día con el firewall. Primero despacio, después a velocidad normal. Repetí las dos veces.

[LUCÍA|es-AR] Frase uno. La política general.

[LUCÍA|es-AR] [LENTO] Todo lo que no está permitido se bloquea.

[PAUSA 5s]

[LUCÍA|es-AR] Todo lo que no está permitido se bloquea.

[PAUSA 5s]

[LUCÍA|es-AR] Frase dos. El pedido.

[LUCÍA|es-AR] [LENTO] Necesito que habiliten un puerto en el firewall.

[PAUSA 5s]

[LUCÍA|es-AR] Necesito que habiliten un puerto en el firewall.

[PAUSA 5s]

[LUCÍA|es-AR] Frase tres. La regla en voz alta.

[LUCÍA|es-AR] [LENTO] Permitimos tráfico desde la oficina hacia el servidor de la DMZ.

[PAUSA 6s]

[LUCÍA|es-AR] Permitimos tráfico desde la oficina hacia el servidor de la DMZ.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cuatro. La pregunta de control.

[LUCÍA|es-AR] [LENTO] ¿Cuál es el origen, cuál es el destino y qué puerto usa?

[PAUSA 6s]

[LUCÍA|es-AR] ¿Cuál es el origen, cuál es el destino y qué puerto usa?

[PAUSA 6s]

[LUCÍA|es-AR] Frase cinco. Quién inicia.

[LUCÍA|es-AR] [LENTO] La conexión la inicia el historiador, no la oficina.

[PAUSA 5s]

[LUCÍA|es-AR] La conexión la inicia el historiador, no la oficina.

[PAUSA 5s]

[LUCÍA|es-AR] Frase seis. Revisar los registros.

[LUCÍA|es-AR] [LENTO] Voy a chequear los logs para ver qué está bloqueando.

[PAUSA 5s]

[LUCÍA|es-AR] Voy a chequear los logs para ver qué está bloqueando.

[PAUSA 5s]

[LUCÍA|es-AR] Frase siete. Decir que no, con una alternativa.

[LUCÍA|es-AR] [LENTO] Eso no lo puedo habilitar, pero hay otra forma.

[PAUSA 5s]

[LUCÍA|es-AR] Eso no lo puedo habilitar, pero hay otra forma.

[PAUSA 5s]

[LUCÍA|es-AR] Frase ocho, la última. La excepción temporal.

[LUCÍA|es-AR] [LENTO] La regla es temporal y vence el viernes.

[PAUSA 5s]

[LUCÍA|es-AR] La regla es temporal y vence el viernes.

[PAUSA 5s]

[LUCÍA|es-AR] Muy bien. La frase tres es el molde más útil: cambiás el origen y el destino, y ya podés describir cualquier regla.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos. Escuchá la situación, respondé en voz alta en la pausa y después compará con una respuesta posible.

[LUCÍA|es-AR] Desafío uno. Un colega te pide una apertura sin dar detalles. Pedile los tres datos que faltan.

[PAUSA 7s]

[LUCÍA|es-AR] Dale, pero decime el origen, el destino y el puerto.

[LUCÍA|es-AR] Desafío dos. Explicale a un gerente, en una frase, qué significa denegar por defecto.

[PAUSA 7s]

[LUCÍA|es-AR] Significa que el firewall bloquea todo lo que no está permitido.

[LUCÍA|es-AR] Desafío tres. El proveedor necesita acceso solo por hoy. Avisá que vas a crear una regla que vence esta noche.

[PAUSA 7s]

[LUCÍA|es-AR] Voy a crear una regla temporal que vence esta noche.

[DIEGO|es-ES] En España cambiaríamos solo el verbo: voy a crear una regla temporal que caduca esta noche.

[LUCÍA|es-AR] Resumen de hoy. Una regla tiene origen, destino, protocolo, puerto y acción. La política es el criterio, y la lista de acceso se lee en orden. Para pedir una apertura, da el motivo, el responsable y el plazo.

[LUCÍA|es-AR] En la próxima clase algo falla en vivo: latencia, pérdida de paquetes, capturas de tráfico y ventanas de mantenimiento. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau, nos vemos!

[DIEGO|es-ES] ¡Hasta luego!
