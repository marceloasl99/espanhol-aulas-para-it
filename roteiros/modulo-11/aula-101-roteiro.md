# Aula 101 — La norma ISA IEC 62443: zonas, conductos y niveles de seguridad

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! Esta es la clase ciento uno y con ella arranca el módulo once: ciberseguridad industrial, identidad y gestión de crisis.

[LUCÍA|es-AR] En el módulo anterior estuviste en el piso de planta: redes, firewalls, PLC, protocolos y hasta un llamado urgente porque se cayó la comunicación de una línea. Ahora la pregunta cambia. Ya no es solo cómo funciona la red, sino cómo la protegemos.

[LUCÍA|es-AR] Y para proteger una planta con un criterio común, usamos una referencia: la serie de normas ISA IEC sesenta y dos mil cuatrocientos cuarenta y tres. Hablando, casi todos la llamamos la sesenta y dos, cuatro, cuatro, tres.

[NARRADOR|pt-BR] Repare que a palavra "norma" é feminina, como em português. E o número costuma ser falado aos pedaços, como você acabou de ouvir.

[LUCÍA|es-AR] Hoy vamos a aprender tres ideas y a decirlas con claridad. Las zonas, los conductos y los niveles de seguridad. Con esas tres palabras podés sostener una reunión entera de diseño.

[LUCÍA|es-AR] Primera idea. La norma habla de sistemas de automatización y control industrial. Son los PLC, las pantallas, los servidores de planta, las redes, y también la gente y los procedimientos que los mantienen.

[LUCÍA|es-AR] Es decir que no es un manual de un equipo. Es un marco para organizar la seguridad de todo el sistema, desde el diseño hasta la operación diaria.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Empecemos por el mapa de la norma. Está dividida en cuatro grandes grupos. El grupo uno es el general: ahí están los conceptos y el vocabulario.

[LUCÍA|es-AR] El grupo dos habla de políticas y procedimientos: por ejemplo, qué programa de seguridad tiene que tener el dueño de la planta y qué se le pide a un proveedor de servicios.

[LUCÍA|es-AR] El grupo tres habla del sistema: cómo evaluar el riesgo, cómo dividir en zonas y qué requisitos tiene que cumplir cada sistema.

[LUCÍA|es-AR] Y el grupo cuatro habla de los componentes: cómo desarrolla sus productos un fabricante y qué funciones de seguridad tiene que ofrecer cada equipo.

[LUCÍA|es-AR] La norma reparte responsabilidades entre tres papeles. El propietario del activo, que es quien opera la planta. El integrador, que arma la solución. Y el fabricante, que crea los productos.

[LUCÍA|es-AR] Fijate en la palabra activo. En seguridad, un activo es cualquier cosa que tiene valor y hay que proteger: un PLC, un servidor, un programa o incluso una receta de producción.

[LUCÍA|es-AR] Ahora, las zonas. Una zona es un grupo de activos que tienen los mismos requisitos de seguridad. Pueden estar juntos físicamente o estar agrupados por su función.

[LUCÍA|es-AR] Por ejemplo: la zona de control de la línea de envasado, la zona de supervisión, la zona de la DMZ industrial. Cada zona tiene un límite claro y un responsable.

[LUCÍA|es-AR] Los conductos son los caminos de comunicación entre zonas. Un conducto agrupa canales que comparten los mismos requisitos de seguridad. En las reuniones vas a escuchar también la palabra en inglés, conduit.

[LUCÍA|es-AR] Una frase muy útil: todo lo que entra o sale de una zona tiene que pasar por un conducto. Si no pasa por un conducto que conocés, tenés un problema.

[DIEGO|es-ES] En España decimos lo mismo, zona y conducto. Lo que sí cambia es el trato. Si hablo con vosotros, digo: tenéis que dibujar las zonas antes de comprar nada.

[LUCÍA|es-AR] Y nosotros diríamos: ustedes tienen que dibujar las zonas antes de comprar nada. O a una sola persona: vos tenés que dibujar las zonas primero.

