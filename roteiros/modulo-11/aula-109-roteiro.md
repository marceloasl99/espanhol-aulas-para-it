# Aula 109 — Plan de respuesta, copias de seguridad y lecciones aprendidas

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! Esta es la clase ciento nueve. La vez pasada explicamos un incidente a la dirección. Hoy vemos lo que se hace antes y después: prepararse, recuperarse y aprender.

[LUCÍA|es-AR] Un plan de respuesta a incidentes es un documento corto que dice quién hace qué, a quién se llama y en qué orden, antes de que pase algo.

[LUCÍA|es-AR] Suele tener etapas. Preparación. Detección y análisis. Contención, erradicación y recuperación. Y actividad posterior, que es donde aprendemos.

[LUCÍA|es-AR] Después están las copias de seguridad. En Argentina vas a escuchar backup, resguardo o respaldo. Y el plan de recuperación ante desastres se conoce por la sigla DRP, en inglés.

[LUCÍA|es-AR] La regla de hoy tiene dos partes. Una copia que nunca se restauró no es una garantía. Y una reunión de lecciones aprendidas busca causas, no culpables.

[NARRADOR|pt-BR] Para a cópia de segurança, a Lucía deu três palavras curtas, além do nome completo. As três aparecem no trabalho, e a última você já ouviu na aula cento e três.

[LUCÍA|es-AR] Hay dos números que ordenan toda la conversación. El primero dice cuántos datos podés perder, medidos en tiempo. Se conoce como RPO.

[LUCÍA|es-AR] El segundo dice cuánto puede tardar la recuperación. Se conoce como RTO. Si la línea no puede estar parada más de cuatro horas, ese es tu objetivo.

[LUCÍA|es-AR] Estos números no los decide solo tecnología. Los decide el negocio, porque cuanto más cortos son, más cuesta cumplirlos.

[LUCÍA|es-AR] Una advertencia sobre el plan. Si tiene ochenta páginas, nadie lo lee a las tres de la mañana. Conviene una primera hoja con los pasos y los teléfonos, y los detalles después.

[LUCÍA|es-AR] Esa primera hoja se imprime y se guarda en la sala de control. Y cada vez que cambia una persona o un número, alguien la actualiza.

[LUCÍA|es-AR] También conviene definir niveles de gravedad. No es lo mismo un virus en una computadora de oficina que un cambio no autorizado en un controlador de la caldera.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Empecemos por las copias. Una regla muy conocida se llama tres, dos, uno. Tres copias de los datos, en dos soportes distintos, y una en otro lugar.

[LUCÍA|es-AR] Hoy se agrega una condición: que al menos una copia esté desconectada o no se pueda modificar. Así, si un atacante entra, no puede borrarlo todo.

[DIEGO|es-ES] Nosotros la llamamos copia inmutable o copia desconectada, según el caso, y hablamos de copia de seguridad, no de backup, al menos en los documentos.

[LUCÍA|es-AR] En planta hay que guardar más que archivos: los programas de los PLC, los proyectos de las pantallas, las configuraciones de red, las licencias y las contraseñas de emergencia.

[LUCÍA|es-AR] Y también hay que saber cómo se vuelve a cargar cada cosa. Si el único que sabe restaurar está de vacaciones, la copia sirve de poco.

[LUCÍA|es-AR] Para proponer una prueba decimos: propongo que hagamos una prueba de restauración cada tres meses, en un equipo de repuesto, sin tocar producción.

[LUCÍA|es-AR] Fijate: "propongo que hagamos". Después de "propongo que", el verbo va en subjuntivo.

[LUCÍA|es-AR] Pasemos al plan. Un buen plan tiene contactos actualizados, criterios para declarar un incidente y quién puede decidir parar una línea.

[LUCÍA|es-AR] Y se practica. Un simulacro de mesa es una reunión donde se cuenta un caso inventado y cada uno dice qué haría. Cuesta poco y muestra muchos huecos.

[DIEGO|es-ES] En España también decimos simulacro. Y cuando se hace alrededor de una mesa, sin tocar los sistemas, lo llamamos ejercicio de mesa.

[LUCÍA|es-AR] Ahora, el post mortem, o reunión de lecciones aprendidas. Se hace pocos días después, cuando todavía hay memoria y ya bajó la tensión.

