# Aula 099 — Alta disponibilidad, redundancia y plantas remotas

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! ¿Cómo andás? Clase noventa y nueve. La vez pasada protegimos un equipo viejo. Hoy aceptamos algo: tarde o temprano, algo se va a romper.

[LUCÍA|es-AR] El tema es cómo seguir funcionando igual. Alta disponibilidad, redundancia y cómo conectar una planta que está lejos de todo.

[LUCÍA|es-AR] Son tres objetivos. Primero, explicar qué es un punto único de falla. Segundo, describir cómo un equipo reemplaza a otro. Y tercero, hablar de enlaces hacia plantas remotas.

[LUCÍA|es-AR] La idea central cabe en una frase. Si una sola cosa puede parar todo, ahí tenés un punto único de falla.

[LUCÍA|es-AR] [LENTO] Si se rompe esto, se para todo.

[LUCÍA|es-AR] Buscar ese tipo de cosas es el primer paso. Puede ser un switch, un cable, una fuente, un servidor o hasta una sola persona que sabe cómo funciona.

[NARRADOR|pt-BR] Uma nota. Na Argentina, a palavra para "falha" é feminina, como em português, e se escreve com duplo L. Por isso, no meio dela você ouve o som do nosso "ch" de "chuva".

[LUCÍA|es-AR] Fijate en la palabra disponibilidad. Se suele medir en porcentaje. Vas a escuchar, por ejemplo, noventa y nueve coma nueve por ciento.

[LUCÍA|es-AR] En Argentina y en España, la coma suele separar los decimales. Suena a detalle, pero en un contrato un punto o una coma cambian mucho.

[LUCÍA|es-AR] Ese número parece altísimo. Sin embargo, permite casi nueve horas de caída por año. Conviene traducirlo a horas cuando hablás con la gente de producción.

[LUCÍA|es-AR] [LENTO] Son casi nueve horas sin servicio por año.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Redundancia es tener de más a propósito. Dos enlaces, dos fuentes, dos servidores. Uno trabaja y el otro está listo, o trabajan los dos.

[LUCÍA|es-AR] Cuando uno trabaja y el otro espera, decimos activo pasivo. Cuando los dos trabajan y se reparten la carga, decimos activo activo.

[LUCÍA|es-AR] El pasaje automático de uno al otro se llama conmutación por error. En la conversación, casi todos decimos failover.

[LUCÍA|es-AR] [LENTO] Si cae el principal, el secundario toma el control.

[DIEGO|es-ES] En España hablamos de un fallo, en masculino, y de un punto único de fallo. Decimos: si hay un fallo, el secundario asume el control.

[LUCÍA|es-AR] Y acá decimos la falla, en femenino. Mismo problema, distinto género. No mezcles el artículo.

[LUCÍA|es-AR] ¿Cómo sabe el secundario que el principal se cayó? Se mandan un mensaje cortito, todo el tiempo. Le decimos latido, o heartbeat.

[LUCÍA|es-AR] Si el secundario deja de escuchar el latido, supone que el otro murió y toma su lugar.

[LUCÍA|es-AR] Ojo con un caso feo. Si se corta solo el cable del latido, los dos pueden creerse principales. A eso lo llaman cerebro dividido.

[LUCÍA|es-AR] En los firewalls, los switches y los servidores se usa esto. También en algunos PLC, que vienen de a pares para procesos muy críticos.

[LUCÍA|es-AR] Para la energía: una fuente redundante, una UPS y un grupo electrógeno. La UPS aguanta unos minutos. El grupo electrógeno aguanta mientras tenga combustible.

[LUCÍA|es-AR] Una redundancia que nadie prueba es una sorpresa. Hay que probar el failover, a propósito, en una ventana de mantenimiento.

[LUCÍA|es-AR] Los anillos que vimos en los diagramas también son redundancia. Si se corta un tramo, el tráfico da la vuelta. Pero recordá: aguantan un corte, no dos.

[LUCÍA|es-AR] Por eso hace falta una alarma. Una redundancia rota que nadie ve es como no tener redundancia.

[LUCÍA|es-AR] [LENTO] Estamos sin respaldo y nadie se dio cuenta.

[LUCÍA|es-AR] También hay redundancia en los caminos físicos. Dos fibras por la misma zanja no sirven de mucho si una máquina rompe la zanja.

