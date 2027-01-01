# Aula 104 — Arquitectura Zero Trust en ambientes industriales

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! ¿Cómo va? Esta es la clase ciento cuatro. En la anterior controlamos cómo entran los proveedores, con cuenta propia, aprobación y sesión grabada.

[LUCÍA|es-AR] Hoy vamos a ampliar esa idea a todos: personas, equipos y programas. Se llama Zero Trust, y en español también vas a escuchar confianza cero.

[LUCÍA|es-AR] El lema es: nunca confiar, siempre verificar. Quiere decir que estar dentro de la red no alcanza para que te dejen pasar. Cada acceso se decide mirando quién es, desde qué equipo, a qué recurso y en qué contexto.

[NARRADOR|pt-BR] O verbo "alcanzar" aqui não é o nosso alcançar alguma coisa distante. "No alcanza" quer dizer que não basta, não é suficiente.

[LUCÍA|es-AR] El modelo antiguo era como un castillo: una muralla fuerte y, adentro, confianza para todos. El problema es que, si alguien cruza la muralla, camina libre.

[LUCÍA|es-AR] Y en una planta hay que hablar de esto con cuidado, porque ese lema, aplicado sin pensar, puede frenar una línea. Vamos a aprender a explicar las dos cosas: la idea y sus límites.

[LUCÍA|es-AR] Un ejemplo cotidiano. En el aeropuerto no te dejan subir al avión solo porque ya entraste al edificio. Te piden el documento y la tarjeta de embarque en cada paso importante.

[LUCÍA|es-AR] Zero Trust hace algo parecido con los sistemas. Cada vez que alguien quiere llegar a un recurso importante, hay una comprobación, aunque ya esté adentro del edificio.

[LUCÍA|es-AR] Y el contexto cuenta. No es lo mismo el técnico de siempre, desde la estación de siempre, en horario de trabajo, que la misma cuenta desde un equipo desconocido un domingo.

[LUCÍA|es-AR] En el segundo caso, la política puede pedir una verificación extra, avisar a la guardia o directamente negar el acceso.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Primero, los principios, en palabras simples. Uno: verificar de forma explícita. No alcanza con la dirección IP. Hay que saber quién y qué está del otro lado.

[LUCÍA|es-AR] Dos: mínimo privilegio. Cada identidad llega solo a lo que necesita para su tarea. Y tres: asumir que el atacante ya puede estar adentro.

[LUCÍA|es-AR] Esa tercera idea cambia la conversación. La pregunta deja de ser cómo evitar que entren y pasa a ser qué pueden hacer una vez que entraron.

[LUCÍA|es-AR] Ahora, dos términos técnicos. El punto de decisión es el que evalúa la política y dice sí o no. El punto de aplicación es el que hace cumplir esa respuesta.

[LUCÍA|es-AR] Por ejemplo, el sistema de acceso consulta la identidad y el estado del equipo, y decide. Después el firewall o el servidor de salto deja pasar o corta.

[LUCÍA|es-AR] Fijate bien en la expresión hacer cumplir. Una política que nadie hace cumplir es solo un documento lindo.

[DIEGO|es-ES] En España lo decimos igual: hacer cumplir. Por ejemplo: habéis escrito una política muy bonita, pero ¿quién la hace cumplir?

[LUCÍA|es-AR] Nosotros preguntaríamos: escribieron una política muy linda, pero ¿quién la hace cumplir?

[LUCÍA|es-AR] Vamos a los límites en planta. Un PLC viejo no puede verificar identidades. No podés instalarle un agente ni pedirle un segundo factor.

[LUCÍA|es-AR] Entonces la verificación se hace alrededor: en la red, con la microsegmentación, y en el camino de acceso, con el servidor de salto.

[LUCÍA|es-AR] Segundo límite: la disponibilidad y la seguridad de las personas. Un operador tiene que poder frenar una máquina al instante. Ahí no puede haber una pantalla pidiendo un código.

[LUCÍA|es-AR] Por eso, en planta, nunca confiar no significa pedir clave a cada rato. Significa verificar donde se puede sin poner en riesgo el proceso.

