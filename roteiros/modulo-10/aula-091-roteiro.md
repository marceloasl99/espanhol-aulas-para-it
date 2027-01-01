# Aula 091 — Fundamentos de redes en español

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! ¿Cómo andás? Esta es la clase noventa y uno, y con ella empieza la fase tres del curso. Desde hoy, el español deja de ser el tema y pasa a ser la herramienta. Vamos a hablar de tu trabajo.

[LUCÍA|es-AR] Las clases de esta fase son casi todas en español. Cuando haga falta, el narrador va a aparecer con una nota corta de vocabulario.

[NARRADOR|pt-BR] É isso mesmo. Daqui para a frente eu apareço pouco, só para avisar de uma palavra traiçoeira. Se você perder alguma coisa, volte quinze segundos e escute de novo.

[LUCÍA|es-AR] El tema de hoy son los fundamentos de redes: direcciones IP, subredes, ruteo, switches, VLAN y fibra óptica. Vos ya sabés todo esto. Lo que vamos a practicar es cómo decirlo con naturalidad.

[LUCÍA|es-AR] Son tres objetivos. Primero, leer una dirección IP en voz alta sin dudar. Segundo, usar los verbos correctos para los equipos. Y tercero, no caer en el portuñol técnico, que es muy fácil cuando las palabras se parecen tanto.

[LUCÍA|es-AR] Empecemos por la palabra más importante: red. Una red, dos redes. Es femenina y es corta. La red de la planta, la red de la oficina, la red industrial.

[NARRADOR|pt-BR] Primeiro alerta. Em espanhol, a palavra "rede" perde o "e" do final. E para "endereço" o espanhol usa outra palavra, que não se parece em nada com a nossa.

[LUCÍA|es-AR] Exacto. Decimos dirección. La dirección IP del servidor. Y al lado de la dirección va la máscara: la máscara de subred. Subred, todo junto, en una sola palabra.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Ahora, cómo se lee una dirección IP. Leemos cada número completo y decimos "punto" entre uno y otro. Escuchá.

[LUCÍA|es-AR] [LENTO] Ciento noventa y dos, punto, ciento sesenta y ocho, punto, diez, punto, uno.

[LUCÍA|es-AR] La máscara se puede decir de dos maneras. La forma larga es: doscientos cincuenta y cinco, punto, doscientos cincuenta y cinco, punto, doscientos cincuenta y cinco, punto, cero.

[LUCÍA|es-AR] Y la forma corta, que es la que usamos todos los días, es: barra veinticuatro.

[LUCÍA|es-AR] Entonces, una frase completa de trabajo sería así: el servidor tiene la dirección diez, punto, veinte, punto, treinta, punto, cinco, barra veinticuatro.

[LUCÍA|es-AR] Una dirección puede ser fija o dinámica. Si es fija, la configuramos a mano. Si es dinámica, se la asigna el servidor DHCP.

[LUCÍA|es-AR] La salida de la subred se llama puerta de enlace. En el día a día, en Argentina, muchas veces decimos directamente gateway, en inglés. Las dos formas están bien. En un documento formal, mejor puerta de enlace.

[NARRADOR|pt-BR] Cuidado com um par que confunde o brasileiro. A porta da sala e a porta de rede são duas palavras diferentes em espanhol. Uma é feminina, a outra é masculina.

[LUCÍA|es-AR] La puerta es la de la oficina: abro la puerta. El puerto es el de la red: el puerto ochenta, el puerto cuatrocientos cuarenta y tres, el puerto del switch.

[LUCÍA|es-AR] Entonces, para no confundirte: puerta de enlace, con a. Puerto de red, con o. Decimos: hay que abrir el puerto en el firewall.

[LUCÍA|es-AR] Seguimos con el ruteo. En Argentina decimos rutear, ruteo y tabla de ruteo. El equipo es el router.

[DIEGO|es-ES] En España solemos decir enrutar, enrutamiento y tabla de enrutamiento. Al equipo lo llamamos router, igual que vosotros, aunque en los manuales vas a ver también enrutador.

[LUCÍA|es-AR] Algunas frases útiles. El paquete no llega porque falta una ruta. Hay que agregar una ruta estática. La ruta por defecto apunta al firewall.