[LUCÍA|es-AR] Se arma una línea de tiempo con horas y hechos. Después se pregunta qué funcionó, qué falló y qué vamos a cambiar.

[LUCÍA|es-AR] Para preguntar por la causa, no decimos "quién fue". Decimos: ¿qué permitió que pasara? Y repetimos la pregunta hasta llegar a algo que se pueda arreglar.

[LUCÍA|es-AR] Por ejemplo. El atacante entró con una cuenta de proveedor. ¿Por qué funcionaba? Porque nadie la había dado de baja. ¿Por qué? Porque no había una lista con fechas.

[LUCÍA|es-AR] Fijate en "nadie la había dado de baja". Es el pluscuamperfecto, el pasado anterior a otro pasado. En un post mortem aparece todo el tiempo.

[DIEGO|es-ES] Para abrir la reunión, yo suelo decir: aquí no buscamos culpables. Cada uno hizo lo que pudo con la información que tenía.

[LUCÍA|es-AR] Excelente frase. Y cada acción termina con un responsable y una fecha, como en la auditoría. Si no, la reunión queda en buenas intenciones.

[LUCÍA|es-AR] La recuperación se hace por prioridad. Primero lo que protege a las personas, después lo que permite producir y al final lo que puede esperar.

[LUCÍA|es-AR] Antes de volver a conectar un equipo restaurado, hay que asegurarse de que esté limpio. Si la copia tiene el programa del atacante, volvés a empezar.

[LUCÍA|es-AR] Por eso se guardan varias versiones. A veces la copia de anoche ya está contaminada y hay que ir una semana atrás.

[LUCÍA|es-AR] Y el informe del post mortem es corto: qué pasó, qué impacto tuvo, qué hicimos bien, qué vamos a cambiar, quién lo hace y para cuándo.

[LUCÍA|es-AR] Unos meses después se revisa. ¿Se hicieron las acciones? Si no, se dice por qué y se pone una fecha nueva. Así el plan mejora de verdad.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Pasó una semana del incidente del domingo. Estamos en la reunión de lecciones aprendidas: Martín, Diego y yo.

[LUCÍA|es-AR] Gracias por venir. Antes de empezar: no buscamos culpables. Queremos entender qué pasó y qué cambiamos. Martín, ¿arrancás con la línea de tiempo?

[MARTÍN|es-AR] Dale. El atacante entró el viernes con la cuenta de un proveedor. El domingo a la una y cuarenta y cinco empezó a cifrar. El monitoreo avisó a las dos y media.

[LUCÍA|es-AR] Cuarenta y cinco minutos entre el inicio y el aviso. ¿Por qué tardó tanto?

[MARTÍN|es-AR] La alerta llegaba a un correo que el fin de semana nadie lee.

[LUCÍA|es-AR] Entonces el problema no es el monitoreo, es adónde manda la alerta. Propongo que las alertas críticas llamen por teléfono a la guardia.

[DIEGO|es-ES] De acuerdo. Y que si no contesta en diez minutos, llamen a una segunda persona.

[DIEGO|es-ES] Hay otra cosa: la cuenta del proveedor. ¿Quién tenía que darla de baja?

[MARTÍN|es-AR] No estaba claro. El contrato había terminado en octubre, y compras nunca nos avisó.

[LUCÍA|es-AR] Entonces falta un paso entre compras y tecnología. Cuando termina un contrato, compras avisa y nosotros cerramos la cuenta el mismo día.

[DIEGO|es-ES] En Madrid ponemos fecha de caducidad a todas las cuentas externas. Si nadie renueva una cuenta, se cierra sola.

[LUCÍA|es-AR] Hacemos las dos cosas. Yo hablo con compras esta semana.

[LUCÍA|es-AR] Anotado. Seguimos. ¿Qué funcionó bien?

[MARTÍN|es-AR] El corte del enlace. Lo habíamos probado en marzo y sabíamos que la línea seguía.

[LUCÍA|es-AR] Eso hay que decirlo en voz alta. Y repetir la prueba cada año.

[DIEGO|es-ES] ¿Y la restauración? Por lo que he visto, tardasteis bastante más de lo previsto.

