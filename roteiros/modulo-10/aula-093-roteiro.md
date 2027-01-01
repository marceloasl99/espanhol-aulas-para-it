# Aula 093 — Troubleshooting en vivo

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! ¿Cómo andás? Clase noventa y tres. La vez pasada abrimos puertos con calma, con ticket y con aprobación. Hoy no hay calma: algo falla en vivo y hay que encontrar el motivo.

[LUCÍA|es-AR] Vamos a hablar de latencia, de pérdida de paquetes, de capturas de tráfico y de ventanas de mantenimiento.

[LUCÍA|es-AR] Son tres objetivos. Primero, describir un síntoma con precisión. Segundo, narrar lo que estás probando mientras lo probás. Y tercero, proponer un cambio con su horario y su vuelta atrás.

[LUCÍA|es-AR] La regla de oro para hablar en medio de un problema es esta: primero el síntoma, después desde cuándo, y después a quién afecta.

[LUCÍA|es-AR] [LENTO] El síntoma. Desde cuándo. A quién afecta.

[LUCÍA|es-AR] Decir que la red anda mal no ayuda a nadie. En cambio, decir que las pantallas de la línea dos se congelan desde las diez de la noche ya orienta la búsqueda.

[NARRADOR|pt-BR] Um lembrete. O verbo que em português significa caminhar é usado na Argentina para dizer que algo funciona ou não funciona. Você vai ouvir isso a toda hora num problema.

[LUCÍA|es-AR] [LENTO] La red anda lenta. El ping no anda.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Empecemos por la latencia. Es el tiempo que tarda un paquete en llegar. El ping mide la ida y la vuelta. Decimos que la latencia es alta o baja, que sube, que baja o que se dispara.

[LUCÍA|es-AR] Se dispara es muy expresivo. Significa que sube de golpe y mucho. A las diez, la latencia se dispara a trescientos milisegundos.

[LUCÍA|es-AR] Cuando la demora cambia todo el tiempo, hablamos de variación de latencia, o de jitter. En una red industrial, esa variación puede molestar más que la demora misma.

[LUCÍA|es-AR] Segundo concepto: la pérdida de paquetes. Decimos se pierden paquetes, o hay un diez por ciento de pérdida.

[LUCÍA|es-AR] Fijate en los dos verbos. Con la demora decimos tarda. El paquete tarda. Con la pérdida decimos se pierde. El paquete se pierde.

[LUCÍA|es-AR] Para probar la conectividad usamos ping y traceroute. Hablando, decimos hacer un ping o tirar un ping. Tirale un ping al PLC.

[DIEGO|es-ES] En España solemos decir lanzar un ping. Lanza un ping al autómata. Y a los PLC los llamamos muchas veces autómatas.

[LUCÍA|es-AR] Cuando el ping no alcanza, capturamos el tráfico. En Argentina le decimos captura o dump. Hacemos una captura en el puerto del switch.

[DIEGO|es-ES] Nosotros decimos captura o volcado. Haz un volcado del tráfico. Volcado es la palabra que traduce dump, y aparece bastante en documentos.

[LUCÍA|es-AR] Para capturar sin cortar nada, se configura un puerto espejo. El switch copia el tráfico de un puerto a otro, y ahí conectamos la notebook con el analizador.

[NARRADOR|pt-BR] Atenção: na Argentina, o computador portátil é chamado pela palavra inglesa que, no Brasil, também se usa. Na Espanha, a palavra do dia a dia é outra, e Diego a diz agora.

[DIEGO|es-ES] En España lo llamamos portátil. Conecta el portátil al puerto espejo.

[LUCÍA|es-AR] Ahora, cómo narrar lo que estás haciendo. Usamos el gerundio, como en la clase cuarenta y dos. Estoy mirando los contadores. Estoy capturando tráfico. Seguimos perdiendo paquetes.

[LUCÍA|es-AR] Y para decir hace cuánto que pasa algo, usamos llevar más gerundio. Llevamos una hora probando. Y también sin gerundio: la línea lleva veinte minutos parada.

[LUCÍA|es-AR] Dos verbos que no pueden faltar: descartar y confirmar. Descartamos el cable. Descartamos el firewall. Confirmamos que el problema está en el switch.