[LUCÍA|es-AR] Lo ideal es que cada fibra vaya por un recorrido distinto. Cuesta más obra, así que se decide según lo que esté en juego.

[LUCÍA|es-AR] Ahora, las plantas remotas. Puede ser una estación de bombeo, un depósito o una planta chica en otra provincia.

[LUCÍA|es-AR] Para conectarlas hay varias opciones. Una fibra o un enlace contratado al proveedor, una VPN por internet o un enlace por la red celular.

[LUCÍA|es-AR] La VPN de sitio a sitio arma un túnel cifrado entre dos oficinas o plantas. El enlace celular se usa mucho como respaldo.

[DIEGO|es-ES] Aquí a la red celular la llamamos red móvil. Yo diría: tenéis un enlace móvil de respaldo. Vosotros diríais celular.

[LUCÍA|es-AR] Exacto. Acá, el celular. También vas a oír SD WAN, que elige el mejor camino entre varios enlaces según el tipo de tráfico.

[LUCÍA|es-AR] Lo más importante en una planta remota es la autonomía. El control tiene que seguir allá, aunque se corte la comunicación con la central.

[LUCÍA|es-AR] [LENTO] La planta sigue operando aunque se corte el enlace.

[LUCÍA|es-AR] Para los datos existe el almacenamiento y reenvío: si no hay enlace, se guardan en el sitio y se mandan cuando vuelve.

[LUCÍA|es-AR] Y para hablar de tiempos usamos cuánto podemos estar sin algo. No es lo mismo aguantar diez segundos que aguantar un día entero.

[LUCÍA|es-AR] Esa respuesta la da producción, no la red. Preguntales: ¿cuánto tiempo pueden trabajar sin ver los datos de la planta remota?

[LUCÍA|es-AR] Según lo que contesten, se elige cuánta redundancia pagar. La redundancia cuesta plata y también agrega complejidad.

[LUCÍA|es-AR] Para pedir presupuesto usamos frases como estas. ¿Nos pueden pasar una cotización? ¿Qué tiempo de reparación garantizan? ¿Por dónde entra el cable a la planta?

[LUCÍA|es-AR] El tiempo de reparación figura en el acuerdo de servicio. Dice cuánto puede tardar el proveedor en arreglar una falla.

[DIEGO|es-ES] Nosotros pedimos un presupuesto. En España, pides el presupuesto al proveedor y él te responde con los costes.

[LUCÍA|es-AR] Acá también decimos presupuesto. Cotización se escucha mucho en compras. Las dos palabras te sirven.

[LUCÍA|es-AR] Para cerrar, una explicación completa. Tenemos dos enlaces. El principal es de fibra y el de respaldo es celular. Si cae la fibra, el tráfico cambia solo.

[LUCÍA|es-AR] El de respaldo es más lento, así que por ahí pasa únicamente lo importante: las alarmas y las mediciones. El resto espera a que vuelva la fibra.

[LUCÍA|es-AR] [LENTO] Por el respaldo pasa solo lo importante.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Hay que conectar una estación de bombeo que está a veinte kilómetros de la planta. Martín fue a verla y Diego revisa el diseño.

[LUCÍA|es-AR] Martín, ¿qué encontraste en la estación de bombeo?

[MARTÍN|es-AR] Un tablero con un PLC, tres bombas y un router viejo con un enlace celular. Nada más.

[LUCÍA|es-AR] ¿Y la energía?

[MARTÍN|es-AR] Hay una UPS chica. Ayer se cortó la luz dos horas y la UPS aguantó veinte minutos.

[LUCÍA|es-AR] Entonces durante más de una hora no vimos nada.

[MARTÍN|es-AR] Exacto. Las bombas arrancaron solas cuando volvió la luz, pero nosotros nos enteramos tarde.

[DIEGO|es-ES] Una pregunta. Si se corta el enlace, ¿las bombas siguen funcionando?

[MARTÍN|es-AR] Sí. La lógica está en el PLC de la estación. No depende de la planta para bombear.

[DIEGO|es-ES] Eso está muy bien. Lo que os falta es visibilidad, no control.

[LUCÍA|es-AR] Exacto. Propongo tres cosas: una UPS más grande, un segundo enlace por otro proveedor y almacenamiento de datos en el sitio.

