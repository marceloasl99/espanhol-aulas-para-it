# Aula 111 — IA en la industria: predecir, automatizar y cuidar la planta

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! ¿Cómo andás? Esta es la clase ciento once y con ella empieza el último módulo del curso: inteligencia artificial, liderazgo y fluidez ejecutiva.

[LUCÍA|es-AR] En el módulo anterior cerramos con una simulación de crisis, con equipos de Argentina y de España. Ahí se trataba de apagar un incendio. Hoy el ritmo es otro: vamos a hablar de cómo enterarnos antes de que algo se rompa.

[LUCÍA|es-AR] El tema es la inteligencia artificial en la llamada industria cuatro punto cero. Vamos a ver tres cosas: el mantenimiento predictivo, la automatización inteligente y los riesgos que aparecen en un ambiente industrial.

[NARRADOR|pt-BR] Uma nota de escrita logo no começo. Em espanhol, a sigla de inteligência artificial tem as mesmas duas letras do português, mas a palavra inteligência perde o acento.

[LUCÍA|es-AR] Empecemos por el mantenimiento. Hay tres formas clásicas de hacerlo. El mantenimiento correctivo es el que hacés cuando el equipo ya falló. Se rompió, lo arreglás.

[LUCÍA|es-AR] El mantenimiento preventivo es el que hacés por calendario. Cada seis meses cambiás la pieza, aunque todavía esté bien.

[LUCÍA|es-AR] Y el mantenimiento predictivo es el que hacés según el estado real del equipo. Medís, comparás y actuás cuando los datos muestran que algo se está degradando.

[LUCÍA|es-AR] La regla del día es separar dos verbos. Predecir es anticipar lo que puede pasar. Prevenir es hacer algo para que no pase. El modelo predice. Las personas previenen.

[NARRADOR|pt-BR] Atenção à conjugação: nas formas que a Lucía vai dizer agora, o verbo que ela usou segue o modelo do verbo dizer. No voseo, a força cai na última sílaba, e na terceira pessoa o radical muda.

[LUCÍA|es-AR] Así es. Vos predecís. El modelo predice. En el pasado, el modelo predijo la falla. Y en subjuntivo, quiero que el sistema prediga las paradas.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] ¿Qué mide un sistema predictivo? Por ejemplo, la vibración, la temperatura, la presión y el consumo de corriente de un motor. Son señales que los sensores registran todo el tiempo.

[LUCÍA|es-AR] Con esos datos se entrena un modelo. El modelo aprende cómo se comporta el equipo cuando está sano. Después, cuando algo se aparta de lo normal, marca una anomalía.

[LUCÍA|es-AR] Fijate en esta frase: la vibración de la bomba está fuera de lo habitual. No digo que la bomba se vaya a romper mañana. Digo que vale la pena revisarla.

[LUCÍA|es-AR] El modelo no da certezas, da probabilidades. Por eso hablamos así: es probable que el rodamiento esté gastado. Y como es una probabilidad, después de "es probable que" va el subjuntivo.

[DIEGO|es-ES] En España también decimos rodamiento. Y cuando un equipo deja de funcionar, hablamos mucho de avería. Hemos tenido una avería en la bomba principal.

[LUCÍA|es-AR] En Argentina decimos más falla: tuvimos una falla en la bomba principal. Y en el taller, a un rodamiento muchos le dicen rulemán. En un informe escrito, mejor rodamiento.

[LUCÍA|es-AR] Hay dos errores del modelo que tenés que saber nombrar. El primero es el falso positivo: el sistema avisa de un problema que no existe.

[LUCÍA|es-AR] El segundo es el falso negativo: el problema existe y el sistema no avisa nada. En una planta, el primero te hace perder tiempo. El segundo te puede parar la línea.

[LUCÍA|es-AR] Si hay demasiados falsos positivos, la gente deja de mirar las alertas. Es lo que llamamos fatiga de alertas, y pasa igual en mantenimiento que en seguridad.