[NARRADOR|pt-BR] A palavra "conducto" tem um "c" antes do "t" que a nossa não tem. E atenção: para quem trabalha na obra, ela também pode ser simplesmente um duto físico. Na norma, o sentido é o caminho de comunicação.

[LUCÍA|es-AR] Vamos a la tercera idea: los niveles de seguridad. En inglés se llaman security levels y vas a ver la sigla SL. Van del uno al cuatro.

[LUCÍA|es-AR] La diferencia entre un nivel y otro es contra quién te protegés. El nivel uno protege contra errores o accesos casuales, sin mala intención. Por ejemplo, alguien que se conecta al equipo equivocado.

[LUCÍA|es-AR] El nivel dos protege contra alguien que quiere hacer daño, pero con medios simples, pocos recursos y conocimientos generales.

[LUCÍA|es-AR] El nivel tres protege contra un atacante con medios sofisticados, recursos moderados y conocimiento específico de sistemas industriales.

[LUCÍA|es-AR] Y el nivel cuatro protege contra un atacante con muchos recursos, mucha motivación y conocimiento específico. Es el caso más exigente.

[LUCÍA|es-AR] Además, se distinguen tres miradas. El nivel objetivo es el que querés alcanzar. El nivel alcanzado es el que tenés hoy. Y el nivel de capacidad es el que un componente o un sistema puede ofrecer si está bien configurado.

[LUCÍA|es-AR] La diferencia entre el objetivo y el alcanzado es la brecha. Y la brecha es, justamente, el plan de trabajo.

[DIEGO|es-ES] Nosotros también hablamos de brecha. Por ejemplo: hemos medido la zona de envasado y hemos visto una brecha importante en el control de accesos.

[LUCÍA|es-AR] En Argentina, para algo que pasó recién, solemos usar el pasado simple: medimos la zona de envasado y vimos una brecha importante.

[LUCÍA|es-AR] Para terminar, una aclaración que da mucha credibilidad. No toda la planta necesita el mismo nivel. El nivel se decide zona por zona, según el riesgo.

[LUCÍA|es-AR] Hay un detalle más que conviene conocer. La norma ordena los requisitos técnicos en siete grandes familias, que llama requisitos fundamentales.

[LUCÍA|es-AR] La primera es identificar y autenticar: saber quién es cada persona o cada equipo. La segunda es controlar el uso: qué puede hacer cada uno una vez que entró.

[LUCÍA|es-AR] La tercera es la integridad del sistema, o sea, que nadie lo modifique sin permiso. Y la cuarta es la confidencialidad de los datos.

[LUCÍA|es-AR] La quinta es restringir el flujo de datos, y ahí entran las zonas y los conductos. La sexta es responder a tiempo a los eventos.

[LUCÍA|es-AR] Y la séptima es la disponibilidad de los recursos. En una planta, esta última pesa muchísimo, porque una línea parada cuesta dinero desde el primer minuto.

[LUCÍA|es-AR] Una pregunta práctica para cada zona: ¿qué pasa si alguien la altera y qué pasa si se cae? Con esas dos preguntas empieza cualquier evaluación de riesgo.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Martín y yo estamos en una sala de la planta, con un pizarrón, haciendo el primer borrador de zonas. Después se suma Diego por videollamada. Prestá atención a cómo justificamos cada decisión.

[LUCÍA|es-AR] Martín, dibujemos las zonas antes del taller de riesgo. ¿Qué tenés en la línea de envasado?

[MARTÍN|es-AR] Dos PLC, las pantallas de operación, una estación de ingeniería y un variador de velocidad que habla por red.

[LUCÍA|es-AR] ¿La estación de ingeniería la usan solo para esa línea?

[MARTÍN|es-AR] No, la usamos para las tres líneas. Es una sola notebook que va de un tablero a otro.

[LUCÍA|es-AR] Entonces no la pondría dentro de la zona de envasado. Si se conecta a todas las líneas, puede llevar un problema de una a otra.

