# Aula 102 — Defensa en profundidad, inventario de activos y monitoreo pasivo

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! ¿Qué tal? Esta es la clase ciento dos. En la anterior dividimos la planta en zonas y conductos y les pusimos niveles de seguridad.

[LUCÍA|es-AR] Hoy vamos a contestar dos preguntas que aparecen enseguida. La primera: ¿qué hacemos si una protección falla? La segunda: ¿sabemos de verdad qué equipos hay en cada zona?

[LUCÍA|es-AR] La respuesta a la primera se llama defensa en profundidad. La idea es poner varias capas de protección, para que, si una cae, la siguiente siga en pie.

[LUCÍA|es-AR] La respuesta a la segunda es el inventario de activos. Y para construirlo sin molestar a la planta usamos el monitoreo pasivo del tráfico.

[NARRADOR|pt-BR] Em espanhol da Argentina se diz "monitoreo". Na Espanha, como você vai ouvir do Diego, a palavra costuma ser outra, com um final diferente.

[LUCÍA|es-AR] Una frase para empezar, que vas a repetir muchas veces en tu carrera: no se puede proteger lo que no se conoce.

[LUCÍA|es-AR] Pensalo como una casa. Tenés la puerta de calle con llave, una reja, una alarma y un vecino que mira. Si alguien pasa la reja, todavía quedan otras barreras.

[LUCÍA|es-AR] En una planta hacemos lo mismo, con una diferencia importante: las barreras no pueden impedir que el operador haga su trabajo, sobre todo en una emergencia.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Veamos las capas de una defensa en profundidad. La primera es la física: el portón, la sala cerrada, el tablero con llave. Si cualquiera puede tocar el equipo, lo demás sirve de poco.

[LUCÍA|es-AR] La segunda capa es la red: la separación en zonas, el firewall entre ellas y la DMZ industrial entre la planta y la oficina.

[LUCÍA|es-AR] La tercera capa son los equipos. Ahí entran desactivar servicios que no se usan, cambiar las claves de fábrica y aplicar parches cuando se puede.

[LUCÍA|es-AR] La cuarta es la identidad: quién entra, con qué permisos y desde dónde. Y la quinta son las personas y los procedimientos: la capacitación, los pedidos de cambio, las copias de respaldo.

[LUCÍA|es-AR] Fijate cómo se explica con un ejemplo. Si alguien roba una clave, todavía le falta llegar a la red. Si llega a la red, todavía lo frena el firewall. Y si pasa el firewall, el monitoreo lo tiene que ver.

[LUCÍA|es-AR] Ninguna capa es perfecta, y eso está bien. Lo que importa es que no fallen todas por el mismo motivo.

[DIEGO|es-ES] En España también hablamos de defensa en profundidad. Yo suelo compararlo con un castillo: si tenéis solo una muralla muy alta, cuando la saltan, ya está todo perdido.

[LUCÍA|es-AR] Ahora el inventario. Para cada activo anotamos, como mínimo, qué es, dónde está, quién es el responsable y qué tan crítico es.

[LUCÍA|es-AR] Después sumamos los datos técnicos: fabricante, modelo, versión de firmware, dirección IP y dirección MAC. Y con quién se comunica.

[LUCÍA|es-AR] Con la versión de firmware podés responder rápido a una pregunta muy común: ¿tenemos algún equipo afectado por esta vulnerabilidad?

[LUCÍA|es-AR] La criticidad se decide pensando en el proceso. Si este equipo falla, ¿se para la línea? ¿Hay riesgo para las personas? ¿Se arruina el producto?

[LUCÍA|es-AR] El inventario no se hace una sola vez. Es un documento vivo. Cada vez que entra un equipo nuevo, se cambia o se retira, alguien lo tiene que actualizar.

[LUCÍA|es-AR] Por eso conviene atarlo a la gestión de cambios: ningún pedido de cambio se cierra hasta que el inventario esté al día.

[LUCÍA|es-AR] Una buena pregunta para una reunión es: ¿cuándo fue la última vez que alguien verificó este inventario en el piso de planta?