[DIEGO|es-ES] Nosotros diríamos: hay que añadir una ruta estática. Agregar y añadir significan lo mismo, pero cada país tiene su preferido.

[LUCÍA|es-AR] Ahora el switch. Lo decimos en inglés, y el plural es los switches. En algunos manuales vas a leer conmutador, pero hablando casi nadie lo dice.

[LUCÍA|es-AR] Cada conexión del switch es un puerto. En Argentina, hablando, también le decimos boca. Un switch de veinticuatro bocas es un switch de veinticuatro puertos.

[LUCÍA|es-AR] Un puerto puede estar en modo acceso o en modo troncal. El puerto de acceso lleva una sola VLAN. El puerto troncal lleva varias VLAN, etiquetadas.

[LUCÍA|es-AR] Con las VLAN separamos el tráfico. Por ejemplo: la VLAN diez para la oficina, la VLAN veinte para los PLC y la VLAN treinta para las cámaras.

[LUCÍA|es-AR] Pasemos a los verbos. Un equipo se conecta y se desconecta. Un cable se enchufa y se desenchufa. Y cuando algo deja de funcionar, decimos que se cayó. Se cayó el enlace. Se cayó la red.

[LUCÍA|es-AR] Cuando vuelve, decimos que levantó. El enlace ya levantó. Y si un equipo queda trabado y no responde, decimos que se colgó. Se colgó el switch, hay que reiniciarlo.

[NARRADOR|pt-BR] Outro falso amigo perigoso. Para ligar um equipamento, não use o verbo parecido com o nosso. Em espanhol, ele significa outra coisa. Na Espanha, por exemplo, quer dizer paquerar.

[LUCÍA|es-AR] Para los equipos usamos prender y apagar. Prendé el switch. Apagá el servidor. El router no prende.

[DIEGO|es-ES] Nosotros decimos encender. Enciende el switch. El router no se enciende. Y otra diferencia clásica: lo que Lucía llama computadora, para mí es un ordenador.

[LUCÍA|es-AR] Llegamos a los cables. Hay fibra óptica monomodo, para distancias largas, y fibra multimodo, para distancias cortas. El cable de cobre es el par trenzado, el típico cable de red con conector RJ cuarenta y cinco.

[LUCÍA|es-AR] El cable corto que va del switch a la patchera se llama patch cord. Y los equipos van en un rack, dentro de la sala de servidores.

[DIEGO|es-ES] En España, a ese cable corto le decimos latiguillo. A la patchera la llamamos panel de parcheo. Y a la sala de servidores, muchas veces, el CPD: centro de proceso de datos.

[LUCÍA|es-AR] Dos términos más para cerrar: el enlace y el ancho de banda. Por ejemplo: el enlace entre la planta y la oficina es de un giga, pero el ancho de banda no alcanza.

[NARRADOR|pt-BR] O primeiro termo é o link, a conexão entre dois pontos. O segundo é a largura de banda. Lembra da aula vinte e oito? A palavra deles que parece "largo" quer dizer "comprido". Por isso a largura usa outra palavra.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Martín y yo estamos cerrando el diseño de red de una línea de producción nueva. Después se suma Diego, desde Madrid. Prestá atención al vocabulario de hoy y a cómo cambia el español cuando habla Diego.

[LUCÍA|es-AR] Martín, ¿tenés un minuto? Quiero cerrar el diseño de red de la línea tres antes de la reunión con Madrid.

[MARTÍN|es-AR] Sí, dale. Contame.

[LUCÍA|es-AR] La idea es poner dos switches nuevos en el tablero de la línea y conectarlos por fibra a la sala de servidores.

[MARTÍN|es-AR] ¿Fibra monomodo o multimodo?

[LUCÍA|es-AR] Multimodo. Son ochenta metros, no hace falta más.

[MARTÍN|es-AR] Perfecto. ¿Y cómo separamos el tráfico? No quiero que los PLC queden en la misma red que las computadoras de la oficina.

[LUCÍA|es-AR] Para eso armé tres VLAN. La veinte para los PLC, la treinta para las pantallas de operación y la cuarenta para las cámaras.

[MARTÍN|es-AR] ¿Y el direccionamiento?

