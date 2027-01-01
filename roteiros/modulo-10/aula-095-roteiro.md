# Aula 095 — Describir diagramas y topologías en voz alta

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! ¿Cómo andás? Clase noventa y cinco. La vez pasada explicamos los niveles con la imagen de un edificio. Hoy no hay metáfora: compartís pantalla y tenés que describir el diagrama que está ahí.

[LUCÍA|es-AR] El tema es cómo guiar los ojos de los demás. Posiciones, formas, líneas, y las topologías de red más comunes.

[LUCÍA|es-AR] Son tres objetivos. Primero, ubicar cualquier cosa del diagrama con pocas palabras. Segundo, nombrar las topologías. Y tercero, contar el recorrido de un dato sin perder al público.

[LUCÍA|es-AR] La regla de oro es esta: primero el panorama, después la zona y al final el detalle. Y siempre decí dónde estás antes de decir qué es.

[LUCÍA|es-AR] [LENTO] Primero el panorama. Después la zona. Al final, el detalle.

[NARRADOR|pt-BR] Uma nota de vocabulário. O desenho técnico de uma rede se chama "diagrama" ou "esquema", e as duas palavras são masculinas em espanhol, como em português.

[LUCÍA|es-AR] Antes de arrancar, confirmá que se ve. ¿Se ve mi pantalla? ¿Se lee bien o agrando un poco?

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Empecemos por las posiciones. Arriba y abajo. A la izquierda y a la derecha. En el centro. Y para las esquinas: arriba a la derecha, abajo a la izquierda.

[LUCÍA|es-AR] [LENTO] Arriba a la derecha está el firewall.

[LUCÍA|es-AR] Para relacionar cosas usamos al lado de, debajo de, encima de y entre. El firewall está entre la red de oficina y la red de planta.

[LUCÍA|es-AR] Para las formas: un recuadro, un círculo, una nube, un ícono y una flecha. La nube suele representar internet o un servicio externo.

[LUCÍA|es-AR] Para las líneas: una línea continua, una línea punteada y una línea de color. La línea punteada suele indicar un enlace inalámbrico, lógico o de respaldo.

[LUCÍA|es-AR] Por eso conviene aclararlo: en este diagrama, la línea punteada es el enlace de respaldo.

[DIEGO|es-ES] En España a esa línea la llamamos discontinua o de puntos. Si dices línea punteada se entiende perfectamente, pero yo diría discontinua.

[LUCÍA|es-AR] Ahora, los verbos de conexión. Un equipo se conecta a otro, cuelga de otro, depende de otro o pasa por otro.

[LUCÍA|es-AR] Cuelga de es muy gráfico. Los cuatro switches de campo cuelgan del switch central. Quiere decir que están conectados por debajo.

[LUCÍA|es-AR] [LENTO] Las cámaras cuelgan de este switch.

[LUCÍA|es-AR] Para el recorrido: sale de, pasa por y llega a. El dato sale del PLC, pasa por el switch de celda y llega al servidor.

[LUCÍA|es-AR] Vamos a las topologías. Topología en estrella: todos los equipos van a un punto central. Es simple, pero si ese punto falla, se cae todo.

[LUCÍA|es-AR] Topología en anillo: los switches forman un círculo. Si se corta un tramo, el tráfico da la vuelta por el otro lado. Es muy común en planta.

[LUCÍA|es-AR] Para que el anillo no genere un bucle, hace falta un protocolo que deje un camino bloqueado y lo active cuando hay un corte.

[LUCÍA|es-AR] Topología en bus: los equipos comparten una misma línea, como en varias redes de campo más antiguas. Topología en árbol: varias estrellas colgadas en niveles.

[LUCÍA|es-AR] Y topología en malla: muchos caminos entre los equipos. Da mucha redundancia, pero cuesta más y es más difícil de administrar.

[LUCÍA|es-AR] Para señalar con el mouse usamos frases cortas. Acá, donde tengo el cursor. Este recuadro. Esta flecha de arriba.

[DIEGO|es-ES] Nosotros decimos ratón, no mouse. Aquí, donde tengo el ratón. Y para pulsar sobre algo decimos pinchar: pincha en el recuadro.