[LUCÍA|es-AR] Porque muchas veces el papel dice una cosa y el tablero muestra otra. El inventario bueno junta las dos miradas: lo que ve la red y lo que ve una persona.

[LUCÍA|es-AR] Pasemos al monitoreo pasivo. Pasivo quiere decir que el sensor escucha, pero no les habla a los equipos. Recibe una copia del tráfico y la analiza.

[LUCÍA|es-AR] Esa copia puede salir de un puerto espejo del switch, como vimos en la clase de troubleshooting, o de un tap, que es un equipo que se intercala en el cable.

[LUCÍA|es-AR] ¿Por qué no hacemos un escaneo activo, como en la oficina? Porque algunos equipos industriales viejos pueden colgarse si reciben paquetes que no esperan.

[LUCÍA|es-AR] Eso no significa que el escaneo activo esté prohibido. Se puede hacer con cuidado, probado antes, en una ventana de mantenimiento y con consultas que el fabricante admite.

[LUCÍA|es-AR] Y el monitoreo pasivo tiene un límite: solo ve lo que pasa por el punto donde escucha. Un equipo que está apagado, o que no habla por ahí, no aparece.

[LUCÍA|es-AR] En cambio, lo que sí hace muy bien es mostrar conversaciones. Qué equipo habla con cuál, con qué protocolo y cada cuánto tiempo.

[LUCÍA|es-AR] Por ejemplo, puede avisarte que una estación está escribiendo valores en un PLC un domingo a la madrugada. Eso no es una lectura común y conviene revisarlo.

[LUCÍA|es-AR] Fijate que el sensor no bloquea nada. Avisa. La decisión de qué hacer sigue siendo de las personas, y eso en una planta da tranquilidad.

[DIEGO|es-ES] Nosotros decimos monitorización pasiva. Por ejemplo: hemos instalado un sensor de monitorización en la planta y ha detectado equipos que nadie conocía.

[LUCÍA|es-AR] Acá lo diríamos así: instalamos un sensor de monitoreo en la planta y detectó equipos que nadie conocía.

[LUCÍA|es-AR] Un consejo para presentar esto. No digas que la planta está desprotegida. Decí qué capas ya existen, cuál falta y qué riesgo queda abierto mientras tanto.

[LUCÍA|es-AR] Suena muy distinto. Por ejemplo: ya tenemos la sala cerrada y el firewall. Lo que nos falta es ver qué pasa adentro de la zona.

[LUCÍA|es-AR] Con esa forma de hablar, la gente de planta se siente parte de la solución y te cuenta cosas que no aparecen en ningún plano.

[LUCÍA|es-AR] Y esas cosas son oro: un cable provisorio, un equipo prestado o una conexión que alguien dejó para salir de un apuro.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Hace una semana que tenemos un sensor escuchando en la planta. Martín recorre los tableros con el teléfono en la mano y yo miro el inventario desde la oficina de Buenos Aires.

[MARTÍN|es-AR] Lucía, ya estoy en el sector de calderas. Decime qué buscamos.

[LUCÍA|es-AR] El sensor muestra un equipo que no está en la planilla. Habla con un PLC de ese sector cada cinco minutos.

[MARTÍN|es-AR] ¿Tenés la dirección IP?

[LUCÍA|es-AR] Sí, termina en punto ochenta y siete. Y por la dirección MAC, parece una computadora industrial chica.

[MARTÍN|es-AR] Acá hay un tablero que no figura en mis planos. Dame un segundo que lo abro. Hay una cajita gris atornillada al fondo.

[LUCÍA|es-AR] ¿Tiene alguna etiqueta?

[MARTÍN|es-AR] Dice que es un registrador de temperatura. Está viejo y lleno de polvo. Nadie me avisó que existía.

[LUCÍA|es-AR] No lo desconectes todavía. Puede que alguien use esos datos para calidad.

[MARTÍN|es-AR] Tranquila, no toco nada. Le pregunto al jefe de turno.

[MARTÍN|es-AR] Ya volví. Dice que calidad usa esos registros para cada lote. Si lo sacamos, no podemos liberar producto.