[LUCÍA|es-AR] En los contadores del switch aparecen errores. Decimos hay errores CRC en el puerto doce. Suele indicar un problema físico: el cable, el conector o una interferencia.

[LUCÍA|es-AR] Otro sospechoso clásico es el bucle en la red. Acá decimos muchas veces loop, en inglés. El tráfico da vueltas, se multiplica y satura todo.

[LUCÍA|es-AR] Y el cuello de botella es el punto que limita a todos los demás. El enlace hacia la planta es el cuello de botella.

[LUCÍA|es-AR] Por último, la ventana de mantenimiento: un horario acordado para hacer cambios sin sorprender a nadie. Decimos pedir una ventana, aprobar una ventana y cerrar la ventana.

[LUCÍA|es-AR] Dentro de la ventana hay un plan de vuelta atrás. También se escucha rollback. Es la respuesta a una pregunta simple: si sale mal, ¿cómo volvemos?

[DIEGO|es-ES] En España hablamos de plan de marcha atrás. Si el cambio falla, damos marcha atrás.

[LUCÍA|es-AR] Antes del diálogo, un método para hablar mientras investigás. Vamos por capas, de abajo hacia arriba: primero lo físico, después el enlace, después el direccionamiento y al final la aplicación.

[LUCÍA|es-AR] En voz alta suena así. Escuchá cómo se ordena.

[LUCÍA|es-AR] [LENTO] Primero reviso el cable y la luz del puerto. Después miro la VLAN. Después pruebo el ping. Y al final pruebo la aplicación.

[LUCÍA|es-AR] Esos cuatro pasos evitan el error más común: pasar media hora mirando el firewall cuando había un cable mal enchufado.

[LUCÍA|es-AR] Para hablar de la luz del puerto decimos la lucecita o el led. El led está apagado, está fijo o está titilando. Titilar es encenderse y apagarse muy rápido.

[DIEGO|es-ES] Nosotros decimos que el led parpadea. Si no parpadea, no hay actividad en el puerto.

[LUCÍA|es-AR] Otras preguntas que sirven mucho. ¿Cambió algo hoy? ¿Alguien tocó el tablero? ¿Pasó antes? La primera es la más valiosa, porque muchos problemas vienen de un cambio reciente.

[LUCÍA|es-AR] [LENTO] ¿Cambió algo desde ayer?

[LUCÍA|es-AR] Y para separar lo que sabés de lo que suponés, usá estas dos fórmulas. Lo que sabemos es que hay errores en el puerto. Lo que sospechamos es que el cable está dañado.

[LUCÍA|es-AR] También sirven me parece que, puede ser que y todo indica que. Ojo: después de puede ser que va el subjuntivo. Puede ser que el cable esté roto.

[LUCÍA|es-AR] En cambio, después de me parece que, en afirmativo, va el indicativo. Me parece que el cable está roto.

[LUCÍA|es-AR] Por último, cuando das un parte a quien espera, decí cuándo vas a volver a hablar. Por ejemplo: en quince minutos les doy otra actualización.

[LUCÍA|es-AR] Esa frase calma mucho. Aunque todavía no tengas la causa, la gente sabe que alguien está encima del problema.

[DIEGO|es-ES] En España, estar encima de un tema se dice igual. Y a esa actualización la llamamos muchas veces informe de situación.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Son las once de la noche. En la planta, las pantallas de operación se congelan. Martín está ahí, yo estoy en casa, y Diego se suma desde Madrid, donde ya es de madrugada.

[MARTÍN|es-AR] Lucía, perdoná la hora. Las pantallas de la línea dos se están congelando.

[LUCÍA|es-AR] No pasa nada. ¿Desde cuándo y cuántas pantallas son?

[MARTÍN|es-AR] Desde hace media hora. Son las tres de la línea dos. Las de la línea uno andan bien.

[LUCÍA|es-AR] Perfecto, eso ayuda. ¿Se congelan y vuelven, o quedan muertas?

[MARTÍN|es-AR] Vuelven solas. Quedan congeladas unos diez segundos y después se actualizan.

[LUCÍA|es-AR] Entonces es intermitente. Tirale un ping continuo al PLC de la línea dos y decime qué ves.