[MARTÍN|es-AR] Tenés razón. La ponemos en una zona aparte, con reglas propias. ¿Y el sistema de paro de emergencia?

[LUCÍA|es-AR] Los sistemas de seguridad funcional van en su propia zona. No quiero que compartan la red con las pantallas.

[MARTÍN|es-AR] Perfecto. Ahora, ¿cómo llega el historiador a los datos?

[LUCÍA|es-AR] Por un conducto desde la zona de control hasta la zona de supervisión. Ese conducto pasa por el firewall y permite solo la lectura que necesita.

[MARTÍN|es-AR] Hay un módem celular que instaló el fabricante de la envasadora. Lo usan para dar soporte.

[LUCÍA|es-AR] Ese módem es un conducto que no está en el plano. Anotalo bien grande. Es lo primero que tenemos que revisar.

[MARTÍN|es-AR] Anotado. Mirá, ahí está Diego.

[DIEGO|es-ES] Buenas. Os veo con la pizarra llena de cajas. ¿Qué nivel objetivo habéis puesto en envasado?

[LUCÍA|es-AR] Todavía ninguno. Primero queremos evaluar el riesgo: qué puede pasar, qué tan probable es y qué impacto tendría.

[DIEGO|es-ES] Bien hecho. En Valencia pusimos nivel tres a todo y nos ha salido carísimo. Después hemos tenido que revisarlo zona por zona.

[MARTÍN|es-AR] Yo pensaba pedir nivel dos para envasado y nivel tres para el sistema de seguridad funcional.

[DIEGO|es-ES] Me parece razonable como punto de partida, pero dejad por escrito por qué. Si no, el auditor os lo va a preguntar.

[LUCÍA|es-AR] Dale. Cada zona va a tener su nombre, sus activos, su nivel objetivo y la justificación.

[MARTÍN|es-AR] ¿Y las medidas que no podemos aplicar en los equipos viejos?

[LUCÍA|es-AR] Para eso están las medidas compensatorias. Si el PLC no puede pedir usuario y clave, controlamos quién llega a la red donde está.

[LUCÍA|es-AR] Repasemos cuatro cosas del diálogo. La primera: el verbo dibujar, en "dibujemos las zonas". Es un subjuntivo que funciona como propuesta para hacer algo juntos.

[LUCÍA|es-AR] La segunda: "no la pondría dentro de la zona". El condicional suaviza la opinión. Es mucho más amable que decir que está mal.

[LUCÍA|es-AR] La tercera: "ese módem es un conducto que no está en el plano". Es una forma muy clara de señalar un riesgo que nadie había visto.

[LUCÍA|es-AR] La cuarta: Diego dijo "nos ha salido carísimo". Salir caro es costar mucho. En Argentina diríamos: nos salió carísimo.

[LUCÍA|es-AR] Ahora escuchá otra vez el tramo del módem, que es el momento clave de la reunión.

[MARTÍN|es-AR] Hay un módem celular que instaló el fabricante de la envasadora. Lo usan para dar soporte.

[LUCÍA|es-AR] Ese módem es un conducto que no está en el plano. Anotalo bien grande. Es lo primero que tenemos que revisar.

[MARTÍN|es-AR] Anotado. Mirá, ahí está Diego.

[DIEGO|es-ES] Buenas. Os veo con la pizarra llena de cajas. ¿Qué nivel objetivo habéis puesto en envasado?

[LUCÍA|es-AR] Todavía ninguno. Primero queremos evaluar el riesgo: qué puede pasar, qué tan probable es y qué impacto tendría.

[NARRADOR|pt-BR] Uma nota: na Argentina, o quadro onde se desenha na sala é o "pizarrón". Diego chamou de "pizarra", que é a forma da Espanha. E "tablero", na planta, é o painel elétrico.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca a vos. Son ocho frases para una reunión de diseño. Primero va despacio y la repetís. Después va a velocidad normal y la repetís otra vez.

[LUCÍA|es-AR] Frase uno. Qué es una zona.

[LUCÍA|es-AR] [LENTO] Una zona agrupa activos con los mismos requisitos de seguridad.

