# Aula 094 — Modelo Purdue y microsegmentación

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! ¿Cómo andás? Clase noventa y cuatro. La vez pasada perseguimos una falla en un puerto. Hoy damos un paso atrás y miramos la arquitectura completa.

[LUCÍA|es-AR] El tema es el modelo Purdue, la DMZ industrial y la microsegmentación. Es el vocabulario que vas a usar para explicar por qué las cosas están separadas.

[LUCÍA|es-AR] Son tres objetivos. Primero, nombrar los niveles de cero a cinco y dar un ejemplo de cada uno. Segundo, explicar para qué sirve la DMZ industrial. Y tercero, contarle todo esto a alguien que no es de redes.

[LUCÍA|es-AR] La idea del modelo es simple. Ordena los sistemas de una empresa en niveles, desde la máquina física hasta la red corporativa. Cada nivel tiene su función.

[LUCÍA|es-AR] Los números suben a medida que nos alejamos de la máquina. Abajo está el proceso. Arriba está el negocio.

[NARRADOR|pt-BR] Uma expressão para guardar, com o sentido de "à medida que". Em espanhol ela leva só a preposição, sem o artigo que existe no "à" do português. Lucía a repete agora.

[LUCÍA|es-AR] [LENTO] A medida que subimos, nos alejamos de la máquina.

[LUCÍA|es-AR] Una aclaración antes de empezar. El modelo es una referencia, no una ley. Cada planta lo adapta, pero casi todos lo usan como idioma común.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Vamos nivel por nivel, de abajo hacia arriba. Nivel cero: el proceso físico. Ahí están los sensores y los actuadores: un sensor de temperatura, una válvula, un motor.

[LUCÍA|es-AR] [LENTO] En el nivel cero están los sensores y los actuadores.

[LUCÍA|es-AR] Nivel uno: el control básico. Son los PLC y las remotas. Leen los sensores, deciden y mandan órdenes a los actuadores.

[DIEGO|es-ES] En España, a los PLC los llamamos muy a menudo autómatas. Decimos: el autómata gobierna la válvula. Vosotros soléis decir que la controla.

[LUCÍA|es-AR] Exacto. Nivel dos: la supervisión. Acá están las pantallas de operación, las HMI y el sistema SCADA. El operador ve el proceso y le da órdenes.

[LUCÍA|es-AR] Nivel tres: las operaciones de la planta. El historiador, el sistema de ejecución de manufactura, que llamamos MES, y los servidores que coordinan toda la producción.

[NARRADOR|pt-BR] Uma nota de vocabulário. No nome desse sistema aparece a palavra que lembra "manufatura". O sentido é o mesmo do português: fabricação industrial.

[LUCÍA|es-AR] Después viene la DMZ industrial, que muchos llaman nivel tres punto cinco. Es la zona de intercambio entre la planta y la empresa.

[LUCÍA|es-AR] Nivel cuatro: los sistemas de negocio del sitio. El ERP, el correo, las computadoras de la oficina.

[LUCÍA|es-AR] Nivel cinco: la red corporativa. Los servicios centrales de toda la empresa y la salida a internet. Muchas veces los niveles cuatro y cinco se mencionan juntos, como TI.

[LUCÍA|es-AR] Ahora, los verbos para hablar de niveles. Un equipo está en un nivel, pertenece a un nivel o vive en un nivel. Esto último es informal y muy usado.

[LUCÍA|es-AR] [LENTO] El historiador vive en el nivel tres.

[LUCÍA|es-AR] Y para hablar del tráfico: sube, baja, cruza o se queda. El dato sube desde el PLC hasta el historiador.

[LUCÍA|es-AR] La regla de fondo es que el tráfico pasa nivel por nivel y que nada salta directo desde la oficina hasta un PLC.

[LUCÍA|es-AR] Ahora la DMZ. La sigla viene de zona desmilitarizada. En la industria, ahí ponemos servidores intermedios: la réplica del historiador, el servidor de actualizaciones, el servidor de salto para accesos remotos.