[LUCÍA|es-AR] Sí. Habíamos dicho cuatro horas y fueron nueve. La copia estaba bien, pero nadie había probado restaurar el servidor completo.

[MARTÍN|es-AR] Además, la clave de la copia estaba guardada en uno de los servidores cifrados.

[DIEGO|es-ES] Con eso os podíais haber quedado sin nada.

[LUCÍA|es-AR] Tal cual. La guardamos en la bóveda y en un sobre cerrado, fuera de la red. ¿Quién lo hace?

[MARTÍN|es-AR] Yo, antes del viernes.

[LUCÍA|es-AR] Bien. La prueba de restauración completa la coordino yo, y la hacemos el mes que viene.

[DIEGO|es-ES] Nosotros podríamos prestaros un equipo para la prueba, si os sirve.

[LUCÍA|es-AR] Nos sirve muchísimo. ¿Algo más que quieran decir?

[MARTÍN|es-AR] Que a las cinco de la mañana ya no pensaba bien. Habría que planificar relevos.

[LUCÍA|es-AR] Completamente de acuerdo. Lo sumamos al plan de respuesta: ningún técnico más de doce horas seguidas.

[MARTÍN|es-AR] Una última. ¿Quién va a leer este informe?

[LUCÍA|es-AR] La dirección recibe un resumen de una página. El detalle queda para nuestros equipos.

[MARTÍN|es-AR] ¿Y aparece mi nombre con lo de la clave?

[LUCÍA|es-AR] No. Aparece que la clave estaba en un lugar que podía quedar afectado. Lo que importa es que ya no vuelva a pasar.

[DIEGO|es-ES] Si me mandáis el borrador, lo comparo con nuestro plan. Seguro que hay cosas que nos conviene copiar.

[LUCÍA|es-AR] El viernes lo tienen. Gracias a los dos, y gracias por la paciencia de ese domingo.

[LUCÍA|es-AR] Repasemos cuatro cosas. La primera: la reunión empezó aclarando que no buscamos culpables. Si no lo decís, la gente se cubre.

[LUCÍA|es-AR] La segunda: cada problema terminó en una acción concreta, con responsable o con fecha.

[LUCÍA|es-AR] La tercera: "lo habíamos probado" y "nadie había probado". El pluscuamperfecto explica cómo llegamos preparados, o sin preparar, al incidente.

[LUCÍA|es-AR] Y la cuarta: "tal cual". En Argentina se usa mucho para dar la razón: exactamente, así es. En España suele significar que algo queda igual, sin cambios.

[NARRADOR|pt-BR] Ou seja, na Argentina essa expressão serve para concordar com alguém, como o nosso isso mesmo. Na Espanha, costuma querer dizer do jeito que está.

[LUCÍA|es-AR] Escuchá otra vez la parte de la restauración.

[DIEGO|es-ES] ¿Y la restauración? Por lo que he visto, tardasteis bastante más de lo previsto.

[LUCÍA|es-AR] Sí. Habíamos dicho cuatro horas y fueron nueve. La copia estaba bien, pero nadie había probado restaurar el servidor completo.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca. Ocho frases sobre el plan, las copias y el aprendizaje. Repetí en cada pausa.

[LUCÍA|es-AR] Frase uno. El plan.

[LUCÍA|es-AR] [LENTO] El plan de respuesta dice quién decide y a quién llamamos.

[PAUSA 5s]

[LUCÍA|es-AR] El plan de respuesta dice quién decide y a quién llamamos.

[PAUSA 5s]

[LUCÍA|es-AR] Frase dos. La copia.

[LUCÍA|es-AR] [LENTO] Una copia que nunca se restauró no es una garantía.

[PAUSA 5s]

[LUCÍA|es-AR] Una copia que nunca se restauró no es una garantía.

[PAUSA 5s]

[LUCÍA|es-AR] Frase tres. El objetivo.

[LUCÍA|es-AR] [LENTO] ¿Cuánto tiempo puede estar parada la línea?

[PAUSA 4s]

[LUCÍA|es-AR] ¿Cuánto tiempo puede estar parada la línea?

[PAUSA 4s]

[LUCÍA|es-AR] Frase cuatro. La propuesta.