[LUCÍA|es-AR] También pasa que el modelo envejece. La máquina cambia, cambia la materia prima, cambia la temporada, y lo que antes era normal ya no lo es. Decimos que el modelo se desajusta o que hay deriva.

[LUCÍA|es-AR] Ahora, la automatización inteligente. La automatización clásica sigue reglas fijas: si la temperatura supera un límite, se detiene el motor. Siempre hace lo mismo ante la misma entrada.

[LUCÍA|es-AR] La automatización inteligente usa un modelo que ajusta parámetros o sugiere decisiones. Por ejemplo, propone bajar la velocidad de una cinta para gastar menos energía.

[LUCÍA|es-AR] La pregunta clave es esta: ¿el modelo sugiere o el modelo ejecuta? No es lo mismo. Si sugiere, una persona decide. Si ejecuta, el modelo le está escribiendo al PLC.

[LUCÍA|es-AR] Y ahí aparecen los riesgos. Primero: para alimentar el modelo hay que sacar datos de la planta. Cada conexión nueva es un camino nuevo que alguien puede aprovechar.

[LUCÍA|es-AR] Segundo: si alguien altera los datos de entrenamiento o las señales de los sensores, el modelo aprende mal o decide mal. A eso se lo llama envenenamiento de datos cuando afecta al entrenamiento.

[LUCÍA|es-AR] Tercero: si el modelo puede escribir en el control, un error suyo tiene consecuencias físicas. Una válvula que se abre cuando no debe no se arregla con un parche.

[LUCÍA|es-AR] Y una buena práctica para empezar: que el sistema solo lea. Los datos salen de la red industrial en un solo sentido, y las órdenes las sigue dando el personal de operación.

[DIEGO|es-ES] En nuestra planta lo hemos hecho así. Los datos salen por un diodo de datos y el ordenador donde corre el modelo no puede enviar nada hacia los autómatas.

[LUCÍA|es-AR] Fijate en tres palabras de Diego. Dijo ordenador por computadora, autómatas por PLC, y dijo "lo hemos hecho" donde yo diría "lo hicimos".

[NARRADOR|pt-BR] O diodo de dados é um equipamento que só deixa a informação passar num sentido. O nome é igual nos dois países.

[LUCÍA|es-AR] Antes del diálogo, practiquemos cómo se le explica todo esto a alguien que no es técnico, por ejemplo al encargado de un turno.

[LUCÍA|es-AR] Yo diría así: el sistema escucha la máquina todo el día y nos avisa cuando empieza a sonar distinto. No adivina el futuro. Nos da tiempo para revisarla.

[LUCÍA|es-AR] Y si pregunta para qué sirve, la respuesta es concreta: para programar la reparación cuando nos conviene, y no cuando la máquina decide parar.

[LUCÍA|es-AR] Hay dos palabras muy útiles ahí. Una parada programada es la que vos planificás. Una parada no programada es la que te sorprende en el medio de la producción.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Martín está en la planta y me llama porque el sistema predictivo marcó una alerta en una bomba de agua de refrigeración. Hay que decidir qué hacer.

[MARTÍN|es-AR] Lucía, ¿tenés un minuto? El sistema nuevo me tiró una alerta en la bomba dos de refrigeración.

[LUCÍA|es-AR] Sí, decime. ¿Qué dice exactamente?

[MARTÍN|es-AR] Dice que la vibración subió un treinta por ciento en la última semana y que hay una probabilidad alta de falla en el rodamiento.

[LUCÍA|es-AR] ¿Y vos qué ves ahí, al lado de la bomba?

[MARTÍN|es-AR] Se escucha un poco más fuerte que la bomba uno, pero no huele a quemado ni está perdiendo agua. La temperatura está apenas arriba.

[LUCÍA|es-AR] ¿Hubo algún cambio estos días? ¿Mantenimiento, otro caudal, algo?

[MARTÍN|es-AR] El lunes subimos el caudal porque la línea tres está trabajando a pleno.