[LUCÍA|es-AR] La idea clave es que ninguna conexión atraviesa la DMZ de punta a punta. La planta entrega los datos ahí, y la oficina los busca ahí.

[LUCÍA|es-AR] Pasemos a la microsegmentación. Segmentar es dividir la red en partes grandes, por ejemplo con VLAN por área. Microsegmentar es dividir mucho más fino.

[LUCÍA|es-AR] En la microsegmentación, cada equipo o grupo pequeño puede hablar solo con lo que necesita. El PLC de la envasadora habla con su pantalla y con el historiador, y con nadie más.

[LUCÍA|es-AR] Para hablar de eso usamos dos expresiones. El mínimo privilegio: dar solo el acceso necesario. Y el tráfico lateral o este oeste: el que va entre equipos del mismo nivel.

[LUCÍA|es-AR] [LENTO] Cada equipo habla solo con lo que necesita.

[DIEGO|es-ES] Una cosa sobre el vocabulario. Nosotros también decimos segmentación y microsegmentación. Y para los accesos remotos hablamos de equipo de salto o servidor de salto.

[LUCÍA|es-AR] Ahora juntemos todo en un recorrido. Imaginá un dato de temperatura en una línea de producción. Seguilo desde abajo.

[LUCÍA|es-AR] El sensor mide la temperatura en el nivel cero. El PLC la lee en el nivel uno y decide si abre o cierra una válvula.

[LUCÍA|es-AR] La pantalla del nivel dos se la muestra al operador. Y el historiador, en el nivel tres, la guarda con la fecha y la hora.

[LUCÍA|es-AR] Después, una copia pasa a la DMZ. Y desde ahí, alguien de calidad la consulta en un informe, en el nivel cuatro.

[LUCÍA|es-AR] Fijate en lo que no pasa: la persona de calidad nunca habla con el PLC. Recibe el dato, pero no llega a la máquina.

[LUCÍA|es-AR] [LENTO] El dato sube, pero el usuario no baja.

[LUCÍA|es-AR] Esa frase resume muy bien el modelo. Y hay otra diferencia que conviene decir en voz alta: las prioridades cambian según el nivel.

[LUCÍA|es-AR] Abajo, lo primero es la seguridad de las personas y que el proceso no se detenga. Arriba, pesa mucho la confidencialidad de la información.

[LUCÍA|es-AR] Por eso un parche que en la oficina se instala hoy mismo, en la planta puede esperar a la próxima parada programada.

[LUCÍA|es-AR] Para justificar esa espera podés decir: mientras no lo podamos actualizar, lo aislamos y lo vigilamos.

[DIEGO|es-ES] En España a eso lo solemos llamar medidas compensatorias. Si no puedo parchear un equipo, le pongo una barrera alrededor.

[LUCÍA|es-AR] Acá decimos igual, medidas compensatorias. Es una expresión de normas y auditorías, y sirve en los dos países.

[LUCÍA|es-AR] Un último aviso. Vas a ver que algunos colegas dicen capa en lugar de nivel. Se entiende, pero en el modelo Purdue lo normal es hablar de niveles.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. La jefa de la planta pidió una explicación sobre por qué no puede abrir las pantallas desde su casa. Martín prepara la respuesta y me pide que haga de jefa.

[MARTÍN|es-AR] Lucía, mañana tengo que explicarle la arquitectura a la jefa de planta. ¿Me ayudás a ensayar?

[LUCÍA|es-AR] Dale. Hago de ella. A ver, Martín: ¿por qué no puedo ver la pantalla de la envasadora desde mi casa?

[MARTÍN|es-AR] Porque la red de planta está separada en niveles, según el modelo Purdue.

[LUCÍA|es-AR] Pará. Yo no sé qué es el modelo Purdue. Explicámelo como si fuera un edificio.

[MARTÍN|es-AR] A ver. En la planta baja están las máquinas. En el primer piso, los controladores. Más arriba, las pantallas, y mucho más arriba, la oficina.

[LUCÍA|es-AR] Mejor. ¿Y entre la oficina y las máquinas no hay escalera?