[LUCÍA|es-AR] Una subred por VLAN. Para los PLC, la diez, punto, veinte, punto, veinte, punto, cero, barra veinticuatro. La puerta de enlace es la punto uno.

[MARTÍN|es-AR] ¿Quién rutea entre las VLAN? ¿El switch o el firewall?

[LUCÍA|es-AR] El firewall. Así todo el tráfico entre la planta y la oficina pasa por ahí y lo podemos controlar.

[MARTÍN|es-AR] Me parece bien. Una cosa: en el tablero solo tengo dos bocas libres en la patchera.

[LUCÍA|es-AR] Entonces hay que agregar una patchera nueva. Lo anoto.

[MARTÍN|es-AR] Ahí se conectó Diego.

[LUCÍA|es-AR] Hola, Diego. ¿Nos escuchás bien?

[DIEGO|es-ES] Hola a los dos. Sí, os oigo perfectamente. ¿Cómo va ese diseño?

[LUCÍA|es-AR] Casi listo. Dos switches, fibra multimodo hasta la sala de servidores y tres VLAN ruteadas por el firewall.

[DIEGO|es-ES] Me gusta. En la planta de Valencia hicimos algo muy parecido. Solo una pregunta: ¿los enlaces de fibra son redundantes?

[MARTÍN|es-AR] Todavía no. Hay un solo enlace por switch.

[DIEGO|es-ES] Yo añadiría un segundo enlace. Si se cae una fibra, se os para la línea entera.

[LUCÍA|es-AR] Tenés razón. Agregamos un segundo enlace por otro camino.

[DIEGO|es-ES] Perfecto. Pues enviadme el esquema cuando lo tengáis y lo reviso mañana a primera hora.

[LUCÍA|es-AR] Dale, te lo mando hoy a la tarde.

[LUCÍA|es-AR] Repasemos cuatro cosas del diálogo. La primera: el verbo armar. Yo dije "armé tres VLAN". Armar es preparar o configurar algo. Armamos una red, armamos un rack, armamos una reunión.

[LUCÍA|es-AR] La segunda: Martín dijo "no quiero que los PLC queden en la misma red". Después de "no quiero que" va el subjuntivo, como viste en la clase sesenta y dos.

[LUCÍA|es-AR] La tercera: la palabra dale. Martín la usó para decir "sí, adelante", y yo la usé al final para decir "de acuerdo". Es la palabra más útil de la Argentina.

[LUCÍA|es-AR] Y la cuarta: el español de Diego. Él usó el vosotros. Dijo "os oigo", "enviadme el esquema" y "cuando lo tengáis". Nosotros usamos ustedes y decimos: los escucho, envíenme el esquema, cuando lo tengan.

[NARRADOR|pt-BR] Uma nota sobre os dois painéis. O painel elétrico da linha tem um nome, o mesmo da aula cinquenta e um. O painel onde chegam os cabos de rede tem outro.

[LUCÍA|es-AR] Eso es: el tablero es el eléctrico, y la patchera es la de los cables de red. Ahora escuchá una vez más la parte final, con Diego.

[LUCÍA|es-AR] Hola, Diego. ¿Nos escuchás bien?

[DIEGO|es-ES] Hola a los dos. Sí, os oigo perfectamente. ¿Cómo va ese diseño?

[LUCÍA|es-AR] Casi listo. Dos switches, fibra multimodo hasta la sala de servidores y tres VLAN ruteadas por el firewall.

[DIEGO|es-ES] Me gusta. En la planta de Valencia hicimos algo muy parecido. Solo una pregunta: ¿los enlaces de fibra son redundantes?

[MARTÍN|es-AR] Todavía no. Hay un solo enlace por switch.

[DIEGO|es-ES] Yo añadiría un segundo enlace. Si se cae una fibra, se os para la línea entera.

[LUCÍA|es-AR] Tenés razón. Agregamos un segundo enlace por otro camino.

[DIEGO|es-ES] Perfecto. Pues enviadme el esquema cuando lo tengáis y lo reviso mañana a primera hora.

[LUCÍA|es-AR] Dale, te lo mando hoy a la tarde.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Ahora te toca a vos. Son ocho frases de trabajo. Primero la digo despacio y repetís en la pausa. Después la digo a velocidad normal y repetís otra vez. Tratá de copiar el ritmo, no solo las palabras.