[LUCÍA|es-AR] Entonces puede ser que el modelo no conozca ese régimen de trabajo. Quizás nunca lo vio durante el entrenamiento.

[MARTÍN|es-AR] Puede ser. Pero si es el rodamiento y no hacemos nada, nos quedamos sin refrigeración en el medio del turno.

[LUCÍA|es-AR] Tenés razón, no la ignoremos. Propongo esto: hoy hacés una medición manual de vibración y comparás las dos bombas.

[MARTÍN|es-AR] Dale. Y si la medición confirma el problema, pasamos la carga a la bomba uno y cambiamos el rodamiento en la parada del sábado.

[LUCÍA|es-AR] Perfecto. Y una cosa importante: el sistema no puede parar la bomba solo, ¿no?

[MARTÍN|es-AR] No, está configurado en modo lectura. Avisa y nada más. La decisión la tomamos nosotros.

[LUCÍA|es-AR] Bien. Ahí está Diego en la llamada. Diego, ¿ustedes tuvieron algo parecido?

[DIEGO|es-ES] Pues sí. El mes pasado nos saltó una alerta como esa y resultó ser un sensor mal sujeto. Comprobad la fijación del sensor antes de desmontar nada.

[MARTÍN|es-AR] Buena idea. Lo miro ahora mismo.

[DIEGO|es-ES] Y otra cosa: anotad en el sistema si la alerta era real o no. Así el modelo mejora y vosotros sabéis cuánto podéis fiaros de él.

[LUCÍA|es-AR] Me parece bien. Martín, cargá el resultado cuando termines y lo revisamos juntos a la tarde.

[LUCÍA|es-AR] Repasemos el diálogo. Primero, la expresión "me tiró una alerta". En Argentina, cuando un sistema muestra un mensaje, decimos que lo tiró. Me tiró un error, me tiró un aviso.

[DIEGO|es-ES] En España diríamos que ha saltado una alerta. Me ha saltado un error. Nos saltó una alarma.

[LUCÍA|es-AR] Segundo: "a pleno". La línea está trabajando a pleno significa que está trabajando a toda su capacidad.

[LUCÍA|es-AR] Tercero: el caudal. Es la cantidad de agua que pasa en un tiempo determinado. Hablamos del caudal de una bomba y del caudal de un río.

[LUCÍA|es-AR] Cuarto: yo propuse un plan con un "si". Si la medición confirma el problema, pasamos la carga. Presente después de "si", y presente o futuro en la otra parte. Nunca el presente de subjuntivo después de ese "si".

[LUCÍA|es-AR] Quinto: Diego dijo "comprobad" y "anotad", que son imperativos de vosotros. Nosotros, a dos personas, les decimos comprueben y anoten.

[LUCÍA|es-AR] Escuchá de nuevo mi propuesta, con calma. Fijate en el orden: primero una acción chica para confirmar, después la decisión grande.

[LUCÍA|es-AR] Tenés razón, no la ignoremos. Propongo esto: hoy hacés una medición manual de vibración y comparás las dos bombas.

[MARTÍN|es-AR] Dale. Y si la medición confirma el problema, pasamos la carga a la bomba uno y cambiamos el rodamiento en la parada del sábado.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Ahora te toca a vos. Son ocho frases para hablar de estos sistemas en una reunión. La digo despacio, repetís en la pausa, la digo a velocidad normal y repetís otra vez.

[LUCÍA|es-AR] Frase uno. La diferencia principal.

[LUCÍA|es-AR] [LENTO] El mantenimiento predictivo actúa según el estado real del equipo.

[PAUSA 6s]

[LUCÍA|es-AR] El mantenimiento predictivo actúa según el estado real del equipo.

[PAUSA 5s]

[LUCÍA|es-AR] Frase dos. Lo que hace el modelo.

[LUCÍA|es-AR] [LENTO] El modelo aprende el comportamiento normal y marca las anomalías.

[PAUSA 6s]

[LUCÍA|es-AR] El modelo aprende el comportamiento normal y marca las anomalías.

[PAUSA 5s]