[LUCÍA|es-AR] Tercer límite: lo que pasa si el punto de decisión se cae. Hay que decidirlo antes. En una red de planta, las comunicaciones de control tienen que seguir funcionando.

[DIEGO|es-ES] Yo siempre pregunto eso en las reuniones: si se cae el servidor de autenticación, ¿qué le pasa a la fábrica? Si nadie sabe contestar, todavía no estáis listos.

[LUCÍA|es-AR] Otra pregunta muy útil es dónde están las excepciones. Siempre hay alguna: una máquina vieja, un sistema que nadie se anima a tocar, un proveedor con requisitos raros.

[LUCÍA|es-AR] La excepción no es un fracaso. Se documenta, se le pone un responsable y una fecha de revisión, y se la vigila más de cerca.

[DIEGO|es-ES] Nosotros tenemos una lista de excepciones y la revisamos cada trimestre. Si una excepción no tiene dueño, la cuestionamos.

[LUCÍA|es-AR] Y cómo se relaciona con lo que ya vimos. Las zonas y los conductos de la sesenta y dos, cuatro, cuatro, tres te dan el mapa. Zero Trust te dice que no confíes a ciegas ni siquiera dentro de una zona.

[LUCÍA|es-AR] No son ideas que compiten. Se apoyan una a la otra. Y el inventario es la base de las dos, porque no podés escribir una regla para un equipo que no conocés.

[LUCÍA|es-AR] Y una cosa más. Zero Trust no es un producto que se compra y se instala. Es una forma de diseñar, y se avanza por etapas.

[LUCÍA|es-AR] Las etapas, en castellano claro. Primero, ver: inventario y tráfico. Segundo, simular: las reglas solo avisan. Tercero, aplicar: las reglas bloquean, empezando por lo de menor riesgo.

[LUCÍA|es-AR] Para cerrar esta parte, un modo de presentarlo en una reunión de veinte minutos. Empezá por un caso concreto de tu planta, no por la teoría.

[LUCÍA|es-AR] Por ejemplo: hoy, cualquier computadora de la red de control puede escribirle a este PLC. ¿Estamos cómodos con eso?

[LUCÍA|es-AR] Cuando la respuesta es no, recién ahí nombrás Zero Trust, como la forma de ordenar la solución.

[LUCÍA|es-AR] Después mostrás un primer paso chico, con un plazo y una manera de medir si salió bien. Por ejemplo, cuántas comunicaciones sin dueño quedan al final del mes.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Estoy de visita en la planta. Martín y yo almorzamos en el comedor, y él no está muy convencido. Después Diego nos llama desde Madrid.

[MARTÍN|es-AR] Lucía, ¿qué es esto de Zero Trust? Me suena a otra palabra de moda para vender cosas.

[LUCÍA|es-AR] Un poco de moda hay. Pero la idea de fondo es buena. ¿Quién puede llegar hoy al PLC de la envasadora?

[MARTÍN|es-AR] Cualquiera que esté en la red de control, supongo.

[LUCÍA|es-AR] Ahí está el problema. Si una computadora de esa red se infecta, tiene el camino libre hasta el PLC.

[MARTÍN|es-AR] Bueno, pero vos no vas a hacer que el operador ponga un código cada vez que toca la pantalla.

[LUCÍA|es-AR] No, ni loca. La pantalla de la línea sigue igual. Lo que cambia es quién puede hablar con el PLC: solo la pantalla, el historiador y la estación de ingeniería.

[MARTÍN|es-AR] ¿Y si yo necesito conectarme con mi notebook a las tres de la mañana?

[LUCÍA|es-AR] Te identificás, el sistema revisa que tu notebook esté al día y te abre el acceso a ese PLC por un rato.

[MARTÍN|es-AR] ¿Y si el sistema que decide está caído?

[LUCÍA|es-AR] La línea sigue produciendo, porque las reglas entre equipos ya están cargadas. Y para entrar hay una cuenta de emergencia, guardada y controlada.

[MARTÍN|es-AR] Ojo, que si bloqueás algo que no conocemos, me parás la planta.