[LUCÍA|es-AR] Menos mal que no lo desenchufamos. Lo cargamos en el inventario con criticidad media y con la jefa de calidad como responsable.

[MARTÍN|es-AR] ¿Le sacamos fotos?

[LUCÍA|es-AR] Sí, del equipo, de la etiqueta y del tablero. Y anotá a qué switch está conectado.

[MARTÍN|es-AR] Está en el switch del tablero dos, en la boca siete.

[LUCÍA|es-AR] Perfecto. Ahí entra Diego a la llamada.

[DIEGO|es-ES] Hola. He visto vuestro mensaje. ¿Habéis encontrado al intruso?

[LUCÍA|es-AR] Era un registrador de temperatura que nadie tenía en los planos. No es un intruso, pero tampoco estaba controlado.

[DIEGO|es-ES] En Madrid nos ha pasado algo peor. Encontramos un punto de acceso inalámbrico que un técnico había dejado para trabajar más cómodo.

[MARTÍN|es-AR] Eso sí que es grave.

[DIEGO|es-ES] Lo quitamos ese mismo día. Por cierto, ¿tenéis una línea de base del tráfico?

[LUCÍA|es-AR] La estamos armando. Dos semanas de datos normales y después activamos las alertas por comunicaciones nuevas.

[DIEGO|es-ES] Bien. Y aseguraos de que alguien mire esas alertas. Un sensor que nadie revisa no defiende nada.

[LUCÍA|es-AR] Totalmente. Martín y yo nos turnamos, y lo dejamos escrito en el procedimiento.

[MARTÍN|es-AR] Una cosa más antes de cortar. ¿Qué hacemos con el registrador a largo plazo? Con ese sistema tan viejo no le podemos poner ningún parche.

[LUCÍA|es-AR] Por ahora lo dejamos en una zona aparte, con una regla que solo permita mandar los datos al servidor de calidad.

[DIEGO|es-ES] Y yo pediría presupuesto para cambiarlo el año que viene. Las medidas compensatorias ayudan, pero no son eternas.

[LUCÍA|es-AR] Estoy de acuerdo. Lo anoto en el plan, con fecha y responsable, para que no quede en el aire.

[LUCÍA|es-AR] Ahora escuchá otra vez el momento del hallazgo. Prestá atención a cómo Martín describe lo que ve.

[MARTÍN|es-AR] Acá hay un tablero que no figura en mis planos. Dame un segundo que lo abro. Hay una cajita gris atornillada al fondo.

[LUCÍA|es-AR] ¿Tiene alguna etiqueta?

[MARTÍN|es-AR] Dice que es un registrador de temperatura. Está viejo y lleno de polvo. Nadie me avisó que existía.

[LUCÍA|es-AR] No lo desconectes todavía. Puede que alguien use esos datos para calidad.

[LUCÍA|es-AR] Repasemos cuatro puntos del diálogo. Primero: la planilla es la hoja de cálculo donde muchas veces empieza el inventario. "No está en la planilla" quiere decir que nadie lo registró.

[LUCÍA|es-AR] Segundo: "no lo desconectes todavía". Es un imperativo negativo. Frená, confirmá y recién después actuá. En planta, esa frase evita muchos problemas.

[LUCÍA|es-AR] Tercero: "puede que alguien use esos datos". Después de "puede que" va el subjuntivo.

[LUCÍA|es-AR] Cuarto: "menos mal que no lo desenchufamos". Con esa expresión mostrás alivio porque algo malo no pasó.

[NARRADOR|pt-BR] Cuidado com "cargar no inventário". Aqui o verbo quer dizer registrar, lançar os dados no sistema. Não tem relação com carregar a caixinha no braço.

[LUCÍA|es-AR] Y la línea de base es la foto de lo normal: quién habla con quién y cada cuánto. Lo que se sale de esa foto merece una mirada.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Ahora vos. Ocho frases para hablar de defensa e inventario. Repetí en cada pausa, primero despacio y después a velocidad normal.

[LUCÍA|es-AR] Frase uno. El principio.