[MARTÍN|es-AR] Hay, pero con una recepción en el medio. Esa recepción es la DMZ. Nadie sube ni baja sin pasar por ahí.

[LUCÍA|es-AR] ¿Y si mañana tengo una urgencia?

[MARTÍN|es-AR] Puede entrar por el acceso remoto, que llega a la DMZ, pide tu usuario y un segundo factor, y deja registro de lo que hacés.

[LUCÍA|es-AR] Muy bien, pero le dijiste puede y hacés en la misma frase. Elegí: vos o usted.

[MARTÍN|es-AR] Uh, tenés razón. Con ella hay confianza, así que de vos. Podés entrar por el acceso remoto.

[LUCÍA|es-AR] Otra pregunta de jefa: ¿y todo esto no nos hace más lentos?

[MARTÍN|es-AR] El proceso no, porque las máquinas y las pantallas hablan entre ellas abajo. Lo que lleva un paso más es entrar desde afuera.

[LUCÍA|es-AR] ¿Y si la oficina se queda sin internet?

[MARTÍN|es-AR] La línea sigue produciendo. La planta no depende de la oficina para funcionar.

[LUCÍA|es-AR] Perfecto. Ahí se conectó Diego. Diego, escuchaste el final, ¿no?

[DIEGO|es-ES] Sí. Me gusta lo del edificio. Yo añadiría una idea: dentro de cada piso, las puertas también están cerradas.

[MARTÍN|es-AR] ¿La microsegmentación?

[DIEGO|es-ES] Eso es. Si alguien se cuela en una habitación, no puede pasearse por todo el piso.

[MARTÍN|es-AR] Me la anoto. Aunque entre en un equipo, no llega a los demás.

[LUCÍA|es-AR] Y cerrá con el motivo de negocio: no lo hacemos por capricho, lo hacemos para que la línea no se pare.

[MARTÍN|es-AR] Buenísimo. Eso le va a llegar.

[LUCÍA|es-AR] Miremos cuatro cosas del diálogo. La primera: pará. En Argentina se usa para frenar a alguien con confianza. Es como decir un momento.

[LUCÍA|es-AR] La segunda: como si fuera un edificio. Después de como si va el imperfecto del subjuntivo, como viste en la clase sesenta y cinco.

[LUCÍA|es-AR] La tercera: aunque entre en un equipo, no llega a los demás. Con aunque y subjuntivo hablamos de algo posible, sin afirmar que pasó.

[LUCÍA|es-AR] Y la cuarta: el trato. Martín mezcló usted y vos. Con una jefa, elegí uno y mantenelo. En muchas empresas argentinas el voseo con la jefa es normal.

[NARRADOR|pt-BR] Uma nota. A palavra que significa "capricho" é a mesma nas duas línguas, e o sentido aqui também: uma decisão sem motivo, só por vontade.

[LUCÍA|es-AR] Escuchá otra vez la comparación del edificio, porque es un recurso que podés usar en tu próxima reunión.

[MARTÍN|es-AR] A ver. En la planta baja están las máquinas. En el primer piso, los controladores. Más arriba, las pantallas, y mucho más arriba, la oficina.

[LUCÍA|es-AR] Mejor. ¿Y entre la oficina y las máquinas no hay escalera?

[MARTÍN|es-AR] Hay, pero con una recepción en el medio. Esa recepción es la DMZ. Nadie sube ni baja sin pasar por ahí.

[LUCÍA|es-AR] Y un consejo para tu propia explicación: empezá por la máquina, que es lo que la jefa conoce, y recién después subí hasta la oficina.

[LUCÍA|es-AR] Si empezás por las siglas, perdés a la persona en el primer minuto. Primero la imagen, después el nombre técnico, y al final el motivo.

[LUCÍA|es-AR] Fijate también que Martín no dijo está prohibido. Explicó por dónde se entra y qué se pide. Con un camino claro, la separación se acepta mucho mejor.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca a vos. Ocho frases para explicar la arquitectura. Primero despacio, después a velocidad normal.