[DIEGO|es-ES] ¿Dos proveedores distintos o dos líneas del mismo?

[LUCÍA|es-AR] Distintos. Si el proveedor se cae, con dos líneas suyas nos quedamos igual sin nada.

[MARTÍN|es-AR] Ojo, que en esa zona las dos antenas están en la misma torre. Lo vi desde el camino.

[LUCÍA|es-AR] Buen dato. Entonces la torre es un punto único de falla.

[DIEGO|es-ES] Podríais pedir un enlace por satélite para el respaldo. ¿Lo habéis mirado?

[LUCÍA|es-AR] Todavía no. El enlace satelital es más caro, pero lo cotizo y comparamos.

[MARTÍN|es-AR] Antes de gastar, le preguntaría a producción cuánto aguantan sin datos.

[MARTÍN|es-AR] Además, el operario va hasta la estación una vez por semana. Si hay datos guardados, no perdemos nada.

[DIEGO|es-ES] ¿Y quién se entera si el equipo principal falla y entra el de respaldo?

[LUCÍA|es-AR] Configuro una alarma en el monitoreo. Si el sitio pasa al enlace de respaldo, nos llega un aviso.

[DIEGO|es-ES] Muy bien. Y apuntad la fecha de la prueba, que después nadie se acuerda.

[LUCÍA|es-AR] Tenés razón. Y como dijo Martín, hay que preguntar: si en producción aguantan un día, alcanza con la UPS y el almacenamiento en el sitio.

[DIEGO|es-ES] Me parece sensato. Enviadme las dos opciones con sus costes y lo vemos el jueves.

[LUCÍA|es-AR] Dale. El miércoles te mando todo.

[LUCÍA|es-AR] Repasemos cuatro cosas. La primera: Diego separó visibilidad de control. No ver los datos es grave, pero no es lo mismo que no poder bombear.

[LUCÍA|es-AR] La segunda: nos enteramos tarde. Enterarse es tomar conocimiento de algo. Ya la escuchaste cuando repasamos el pasado.

[LUCÍA|es-AR] La tercera: cotizar. Es pedir el precio de algo. Lo cotizo quiere decir que voy a averiguar cuánto sale.

[LUCÍA|es-AR] Y la cuarta: Diego dijo costes. Nosotros decimos costos, con o. En la reunión vas a escuchar las dos.

[NARRADOR|pt-BR] Uma nota sobre o diálogo. A instalação que Martín visitou é uma estação de bombeamento, com bombas de água.

[LUCÍA|es-AR] Escuchá otra vez cómo encontramos un punto único de falla.

[LUCÍA|es-AR] Distintos. Si el proveedor se cae, con dos líneas suyas nos quedamos igual sin nada.

[MARTÍN|es-AR] Ojo, que en esa zona las dos antenas están en la misma torre. Lo vi desde el camino.

[LUCÍA|es-AR] Buen dato. Entonces la torre es un punto único de falla.

[LUCÍA|es-AR] Dos proveedores no siempre son dos caminos. Por eso conviene preguntar por dónde pasa físicamente cada enlace.

[LUCÍA|es-AR] Fijate además en el verbo aguantar. Lo usamos para equipos y para personas. La UPS aguanta veinte minutos. La planta aguanta un día sin datos.

[LUCÍA|es-AR] Y Diego dijo apuntad. Es anotar, en imperativo de vosotros. Nosotros diríamos anoten, y a una sola persona, anotá.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca a vos. Ocho frases sobre disponibilidad. Primero despacio, después a velocidad normal.

[LUCÍA|es-AR] Frase uno. El punto débil.

[LUCÍA|es-AR] [LENTO] Este switch es un punto único de falla.

[PAUSA 5s]

[LUCÍA|es-AR] Este switch es un punto único de falla.

[PAUSA 5s]

[LUCÍA|es-AR] Frase dos. El reemplazo.

[LUCÍA|es-AR] [LENTO] Si cae el principal, el secundario toma el control.

[PAUSA 6s]

[LUCÍA|es-AR] Si cae el principal, el secundario toma el control.

[PAUSA 6s]

[LUCÍA|es-AR] Frase tres. Probar.