[LUCÍA|es-AR] [LENTO] No se puede proteger lo que no se conoce.

[PAUSA 5s]

[LUCÍA|es-AR] No se puede proteger lo que no se conoce.

[PAUSA 5s]

[LUCÍA|es-AR] Frase dos. Las capas.

[LUCÍA|es-AR] [LENTO] Si una capa falla, la siguiente tiene que frenar el ataque.

[PAUSA 6s]

[LUCÍA|es-AR] Si una capa falla, la siguiente tiene que frenar el ataque.

[PAUSA 6s]

[LUCÍA|es-AR] Frase tres. Un hallazgo.

[LUCÍA|es-AR] [LENTO] Hay un equipo en la red que no está en el inventario.

[PAUSA 6s]

[LUCÍA|es-AR] Hay un equipo en la red que no está en el inventario.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cuatro. El monitoreo pasivo.

[LUCÍA|es-AR] [LENTO] El sensor escucha el tráfico, pero no les manda nada a los equipos.

[PAUSA 6s]

[LUCÍA|es-AR] El sensor escucha el tráfico, pero no les manda nada a los equipos.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cinco. Un freno a tiempo.

[LUCÍA|es-AR] [LENTO] No lo desconectes hasta que sepamos para qué sirve.

[PAUSA 5s]

[LUCÍA|es-AR] No lo desconectes hasta que sepamos para qué sirve.

[PAUSA 5s]

[LUCÍA|es-AR] Frase seis. La criticidad.

[LUCÍA|es-AR] [LENTO] Si este equipo falla, se para la línea de envasado.

[PAUSA 5s]

[LUCÍA|es-AR] Si este equipo falla, se para la línea de envasado.

[PAUSA 5s]

[LUCÍA|es-AR] Frase siete. La línea de base.

[LUCÍA|es-AR] [LENTO] Primero medimos lo normal y después activamos las alertas.

[PAUSA 6s]

[LUCÍA|es-AR] Primero medimos lo normal y después activamos las alertas.

[PAUSA 6s]

[LUCÍA|es-AR] Frase ocho. Una pregunta para el equipo.

[LUCÍA|es-AR] [LENTO] ¿Quién es el responsable de revisar las alertas?

[PAUSA 5s]

[LUCÍA|es-AR] ¿Quién es el responsable de revisar las alertas?

[PAUSA 5s]

[LUCÍA|es-AR] Muy bien. En la frase cinco, fijate en "sepamos": es el subjuntivo de saber, porque todavía no lo sabemos.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos para cerrar. Escuchá la situación, respondé en voz alta y compará con la respuesta.

[LUCÍA|es-AR] Desafío uno. Una jefa de planta te pregunta por qué no hacés un escaneo activo de toda la red. Contestale.

[PAUSA 8s]

[LUCÍA|es-AR] Porque algunos equipos viejos se pueden colgar. Preferimos empezar con monitoreo pasivo.

[LUCÍA|es-AR] Desafío dos. Martín quiere desenchufar un equipo desconocido. Pedile que no lo haga todavía.

[PAUSA 6s]

[LUCÍA|es-AR] No lo desenchufes todavía. Primero averigüemos para qué sirve.

[LUCÍA|es-AR] Desafío tres. Explicá en una frase qué es la defensa en profundidad.

[PAUSA 8s]

[LUCÍA|es-AR] Son varias capas de protección, para que una falla sola no deje todo expuesto.

[DIEGO|es-ES] Y a un compañero de España le podéis decir: no lo desenchufes todavía, vamos a averiguar para qué sirve.

[LUCÍA|es-AR] Resumen. Varias capas, un inventario vivo y un sensor que escucha sin molestar. Y alguien que mire las alertas, porque la herramienta sola no decide nada.

[LUCÍA|es-AR] En la próxima clase vemos el acceso remoto seguro: cómo dejar entrar a los proveedores sin abrirles toda la planta y sin frenar la operación. ¡Hasta la próxima!

[MARTÍN|es-AR] ¡Chau! Yo me quedo sacando fotos de tableros.

[DIEGO|es-ES] ¡Adiós, nos vemos!