[LUCÍA|es-AR] Frase uno. La idea del modelo.

[LUCÍA|es-AR] [LENTO] El modelo ordena los sistemas en niveles.

[PAUSA 5s]

[LUCÍA|es-AR] El modelo ordena los sistemas en niveles.

[PAUSA 5s]

[LUCÍA|es-AR] Frase dos. Los niveles de abajo.

[LUCÍA|es-AR] [LENTO] En el nivel cero están los sensores y en el uno, los PLC.

[PAUSA 6s]

[LUCÍA|es-AR] En el nivel cero están los sensores y en el uno, los PLC.

[PAUSA 6s]

[LUCÍA|es-AR] Frase tres. Supervisión y operaciones.

[LUCÍA|es-AR] [LENTO] Las pantallas están en el nivel dos y el historiador, en el tres.

[PAUSA 6s]

[LUCÍA|es-AR] Las pantallas están en el nivel dos y el historiador, en el tres.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cuatro. La DMZ.

[LUCÍA|es-AR] [LENTO] La DMZ separa la planta de la oficina.

[PAUSA 5s]

[LUCÍA|es-AR] La DMZ separa la planta de la oficina.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cinco. La regla de fondo.

[LUCÍA|es-AR] [LENTO] Nada pasa directo desde la oficina hasta un PLC.

[PAUSA 5s]

[LUCÍA|es-AR] Nada pasa directo desde la oficina hasta un PLC.

[PAUSA 5s]

[LUCÍA|es-AR] Frase seis. La microsegmentación.

[LUCÍA|es-AR] [LENTO] Cada equipo habla solo con lo que necesita.

[PAUSA 5s]

[LUCÍA|es-AR] Cada equipo habla solo con lo que necesita.

[PAUSA 5s]

[LUCÍA|es-AR] Frase siete. Con aunque.

[LUCÍA|es-AR] [LENTO] Aunque alguien entre en un equipo, no llega a los demás.

[PAUSA 6s]

[LUCÍA|es-AR] Aunque alguien entre en un equipo, no llega a los demás.

[PAUSA 6s]

[LUCÍA|es-AR] Frase ocho, la última. El motivo de negocio.

[LUCÍA|es-AR] [LENTO] Lo separamos para que la línea no se pare.

[PAUSA 5s]

[LUCÍA|es-AR] Lo separamos para que la línea no se pare.

[PAUSA 5s]

[LUCÍA|es-AR] Muy bien. La frase ocho es la que más convence a alguien de negocio. Dejala para el final de tu explicación.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos. Respondé en voz alta en la pausa y compará después.

[LUCÍA|es-AR] Desafío uno. Te preguntan en qué nivel está el sistema SCADA. Respondé con una frase completa.

[PAUSA 7s]

[LUCÍA|es-AR] El sistema SCADA está en el nivel dos.

[LUCÍA|es-AR] Desafío dos. Explicá en una frase para qué sirve la DMZ industrial.

[PAUSA 7s]

[LUCÍA|es-AR] Sirve para intercambiar datos sin que la oficina entre directo a la planta.

[LUCÍA|es-AR] Desafío tres. Un gerente dice que tanta separación molesta. Contestale con el motivo de negocio.

[PAUSA 7s]

[LUCÍA|es-AR] Entiendo, pero lo hacemos para que la línea no se pare.

[DIEGO|es-ES] En España también podríais decir: lo entiendo, pero así evitamos que se os pare la línea.

[LUCÍA|es-AR] Resumen de hoy. Sensores en el cero, PLC en el uno, supervisión en el dos, operaciones en el tres, la DMZ en el medio, y los sistemas de negocio en el cuatro y el cinco.

[LUCÍA|es-AR] La microsegmentación cierra las puertas dentro de cada piso. Con la imagen del edificio, lo entiende cualquiera.

[LUCÍA|es-AR] En la próxima clase compartimos pantalla y describimos diagramas y topologías en voz alta. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau! Deseame suerte con la jefa.

[DIEGO|es-ES] ¡Suerte, y hasta luego!