[MARTÍN|es-AR] Ahí va. La mayoría responde en dos milisegundos, pero cada tanto hay varios sin respuesta.

[LUCÍA|es-AR] Estamos perdiendo paquetes. Estoy entrando al switch del tablero. Dame un segundo.

[LUCÍA|es-AR] Mirá, el puerto ocho tiene un montón de errores CRC, y el contador sigue subiendo.

[MARTÍN|es-AR] El puerto ocho es el enlace hacia el tablero de la línea dos. Hoy a la tarde movieron una bandeja de cables ahí.

[DIEGO|es-ES] Hola. He visto vuestros mensajes. Antes de tocar nada, ¿habéis descartado un bucle en la red?

[LUCÍA|es-AR] Sí. El tráfico está normal y no hay tormenta de broadcast. El problema está en ese puerto.

[DIEGO|es-ES] Entonces huele a cable dañado. ¿Tenéis un enlace de reserva?

[MARTÍN|es-AR] Sí, hay una fibra libre, pero habría que parchear los dos extremos.

[LUCÍA|es-AR] Si cambiamos el enlace ahora, ¿cuánto tiempo se corta la comunicación?

[MARTÍN|es-AR] Menos de un minuto. Pero la línea está produciendo.

[LUCÍA|es-AR] Entonces no lo hacemos sin avisar. A las doce hay cambio de turno y la línea para quince minutos. Pidamos esa ventana.

[DIEGO|es-ES] Me parece sensato. Si falla, volvéis al cable actual y lo revisáis por la mañana.

[MARTÍN|es-AR] Dale. Le aviso al supervisor del turno y preparo los patch cords.

[LUCÍA|es-AR] Mientras tanto, dejo una captura corriendo en el puerto espejo, por si aparece algo más.

[MARTÍN|es-AR] ¿Aviso también que las pantallas pueden seguir congelándose hasta las doce?

[LUCÍA|es-AR] Sí. Y aclarale al supervisor que el proceso sigue controlado por el PLC. Lo que falla es la visualización.

[MARTÍN|es-AR] Lo verifico con él en la línea y te confirmo.

[DIEGO|es-ES] Muy bien. Cuando terminéis, dejad todo anotado en el ticket: la causa, el cambio y la hora.

[LUCÍA|es-AR] Dale. A las doce y media les doy otra actualización.

[LUCÍA|es-AR] Repasemos cuatro cosas del diálogo. La primera: mis preguntas. Desde cuándo, cuántas y qué hacen exactamente. Con tres preguntas pasamos de una queja a un síntoma.

[LUCÍA|es-AR] La segunda: cada tanto. Martín dijo que cada tanto hay pings sin respuesta. Significa de vez en cuando, y es muy común.

[LUCÍA|es-AR] La tercera: Diego dijo huele a cable dañado. Es informal y la usamos en los dos países. Significa que todo apunta a eso, aunque todavía no esté confirmado.

[LUCÍA|es-AR] Y la cuarta: la forma de proponer. Yo dije pidamos esa ventana. Es el imperativo de nosotros, y suena a decisión compartida.

[NARRADOR|pt-BR] Uma nota. Quando Martín diz a palavra que lembra "bandeja", ele fala da calha metálica por onde passam os cabos. É o termo normal na instalação elétrica.

[LUCÍA|es-AR] [LENTO] La bandeja de cables.

[LUCÍA|es-AR] Escuchá otra vez el momento en que aparece la causa.

[LUCÍA|es-AR] Mirá, el puerto ocho tiene un montón de errores CRC, y el contador sigue subiendo.

[MARTÍN|es-AR] El puerto ocho es el enlace hacia el tablero de la línea dos. Hoy a la tarde movieron una bandeja de cables ahí.

[LUCÍA|es-AR] Fijate también en cómo cerró la llamada. Quedó claro quién avisa, quién prepara los cables, qué se anota y cuándo volvemos a hablar.

[LUCÍA|es-AR] Podés copiar esa fórmula al final de cualquier incidente: Martín avisa al supervisor, yo dejo la captura y a las doce y media hay otra actualización.

[LUCÍA|es-AR] Y escuchá la diferencia de Diego: cuando terminéis, dejad todo anotado. Nosotros diríamos: cuando terminen, dejen todo anotado.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca a vos. Ocho frases para cuando algo falla. Primero despacio, después a velocidad normal. Hablá con calma, como si la línea dependiera de eso.