[LUCÍA|es-AR] Por eso primero las reglas solo van a avisar. Miramos un mes, corregimos y recién después bloqueamos.

[MARTÍN|es-AR] Así sí. Si me avisan antes, te ayudo a revisar las alertas.

[LUCÍA|es-AR] Trato hecho. Mirá, me está llamando Diego.

[DIEGO|es-ES] Hola. ¿Os pillo comiendo?

[LUCÍA|es-AR] Estamos terminando. Le estaba contando a Martín la idea de las etapas.

[DIEGO|es-ES] Nosotros ya estamos en la segunda. Hemos puesto las reglas en modo aviso y han salido conexiones que nadie recordaba.

[MARTÍN|es-AR] ¿Como cuáles?

[DIEGO|es-ES] Una impresora de etiquetas que hablaba directamente con un autómata. Resulta que era necesaria para imprimir el número de lote.

[MARTÍN|es-AR] Si la hubieran bloqueado de entrada, se quedaban sin etiquetas.

[DIEGO|es-ES] Exacto, y sin etiquetas no sale ningún camión. Así que paciencia y mucha observación.

[MARTÍN|es-AR] Antes de que cortes, Diego: ¿cómo se lo contaste a la gente de producción?

[DIEGO|es-ES] Les dije que no íbamos a tocar sus pantallas, y que queríamos que nos avisaran si notaban algo raro.

[LUCÍA|es-AR] ¿Y te creyeron?

[DIEGO|es-ES] Al principio no mucho. Cuando vieron que pasaban las semanas y no se paraba nada, empezaron a colaborar.

[MARTÍN|es-AR] Tiene sentido. La gente de planta cree más en lo que ve que en una presentación.

[LUCÍA|es-AR] Repasemos cuatro cosas. La primera: "ni loca". Es una forma muy informal de decir de ninguna manera. Un hombre dice: ni loco. Con un colega va bien, pero con la dirección no.

[LUCÍA|es-AR] La segunda: "que tu notebook esté al día". Estar al día es tener las actualizaciones que corresponden.

[LUCÍA|es-AR] La tercera: "ojo, que me parás la planta". Con "ojo" se avisa de un riesgo, y el presente suena muy directo.

[LUCÍA|es-AR] La cuarta: "si la hubieran bloqueado". Es el pluscuamperfecto del subjuntivo y habla de algo que no pasó. Por ahora alcanza con que la entiendas.

[NARRADOR|pt-BR] Uma nota sobre o Diego. Ao entrar na chamada, ele perguntou se pegava os dois na hora do almoço. O verbo que ele usou é bem espanhol. Na Argentina quase não se usa nesse sentido, então prefira outro.

[LUCÍA|es-AR] Acá diríamos: ¿los agarro almorzando? Ahora escuchá otra vez la parte en que Martín marca su preocupación.

[MARTÍN|es-AR] Ojo, que si bloqueás algo que no conocemos, me parás la planta.

[LUCÍA|es-AR] Por eso primero las reglas solo van a avisar. Miramos un mes, corregimos y recién después bloqueamos.

[MARTÍN|es-AR] Así sí. Si me avisan antes, te ayudo a revisar las alertas.

[LUCÍA|es-AR] Eso es lo que buscamos: pasar de la desconfianza a la colaboración. La objeción de Martín no era un obstáculo, era información.

[LUCÍA|es-AR] Fijate además en las preguntas de Martín. No se opuso porque sí: preguntó por el operador, por la emergencia y por la caída del sistema. Son exactamente las preguntas que vas a recibir.

[LUCÍA|es-AR] Si las tenés contestadas antes de la reunión, ya ganaste la mitad de la confianza.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Ahora vos. Ocho frases para defender la idea sin asustar a la planta. Repetí en cada pausa.

[LUCÍA|es-AR] Frase uno. El lema.

[LUCÍA|es-AR] [LENTO] Estar dentro de la red no alcanza para tener acceso.

[PAUSA 5s]

[LUCÍA|es-AR] Estar dentro de la red no alcanza para tener acceso.