[LUCÍA|es-AR] Frase tres. Hablar de probabilidad.

[LUCÍA|es-AR] [LENTO] Es probable que el rodamiento esté gastado.

[PAUSA 5s]

[LUCÍA|es-AR] Es probable que el rodamiento esté gastado.

[PAUSA 4s]

[LUCÍA|es-AR] Frase cuatro. Dudar con cuidado.

[LUCÍA|es-AR] [LENTO] Puede ser que sea un falso positivo, pero vale la pena revisar.

[PAUSA 6s]

[LUCÍA|es-AR] Puede ser que sea un falso positivo, pero vale la pena revisar.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cinco. El límite del sistema.

[LUCÍA|es-AR] [LENTO] El sistema sugiere, pero la decisión la toma una persona.

[PAUSA 5s]

[LUCÍA|es-AR] El sistema sugiere, pero la decisión la toma una persona.

[PAUSA 5s]

[LUCÍA|es-AR] Frase seis. Un pedido de diseño.

[LUCÍA|es-AR] [LENTO] Necesitamos que los datos salgan de la planta en un solo sentido.

[PAUSA 6s]

[LUCÍA|es-AR] Necesitamos que los datos salgan de la planta en un solo sentido.

[PAUSA 5s]

[LUCÍA|es-AR] Frase siete. Nombrar el riesgo.

[LUCÍA|es-AR] [LENTO] Si el modelo escribe en el PLC, un error tiene consecuencias físicas.

[PAUSA 6s]

[LUCÍA|es-AR] Si el modelo escribe en el PLC, un error tiene consecuencias físicas.

[PAUSA 5s]

[LUCÍA|es-AR] Frase ocho, la última. Un consejo.

[LUCÍA|es-AR] [LENTO] Yo empezaría con el sistema en modo lectura y con un solo equipo.

[PAUSA 6s]

[LUCÍA|es-AR] Yo empezaría con el sistema en modo lectura y con un solo equipo.

[PAUSA 5s]

[LUCÍA|es-AR] Muy bien. Fijate que en la frase seis usamos "necesitamos que" y después el subjuntivo: que los datos salgan. Es la forma más natural de pedir una condición de diseño.

[LUCÍA|es-AR] Y la frase del condicional te sirve en cualquier proyecto: propone sin imponer.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos para terminar. Te planteo una situación, respondés en voz alta en la pausa y después escuchás una respuesta posible.

[LUCÍA|es-AR] Desafío uno. Un jefe de turno te pregunta qué diferencia hay entre el mantenimiento preventivo y el predictivo. Contestale en dos frases.

[PAUSA 10s]

[LUCÍA|es-AR] El preventivo se hace por calendario. El predictivo se hace según lo que muestran los datos del equipo.

[LUCÍA|es-AR] Desafío dos. El sistema marcó una alerta en un motor y no estás seguro de que sea real. Decilo y proponé qué hacer.

[PAUSA 10s]

[LUCÍA|es-AR] Puede ser que sea un falso positivo. Yo haría una medición manual antes de parar la línea.

[LUCÍA|es-AR] Desafío tres. Un proveedor quiere que su modelo ajuste el PLC de forma automática. Respondé con cautela.

[PAUSA 10s]

[LUCÍA|es-AR] Por ahora preferimos que el sistema solo sugiera los cambios y que los apruebe alguien de operación.

[DIEGO|es-ES] Y si el proveedor insiste, en España le diríamos: primero enséñanos cómo se comporta cuando se equivoca.

[LUCÍA|es-AR] Resumen de hoy. Mantenimiento correctivo, preventivo y predictivo. El modelo predice y las personas previenen. Hay falsos positivos, falsos negativos y deriva. Y en la planta, primero que lea y que no escriba.

[LUCÍA|es-AR] En la próxima clase hablamos de gobierno de la inteligencia artificial y de esas herramientas que la gente usa sin avisar. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau! Me voy a mirar la bomba.

[DIEGO|es-ES] ¡Hasta luego!