[LUCÍA|es-AR] Acá decimos hacer clic o cliquear. Cliqueá en el recuadro. Y recordá que acá y ahí ayudan mucho, pero solo si tu público ve el cursor.

[NARRADOR|pt-BR] Atenção: o verbo de Diego também quer dizer furar, como se fura um pneu. No sentido de clicar, é marca da Espanha. Na Argentina, use a forma de Lucía.

[LUCÍA|es-AR] Para pasar de una parte a otra: ahora me voy a la zona de abajo, vamos a hacer zoom, volvamos al panorama.

[LUCÍA|es-AR] Además de las formas, hay que hablar de los colores y de los nombres. En muchos diagramas cada color es una red. Decilo al principio.

[LUCÍA|es-AR] [LENTO] Lo que está en verde es la red industrial. Lo que está en azul es la oficina.

[LUCÍA|es-AR] La fórmula lo que está en verde es muy útil, porque no necesitás recordar el nombre de cada equipo para hablar de un grupo entero.

[LUCÍA|es-AR] Para las etiquetas decimos el nombre que figura arriba del ícono. Figurar significa aparecer escrito. En el diagrama figura como switch central.

[LUCÍA|es-AR] Y para lo que no está en el dibujo: acá falta dibujar un enlace, o esto no figura todavía. Es mejor decirlo antes de que te lo señalen.

[LUCÍA|es-AR] También conviene aclarar si el diagrama es físico o lógico. El físico muestra cables y equipos. El lógico muestra redes, VLAN y caminos del tráfico.

[LUCÍA|es-AR] Podés decirlo así: este es el diagrama lógico, así que no van a ver los cables.

[LUCÍA|es-AR] Para mantener la atención, usá preguntas cortas. ¿Hasta acá vamos bien? ¿Me siguen? ¿Alguna duda antes de pasar a la zona de abajo?

[LUCÍA|es-AR] [LENTO] ¿Hasta acá vamos bien?

[DIEGO|es-ES] En España también diríamos: ¿hasta aquí todo claro? Y si alguien quiere interrumpir, suele decir: perdona, una cosa.

[LUCÍA|es-AR] Acá sería: perdoná, una cosita. El diminutivo suaviza la interrupción y se escucha muchísimo en las reuniones.

[LUCÍA|es-AR] Cuando te preguntan por algo que está en otra parte, podés responder: eso lo vemos en un momento, cuando lleguemos a esa zona.

[LUCÍA|es-AR] Fijate: cuando lleguemos, con subjuntivo, porque todavía no llegamos. Lo vimos en la clase sesenta y cuatro.

[LUCÍA|es-AR] Y para comparar dos versiones, decimos antes y ahora. Antes, cada switch iba directo al central. Ahora forman un anillo.

[LUCÍA|es-AR] Iba es imperfecto, porque describe cómo era la situación. Ahora forman es presente. Con esas dos frases contás una mejora entera.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Le estoy presentando a Diego la red del depósito nuevo. Martín me acompaña desde la planta y aporta los detalles.

[LUCÍA|es-AR] Hola a los dos. Voy a compartir pantalla. ¿Se ve el diagrama?

[DIEGO|es-ES] Se ve, pero las letras me salen muy pequeñas.

[LUCÍA|es-AR] Lo agrando. ¿Ahora sí?

[DIEGO|es-ES] Ahora perfecto. Adelante.

[LUCÍA|es-AR] Primero el panorama. Arriba está la oficina del depósito, en el centro el firewall y abajo la red de campo.

[LUCÍA|es-AR] Vamos abajo. Estos cuatro recuadros son switches, y están unidos en anillo. Uno en cada esquina del depósito.

[DIEGO|es-ES] ¿Y la línea discontinua que sale del segundo?

[LUCÍA|es-AR] Es el enlace inalámbrico hacia la balanza de camiones, que está afuera. Martín, contá por qué no fuimos con fibra.

[MARTÍN|es-AR] Porque había que romper todo el patio. Quedó como solución provisoria, hasta la próxima obra.

[DIEGO|es-ES] Vale. ¿De qué switch cuelgan los lectores de códigos?

[LUCÍA|es-AR] Del de arriba a la izquierda. Acá, donde tengo el cursor. Cuelgan de ese switch por dos puntos de acceso.