[LUCÍA|es-AR] [LENTO] Tenemos que probar el failover en una ventana de mantenimiento.

[PAUSA 6s]

[LUCÍA|es-AR] Tenemos que probar el failover en una ventana de mantenimiento.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cuatro. El respaldo.

[LUCÍA|es-AR] [LENTO] El enlace celular queda como respaldo.

[PAUSA 5s]

[LUCÍA|es-AR] El enlace celular queda como respaldo.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cinco. La autonomía.

[LUCÍA|es-AR] [LENTO] La estación sigue bombeando aunque se corte el enlace.

[PAUSA 6s]

[LUCÍA|es-AR] La estación sigue bombeando aunque se corte el enlace.

[PAUSA 6s]

[LUCÍA|es-AR] Frase seis. Los datos.

[LUCÍA|es-AR] [LENTO] Los datos se guardan en el sitio y se mandan después.

[PAUSA 6s]

[LUCÍA|es-AR] Los datos se guardan en el sitio y se mandan después.

[PAUSA 6s]

[LUCÍA|es-AR] Frase siete. La pregunta a producción.

[LUCÍA|es-AR] [LENTO] ¿Cuánto tiempo pueden trabajar sin ver esos datos?

[PAUSA 6s]

[LUCÍA|es-AR] ¿Cuánto tiempo pueden trabajar sin ver esos datos?

[PAUSA 6s]

[LUCÍA|es-AR] Frase ocho, la última. El precio.

[LUCÍA|es-AR] [LENTO] Lo cotizo y comparamos las dos opciones.

[PAUSA 5s]

[LUCÍA|es-AR] Lo cotizo y comparamos las dos opciones.

[PAUSA 5s]

[LUCÍA|es-AR] Muy bien. La frase siete es la que más vale: evita que diseñes redundancia que nadie necesita, o que falte la que sí.

[LUCÍA|es-AR] Si querés practicar más, pensá en tu propia red. Nombrá en voz alta un punto único de falla y proponé, en una frase, cómo cubrirlo.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos. Respondé en voz alta en la pausa y después escuchá una respuesta posible.

[LUCÍA|es-AR] Desafío uno. Hay un solo firewall entre la planta y la oficina. Decí cuál es el riesgo.

[PAUSA 7s]

[LUCÍA|es-AR] El firewall es un punto único de falla: si se rompe, la planta queda incomunicada.

[LUCÍA|es-AR] Desafío dos. Un gerente pregunta qué pasa en la estación si se corta internet. Tranquilizalo.

[PAUSA 7s]

[LUCÍA|es-AR] No se preocupe, la estación sigue bombeando. Solo dejamos de ver los datos por un rato.

[DIEGO|es-ES] Yo le diría: tranquilo, que la estación sigue bombeando. Solo nos quedamos sin ver los datos un rato.

[LUCÍA|es-AR] Desafío tres. Querés probar el reemplazo sin riesgo. Proponé cuándo.

[PAUSA 6s]

[LUCÍA|es-AR] Probémoslo en la próxima ventana de mantenimiento.

[LUCÍA|es-AR] Resumen de hoy. Buscá el punto único de falla. Poné redundancia donde duela, probala y preguntá cuánto pueden esperar. En la planta remota, el control se queda allá.

[LUCÍA|es-AR] Y un consejo: cuando hables de redundancia con un gerente, no cuentes equipos. Contá cuánto tiempo se para la producción con ella y sin ella.

[LUCÍA|es-AR] Por ejemplo: sin respaldo, un corte de fibra nos deja la mañana entera sin datos. Con respaldo, perdemos menos de un minuto.

[LUCÍA|es-AR] Así se entiende el valor de lo que estás pidiendo, sin nombrar ni un solo protocolo.

[LUCÍA|es-AR] Y cerrá siempre con una propuesta concreta: qué comprar, cuándo probarlo y quién va a mirar las alarmas.

[LUCÍA|es-AR] Con eso, la conversación deja de ser técnica y pasa a ser una decisión.

[LUCÍA|es-AR] En la próxima clase se cierra el módulo con una urgencia: se cayó la comunicación en una línea y el teléfono te suena a vos. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau! La próxima vez vamos juntos a ver las bombas.

[DIEGO|es-ES] ¡Hasta luego!