[PAUSA 6s]

[LUCÍA|es-AR] Una zona agrupa activos con los mismos requisitos de seguridad.

[PAUSA 6s]

[LUCÍA|es-AR] Frase dos. Qué es un conducto.

[LUCÍA|es-AR] [LENTO] Toda la comunicación entre zonas pasa por un conducto.

[PAUSA 5s]

[LUCÍA|es-AR] Toda la comunicación entre zonas pasa por un conducto.

[PAUSA 5s]

[LUCÍA|es-AR] Frase tres. El nivel objetivo.

[LUCÍA|es-AR] [LENTO] El nivel objetivo de esta zona es dos.

[PAUSA 5s]

[LUCÍA|es-AR] El nivel objetivo de esta zona es dos.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cuatro. La brecha.

[LUCÍA|es-AR] [LENTO] Hay una brecha entre el nivel objetivo y el alcanzado.

[PAUSA 6s]

[LUCÍA|es-AR] Hay una brecha entre el nivel objetivo y el alcanzado.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cinco. Una opinión con condicional.

[LUCÍA|es-AR] [LENTO] Yo no pondría la estación de ingeniería en esa zona.

[PAUSA 6s]

[LUCÍA|es-AR] Yo no pondría la estación de ingeniería en esa zona.

[PAUSA 6s]

[LUCÍA|es-AR] Frase seis. El riesgo primero.

[LUCÍA|es-AR] [LENTO] El nivel se decide según el riesgo de cada zona.

[PAUSA 5s]

[LUCÍA|es-AR] El nivel se decide según el riesgo de cada zona.

[PAUSA 5s]

[LUCÍA|es-AR] Frase siete. Un equipo viejo.

[LUCÍA|es-AR] [LENTO] Como el equipo no lo permite, aplicamos una medida compensatoria.

[PAUSA 6s]

[LUCÍA|es-AR] Como el equipo no lo permite, aplicamos una medida compensatoria.

[PAUSA 6s]

[LUCÍA|es-AR] Frase ocho. Un pedido al equipo.

[LUCÍA|es-AR] [LENTO] Necesito que dejen por escrito la justificación de cada zona.

[PAUSA 6s]

[LUCÍA|es-AR] Necesito que dejen por escrito la justificación de cada zona.

[PAUSA 6s]

[LUCÍA|es-AR] Muy bien. La frase más difícil suele ser la última, por el subjuntivo. Después de "necesito que", va "dejen", con e.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos. Yo te planteo la situación, vos respondés en la pausa y después escuchás una respuesta posible.

[LUCÍA|es-AR] Desafío uno. Un gerente te pregunta qué es un conducto. Explicáselo en una frase.

[PAUSA 8s]

[LUCÍA|es-AR] Es el camino de comunicación entre dos zonas, con reglas sobre lo que puede pasar.

[LUCÍA|es-AR] Desafío dos. Martín quiere poner nivel cuatro en toda la planta. Decile, con amabilidad, que no lo harías.

[PAUSA 8s]

[LUCÍA|es-AR] Yo no pondría nivel cuatro en todo. Primero evaluaría el riesgo de cada zona.

[LUCÍA|es-AR] Desafío tres. Encontraste una conexión que no figura en el plano. Avisale a tu equipo.

[PAUSA 7s]

[LUCÍA|es-AR] Ojo, hay un conducto que no está en el plano. Hay que revisarlo.

[DIEGO|es-ES] En España también podríais decir: cuidado, hay un conducto que no aparece en el plano.

[LUCÍA|es-AR] Resumen de hoy. Las zonas agrupan activos, los conductos conectan zonas y los niveles, del uno al cuatro, dicen contra qué atacante nos protegemos.

[LUCÍA|es-AR] En la próxima clase hablamos de defensa en profundidad, inventario de activos y monitoreo pasivo, porque no se puede proteger lo que no se conoce. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau! Voy a buscar ese módem.

[DIEGO|es-ES] ¡Hasta luego a todos!