[DIEGO|es-ES] Si se cae ese switch, os quedáis sin lectores en todo el depósito, ¿no?

[MARTÍN|es-AR] No. Un punto de acceso está en ese switch y el otro, en el de al lado. Con uno solo se sigue trabajando.

[LUCÍA|es-AR] Perdón, ahí me equivoqué yo. Cuelgan de dos switches distintos. Lo corrijo en el diagrama antes de mandarlo.

[DIEGO|es-ES] Muy bien. Entonces enseñadme el recorrido de una lectura, desde el lector hasta el sistema.

[LUCÍA|es-AR] Dale. Sale del lector, llega al punto de acceso, pasa por el anillo, cruza el firewall y llega al servidor del sistema de depósito, arriba.

[LUCÍA|es-AR] ¿Hasta acá vamos bien?

[DIEGO|es-ES] Sí. Perdona, una cosa: ¿ese anillo lo habéis probado con un corte de verdad?

[MARTÍN|es-AR] Lo probamos la semana pasada. Desenchufé un tramo y la red siguió andando por el otro lado.

[LUCÍA|es-AR] Y quedó una alarma en el sistema de monitoreo, que es justo lo que queríamos. Si no avisa, nadie se entera de que el anillo está abierto.

[DIEGO|es-ES] Eso es importante. Añadidlo en una nota al lado del anillo.

[MARTÍN|es-AR] Dale, lo agrego abajo, con la fecha de la prueba.

[DIEGO|es-ES] Ha quedado clarísimo. Pasadme el diagrama corregido y lo archivo.

[LUCÍA|es-AR] Te lo mando apenas lo corrija.

[LUCÍA|es-AR] Repasemos cuatro cosas. La primera: antes de explicar, confirmé que se veía. Diego no veía bien, y si no preguntaba, perdíamos cinco minutos.

[LUCÍA|es-AR] La segunda: seguí el orden. Primero el panorama, con arriba, centro y abajo, y recién después los switches.

[LUCÍA|es-AR] La tercera: me corregí. Dije perdón, ahí me equivoqué yo. Corregirse en voz alta suena profesional, no débil.

[LUCÍA|es-AR] Y la cuarta: enseñadme y pasadme. Diego usa el imperativo de vosotros. Nosotros diríamos muéstrenme y pásenme. Fijate además que él dice enseñar donde nosotros decimos mostrar.

[NARRADOR|pt-BR] Duas palavras do diálogo. A que lembra "balança" é a balança de caminhões. E a que lembra "provisória" tem o mesmo sentido do português: algo temporário.

[LUCÍA|es-AR] Escuchá otra vez cómo se cuenta un recorrido completo.

[LUCÍA|es-AR] Dale. Sale del lector, llega al punto de acceso, pasa por el anillo, cruza el firewall y llega al servidor del sistema de depósito, arriba.

[LUCÍA|es-AR] Un detalle del corte que contó Martín. El anillo aguanta una falla, no dos. Por eso la alarma importa: sin ella, la segunda falla te agarra desprevenido.

[LUCÍA|es-AR] Y notá cómo habló Martín de la prueba: lo probamos la semana pasada, desenchufé un tramo, la red siguió andando. Tres verbos en pasado y queda demostrado.

[LUCÍA|es-AR] Cuando presentes, hacé lo mismo. Una prueba concreta convence más que la frase este diseño es redundante.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca a vos. Ocho frases para presentar un diagrama. Primero despacio, después a velocidad normal. Imaginá que tenés el cursor en la mano.

[LUCÍA|es-AR] Frase uno. Confirmar que se ve.

[LUCÍA|es-AR] [LENTO] ¿Se ve bien mi pantalla o agrando un poco?

[PAUSA 5s]

[LUCÍA|es-AR] ¿Se ve bien mi pantalla o agrando un poco?

[PAUSA 5s]

[LUCÍA|es-AR] Frase dos. El panorama.

[LUCÍA|es-AR] [LENTO] Arriba está la oficina y abajo, la red de campo.

[PAUSA 5s]

[LUCÍA|es-AR] Arriba está la oficina y abajo, la red de campo.

[PAUSA 5s]