[PAUSA 5s]

[LUCÍA|es-AR] Frase dos. El mínimo privilegio.

[LUCÍA|es-AR] [LENTO] Cada equipo habla solo con lo que necesita para trabajar.

[PAUSA 6s]

[LUCÍA|es-AR] Cada equipo habla solo con lo que necesita para trabajar.

[PAUSA 6s]

[LUCÍA|es-AR] Frase tres. Asumir la intrusión.

[LUCÍA|es-AR] [LENTO] Partimos de la idea de que el atacante ya puede estar adentro.

[PAUSA 6s]

[LUCÍA|es-AR] Partimos de la idea de que el atacante ya puede estar adentro.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cuatro. El equipo viejo.

[LUCÍA|es-AR] [LENTO] Como el PLC no puede verificar nada, lo protegemos desde la red.

[PAUSA 6s]

[LUCÍA|es-AR] Como el PLC no puede verificar nada, lo protegemos desde la red.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cinco. La promesa a la planta.

[LUCÍA|es-AR] [LENTO] La pantalla del operador sigue funcionando como siempre.

[PAUSA 5s]

[LUCÍA|es-AR] La pantalla del operador sigue funcionando como siempre.

[PAUSA 5s]

[LUCÍA|es-AR] Frase seis. Las etapas.

[LUCÍA|es-AR] [LENTO] Primero las reglas avisan y recién después bloquean.

[PAUSA 5s]

[LUCÍA|es-AR] Primero las reglas avisan y recién después bloquean.

[PAUSA 5s]

[LUCÍA|es-AR] Frase siete. Una pregunta incómoda.

[LUCÍA|es-AR] [LENTO] Si se cae el servidor de autenticación, ¿qué pasa con la línea?

[PAUSA 6s]

[LUCÍA|es-AR] Si se cae el servidor de autenticación, ¿qué pasa con la línea?

[PAUSA 6s]

[LUCÍA|es-AR] Frase ocho. Para bajar expectativas.

[LUCÍA|es-AR] [LENTO] No es un producto que se compra, es un camino por etapas.

[PAUSA 6s]

[LUCÍA|es-AR] No es un producto que se compra, es un camino por etapas.

[PAUSA 6s]

[LUCÍA|es-AR] Muy bien. La expresión "recién después" es muy de acá y sirve para marcar el orden de las cosas.

[LUCÍA|es-AR] Antes de los desafíos, quedate con el orden de la explicación: primero el riesgo, después la idea, y por último el primer paso que vas a dar.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos. Pensá, respondé en la pausa y compará.

[LUCÍA|es-AR] Desafío uno. Un operador cree que le vas a pedir un código cada cinco minutos. Calmalo.

[PAUSA 7s]

[LUCÍA|es-AR] Tranquilo, tu pantalla sigue igual. El cambio está en la red, no en tu trabajo.

[LUCÍA|es-AR] Desafío dos. La dirección quiere activar todos los bloqueos el lunes. Proponé otra cosa.

[PAUSA 8s]

[LUCÍA|es-AR] Yo no bloquearía todo el lunes. Primero pondría las reglas en modo aviso durante un mes.

[LUCÍA|es-AR] Desafío tres. Explicá en una frase la idea de Zero Trust.

[PAUSA 8s]

[LUCÍA|es-AR] Nadie tiene acceso solo por estar en la red: cada acceso se verifica.

[DIEGO|es-ES] Y si queréis decirlo más corto en España: no os fiéis de la red, comprobad cada acceso.

[LUCÍA|es-AR] Resumen. Verificar, dar lo mínimo y asumir que alguien puede estar adentro. Y en planta, avanzar por etapas y sin tocar lo que protege a las personas.

[LUCÍA|es-AR] En la próxima clase seguimos con identidad: inicio de sesión único, doble factor y cómo terminar con las contraseñas compartidas en la fábrica. ¡Hasta la próxima!

[MARTÍN|es-AR] ¡Chau! Me vuelvo a la línea.

[DIEGO|es-ES] ¡Que aproveche! Adiós.