[LUCÍA|es-AR] Frase uno. Una dirección IP.

[LUCÍA|es-AR] [LENTO] La dirección del servidor es diez, punto, veinte, punto, treinta, punto, cinco.

[PAUSA 7s]

[LUCÍA|es-AR] La dirección del servidor es diez, punto, veinte, punto, treinta, punto, cinco.

[PAUSA 7s]

[LUCÍA|es-AR] Frase dos. Máscara y puerta de enlace.

[LUCÍA|es-AR] [LENTO] La máscara es barra veinticuatro y la puerta de enlace es la punto uno.

[PAUSA 7s]

[LUCÍA|es-AR] La máscara es barra veinticuatro y la puerta de enlace es la punto uno.

[PAUSA 7s]

[LUCÍA|es-AR] Frase tres. Ruteo.

[LUCÍA|es-AR] [LENTO] Hay que agregar una ruta estática en el router.

[PAUSA 5s]

[LUCÍA|es-AR] Hay que agregar una ruta estática en el router.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cuatro. Puertos y VLAN.

[LUCÍA|es-AR] [LENTO] Este puerto está en modo troncal y lleva tres VLAN.

[PAUSA 6s]

[LUCÍA|es-AR] Este puerto está en modo troncal y lleva tres VLAN.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cinco. Una caída.

[LUCÍA|es-AR] [LENTO] Se cayó el enlace de fibra entre la planta y la oficina.

[PAUSA 6s]

[LUCÍA|es-AR] Se cayó el enlace de fibra entre la planta y la oficina.

[PAUSA 6s]

[LUCÍA|es-AR] Frase seis. Un equipo que no arranca.

[LUCÍA|es-AR] [LENTO] El switch no prende. Creo que se quemó la fuente.

[PAUSA 6s]

[LUCÍA|es-AR] El switch no prende. Creo que se quemó la fuente.

[PAUSA 6s]

[LUCÍA|es-AR] Frase siete. Con subjuntivo.

[LUCÍA|es-AR] [LENTO] No quiero que los PLC queden en la misma red que la oficina.

[PAUSA 7s]

[LUCÍA|es-AR] No quiero que los PLC queden en la misma red que la oficina.

[PAUSA 7s]

[LUCÍA|es-AR] Frase ocho, la última. Un pedido a un colega.

[LUCÍA|es-AR] [LENTO] ¿Me mandás el esquema de red hoy a la tarde?

[PAUSA 5s]

[LUCÍA|es-AR] ¿Me mandás el esquema de red hoy a la tarde?

[PAUSA 5s]

[LUCÍA|es-AR] Muy bien. Si alguna frase te costó, volvé quince segundos y repetila. Las direcciones IP, sobre todo, salen solas después de decirlas varias veces.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos para terminar. Yo te planteo una situación, vos respondés en voz alta en la pausa, y después escuchás una respuesta posible.

[LUCÍA|es-AR] Desafío uno. Un técnico te pregunta en qué puerto escucha el servidor web seguro. Respondé con una frase completa.

[PAUSA 7s]

[LUCÍA|es-AR] El servidor escucha en el puerto cuatrocientos cuarenta y tres.

[LUCÍA|es-AR] Desafío dos. Estás en la planta y se cortó la comunicación por fibra con la oficina. Avisale a tu jefe en una frase.

[PAUSA 7s]

[LUCÍA|es-AR] Se cayó el enlace de fibra con la oficina.

[LUCÍA|es-AR] Desafío tres. El switch está apagado. Pedile a Martín, de manera informal, que lo prenda.

[PAUSA 6s]

[LUCÍA|es-AR] Martín, prendé el switch, por favor.

[DIEGO|es-ES] Y en España, a un compañero, le diríamos: enciende el switch, por favor.

[LUCÍA|es-AR] Resumen de hoy. Decimos la red, la dirección IP y la máscara de subred. La puerta es de enlace y el puerto es de red. Los equipos se prenden y se apagan, los enlaces se caen y levantan.

[LUCÍA|es-AR] En la próxima clase seguimos con los firewalls en la frontera entre la red de oficina y la red de planta: reglas, políticas y cómo pedir que te abran un puerto. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau, hasta la próxima!

[DIEGO|es-ES] ¡Hasta luego!