[LUCÍA|es-AR] Frase tres. La topología.

[LUCÍA|es-AR] [LENTO] Los cuatro switches están unidos en anillo.

[PAUSA 5s]

[LUCÍA|es-AR] Los cuatro switches están unidos en anillo.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cuatro. Señalar.

[LUCÍA|es-AR] [LENTO] Acá, donde tengo el cursor, está el firewall.

[PAUSA 5s]

[LUCÍA|es-AR] Acá, donde tengo el cursor, está el firewall.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cinco. La línea.

[LUCÍA|es-AR] [LENTO] La línea punteada es el enlace de respaldo.

[PAUSA 5s]

[LUCÍA|es-AR] La línea punteada es el enlace de respaldo.

[PAUSA 5s]

[LUCÍA|es-AR] Frase seis. Lo que cuelga.

[LUCÍA|es-AR] [LENTO] Las cámaras cuelgan del switch de arriba a la derecha.

[PAUSA 6s]

[LUCÍA|es-AR] Las cámaras cuelgan del switch de arriba a la derecha.

[PAUSA 6s]

[LUCÍA|es-AR] Frase siete. El recorrido.

[LUCÍA|es-AR] [LENTO] El dato sale del PLC, pasa por el firewall y llega al servidor.

[PAUSA 6s]

[LUCÍA|es-AR] El dato sale del PLC, pasa por el firewall y llega al servidor.

[PAUSA 6s]

[LUCÍA|es-AR] Frase ocho, la última. Cambiar de zona.

[LUCÍA|es-AR] [LENTO] Ahora vamos a la parte de abajo del diagrama.

[PAUSA 5s]

[LUCÍA|es-AR] Ahora vamos a la parte de abajo del diagrama.

[PAUSA 5s]

[LUCÍA|es-AR] Muy bien. Con las frases dos, cuatro y siete ya podés presentar casi cualquier diagrama de red.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Antes de los desafíos, un ejercicio para tu casa. Abrí cualquier diagrama de tu trabajo y describilo en voz alta durante un minuto, como si nadie lo estuviera viendo.

[LUCÍA|es-AR] Si quien te escucha puede dibujarlo sin mirar, lo describiste bien. Si no puede, casi siempre faltó decir dónde estaba cada cosa.

[LUCÍA|es-AR] Empezá con estas palabras: arriba, en el centro, abajo. Después sumá de qué cuelga cada equipo y por dónde pasa el dato.

[LUCÍA|es-AR] Tres desafíos. Imaginá que estás compartiendo pantalla. Respondé en voz alta en la pausa.

[LUCÍA|es-AR] Desafío uno. El firewall está en el medio del diagrama. Decilo de otra forma.

[PAUSA 6s]

[LUCÍA|es-AR] El firewall está en el centro del diagrama.

[LUCÍA|es-AR] Desafío dos. Describí una topología en la que todos los equipos van a un switch central.

[PAUSA 7s]

[LUCÍA|es-AR] Es una topología en estrella: todos los equipos cuelgan del switch central.

[LUCÍA|es-AR] Desafío tres. Alguien no ve bien el diagrama. Ofrecé una solución con una pregunta.

[PAUSA 6s]

[LUCÍA|es-AR] ¿Querés que lo agrande un poco?

[DIEGO|es-ES] En España preguntaríamos: ¿quieres que lo amplíe un poco?

[LUCÍA|es-AR] Resumen de hoy. Panorama, zona y detalle. Arriba, abajo, izquierda, derecha y centro. Estrella, anillo, bus, árbol y malla. Y para el recorrido: sale, pasa y llega.

[LUCÍA|es-AR] Y no te preocupes si al principio te trabás con las posiciones. Decí primero la zona con una palabra, hacé una pausa corta y recién después nombrá el equipo.

[LUCÍA|es-AR] La pausa ayuda a quien escucha a buscar el recuadro en la pantalla, y a vos te da tiempo para armar la frase siguiente. Hablar despacio también es presentar bien.

[LUCÍA|es-AR] En la próxima clase bajamos al piso de la fábrica: planta, línea de producción, PLC, SCADA, HMI y parada programada. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau, te espero en la planta!

[DIEGO|es-ES] ¡Hasta luego!