[LUCÍA|es-AR] [LENTO] Propongo que hagamos una prueba de restauración cada tres meses.

[PAUSA 6s]

[LUCÍA|es-AR] Propongo que hagamos una prueba de restauración cada tres meses.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cinco. La apertura.

[LUCÍA|es-AR] [LENTO] No buscamos culpables, buscamos qué podemos mejorar.

[PAUSA 5s]

[LUCÍA|es-AR] No buscamos culpables, buscamos qué podemos mejorar.

[PAUSA 5s]

[LUCÍA|es-AR] Frase seis. La causa.

[LUCÍA|es-AR] [LENTO] ¿Qué permitió que pasara?

[PAUSA 3s]

[LUCÍA|es-AR] ¿Qué permitió que pasara?

[PAUSA 3s]

[LUCÍA|es-AR] Frase siete. El antes.

[LUCÍA|es-AR] [LENTO] Nadie había dado de baja la cuenta del proveedor.

[PAUSA 5s]

[LUCÍA|es-AR] Nadie había dado de baja la cuenta del proveedor.

[PAUSA 5s]

[LUCÍA|es-AR] Frase ocho. La acción.

[LUCÍA|es-AR] [LENTO] Cada acción tiene un responsable y una fecha.

[PAUSA 4s]

[LUCÍA|es-AR] Cada acción tiene un responsable y una fecha.

[PAUSA 4s]

[LUCÍA|es-AR] Muy bien. Ahora pensá en una falla que hayas vivido y contá en voz alta dos cosas: qué había fallado antes y qué propondrías cambiar.

[PAUSA 7s]

[LUCÍA|es-AR] Si usaste "había" y "propongo que", ya juntaste dos de las herramientas más útiles de hoy.

[LUCÍA|es-AR] Un último consejo para conducir estas reuniones. Si alguien empieza a acusar a otro, frená con amabilidad: volvamos a los hechos. ¿A qué hora pasó y qué información había?

[LUCÍA|es-AR] Y si alguien se echa toda la culpa, cuidalo también: a cualquiera le puede pasar. Veamos qué lo puede frenar la próxima vez.

[LUCÍA|es-AR] Antes de los desafíos, sumemos dos preguntas para tu propio plan. La primera: si mañana perdés un servidor, ¿sabés en qué orden lo recuperás?

[PAUSA 5s]

[LUCÍA|es-AR] La segunda: ¿dónde están los teléfonos si la red no funciona? Respondé en voz alta, en español y con tus palabras.

[PAUSA 5s]

[LUCÍA|es-AR] Una respuesta posible: primero recupero el servidor de autenticación, después el historiador. Y los teléfonos están impresos en la sala de control.

[LUCÍA|es-AR] El orden depende de cada planta y de lo que produce. Lo importante es que esté escrito y que las personas que van a ejecutarlo lo conozcan antes de que haga falta.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos. Respondé en la pausa y compará.

[LUCÍA|es-AR] Desafío uno. Un director dice que está tranquilo porque hacen copias todas las noches. Contestale con respeto.

[PAUSA 8s]

[LUCÍA|es-AR] Está muy bien. Ahora falta probar que podemos restaurarlas y medir cuánto tardamos.

[LUCÍA|es-AR] Desafío dos. En la reunión alguien pregunta quién abrió el correo. Reformulá la pregunta.

[PAUSA 8s]

[LUCÍA|es-AR] Mejor preguntemos qué permitió que ese correo llegara y causara daño.

[LUCÍA|es-AR] Desafío tres. Decí que, antes del incidente, no habían probado el plan.

[PAUSA 7s]

[LUCÍA|es-AR] Antes del incidente no habíamos probado el plan.

[DIEGO|es-ES] En España lo diríamos igual: antes del incidente no habíamos probado el plan. Aquí la gramática no cambia.

[LUCÍA|es-AR] Resumen. El plan se escribe antes y se practica. Las copias se prueban. Y después de cada incidente, la pregunta es qué cambiamos, no quién fue.

[LUCÍA|es-AR] En la próxima clase juntamos todo el módulo en una simulación de crisis con los equipos de Argentina y de España, y vos vas a hablar. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau! Me voy a guardar esa clave.

[DIEGO|es-ES] ¡Hasta la próxima!