[LUCÍA|es-AR] Frase uno. El síntoma.

[LUCÍA|es-AR] [LENTO] Las pantallas se congelan desde hace media hora.

[PAUSA 5s]

[LUCÍA|es-AR] Las pantallas se congelan desde hace media hora.

[PAUSA 5s]

[LUCÍA|es-AR] Frase dos. La pérdida.

[LUCÍA|es-AR] [LENTO] Estamos perdiendo paquetes en el enlace de la línea dos.

[PAUSA 6s]

[LUCÍA|es-AR] Estamos perdiendo paquetes en el enlace de la línea dos.

[PAUSA 6s]

[LUCÍA|es-AR] Frase tres. La latencia.

[LUCÍA|es-AR] [LENTO] La latencia se dispara cada tanto.

[PAUSA 5s]

[LUCÍA|es-AR] La latencia se dispara cada tanto.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cuatro. Cuánto tiempo llevás.

[LUCÍA|es-AR] [LENTO] Llevamos una hora probando y todavía no encontramos la causa.

[PAUSA 6s]

[LUCÍA|es-AR] Llevamos una hora probando y todavía no encontramos la causa.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cinco. Descartar.

[LUCÍA|es-AR] [LENTO] Ya descartamos el firewall y el servidor.

[PAUSA 5s]

[LUCÍA|es-AR] Ya descartamos el firewall y el servidor.

[PAUSA 5s]

[LUCÍA|es-AR] Frase seis. La captura.

[LUCÍA|es-AR] [LENTO] Voy a dejar una captura corriendo en el puerto espejo.

[PAUSA 6s]

[LUCÍA|es-AR] Voy a dejar una captura corriendo en el puerto espejo.

[PAUSA 6s]

[LUCÍA|es-AR] Frase siete. La ventana.

[LUCÍA|es-AR] [LENTO] Necesitamos una ventana de mantenimiento de quince minutos.

[PAUSA 6s]

[LUCÍA|es-AR] Necesitamos una ventana de mantenimiento de quince minutos.

[PAUSA 6s]

[LUCÍA|es-AR] Frase ocho, la última. La vuelta atrás.

[LUCÍA|es-AR] [LENTO] Si el cambio falla, volvemos al cable anterior.

[PAUSA 5s]

[LUCÍA|es-AR] Si el cambio falla, volvemos al cable anterior.

[PAUSA 5s]

[LUCÍA|es-AR] Muy bien. Con las frases uno, cinco y siete ya podés dar un reporte completo en una llamada.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos. Respondé en voz alta en la pausa y compará después.

[LUCÍA|es-AR] Desafío uno. Un operador te dice que la red anda mal. Hacele una pregunta para saber desde cuándo pasa.

[PAUSA 6s]

[LUCÍA|es-AR] ¿Desde cuándo pasa esto?

[LUCÍA|es-AR] Desafío dos. Contale a tu jefe que llevan dos horas revisando y que ya descartaron el cable.

[PAUSA 7s]

[LUCÍA|es-AR] Llevamos dos horas revisando y ya descartamos el cable.

[LUCÍA|es-AR] Desafío tres. Pedí permiso para hacer el cambio esta noche, dentro de una ventana.

[PAUSA 7s]

[LUCÍA|es-AR] ¿Podemos hacer el cambio esta noche, en una ventana de mantenimiento?

[DIEGO|es-ES] En España le añadiríamos el plan: y si algo falla, damos marcha atrás.

[LUCÍA|es-AR] Resumen de hoy. Síntoma, desde cuándo y a quién afecta. La latencia se dispara, los paquetes se pierden, las causas se descartan, y los cambios van con ventana y vuelta atrás.

[LUCÍA|es-AR] Un consejo final: la próxima vez que tengas un problema real, describilo primero en voz alta, en español, aunque estés solo. Vas a notar enseguida qué palabra te falta.

[LUCÍA|es-AR] En la próxima clase tomamos distancia del cable y miramos el mapa completo: el modelo Purdue, la microsegmentación y la DMZ industrial. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau, que descanses!

[DIEGO|es-ES] ¡Hasta mañana!
