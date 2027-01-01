# Aula 098 — Hardening de equipos legados y gestión de cambios

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! ¿Cómo andás? Clase noventa y ocho. La vez pasada vimos protocolos que nacieron sin seguridad. Hoy pasa algo parecido, pero con las máquinas enteras.

[LUCÍA|es-AR] El tema es cómo proteger equipos viejos que no se pueden reemplazar y cómo hacer cambios en una estación de ingeniería sin romper nada.

[LUCÍA|es-AR] Son tres objetivos. Primero, explicar qué es endurecer un equipo. Segundo, justificar medidas cuando no se puede parchear. Y tercero, pedir un cambio que alguien quiera aprobar.

[LUCÍA|es-AR] Empecemos por el equipo legado. Es un sistema antiguo que sigue funcionando y que todavía es necesario. También le decimos equipo heredado.

[NARRADOR|pt-BR] Um aviso. Os dois nomes que a Lucía deu falam de herança. No trabalho de TI, o sentido é o de sistema antigo que continua em uso.

[LUCÍA|es-AR] Endurecer un equipo es quitarle todo lo que no necesita. En inglés se dice hardening, y en la oficina vas a escuchar las dos formas.

[LUCÍA|es-AR] [LENTO] Endurecer es sacar lo que sobra.

[LUCÍA|es-AR] ¿Por qué no lo cambiamos y listo? Porque muchas veces reemplazarlo cuesta muchísimo, o hay que parar la planta durante días.

[LUCÍA|es-AR] Además, la máquina puede durar veinte años y la computadora que la maneja, mucho menos. Por eso en las plantas conviven cosas de épocas muy distintas.

[LUCÍA|es-AR] La frase para explicarlo es esta: el equipo todavía cumple su función, pero ya nadie lo mantiene.

[LUCÍA|es-AR] [LENTO] Todavía funciona, pero ya nadie lo mantiene.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] La estación de ingeniería es la computadora desde la que se programan los PLC. Quien la controla puede cambiar cómo funciona la planta. Por eso es tan delicada.

[LUCÍA|es-AR] El problema típico: la estación tiene un sistema operativo sin soporte, y el programa de programación solo funciona en esa versión.

[LUCÍA|es-AR] Sin soporte quiere decir que el fabricante ya no publica parches. Las fallas que aparezcan van a quedar abiertas.

[LUCÍA|es-AR] Un parche es una corrección. Parchear es instalarla. Aunque quieras parchear, a veces no podés, porque el parche no existe o no está probado.

[LUCÍA|es-AR] [LENTO] No podemos parchearlo, así que lo protegemos de otra manera.

[LUCÍA|es-AR] Esa otra manera se llama medidas compensatorias. Ya las nombramos cuando vimos los niveles. Hoy las ponemos en una lista concreta.

[LUCÍA|es-AR] Primera: cambiar las contraseñas por defecto. Son las que vienen de fábrica, y muchas aparecen en los manuales.

[LUCÍA|es-AR] Segunda: deshabilitar los servicios y los puertos que no se usan. Si nadie usa un servicio, ¿para qué dejarlo encendido?

[LUCÍA|es-AR] Tercera: bloquear los puertos USB o controlar qué memorias se pueden conectar. Un pendrive infectado salta cualquier firewall.

[LUCÍA|es-AR] [LENTO] En la estación no se conecta ningún pendrive sin revisar.

[DIEGO|es-ES] En España, a esa memoria la llamamos lápiz de memoria o pincho. Y decimos también pendrive, sobre todo hablando entre técnicos.

[LUCÍA|es-AR] Cuarta: la lista de permitidos. Solo se pueden ejecutar los programas que aprobamos. Todo lo demás queda bloqueado.

[LUCÍA|es-AR] Quinta: usuarios individuales. Si todos entran con el mismo usuario, después no sabés quién hizo el cambio.

[LUCÍA|es-AR] Y sexta: copias de respaldo. Del programa del PLC, de la configuración de los switches y de la estación entera. Acá muchos dicen backup.

[LUCÍA|es-AR] Ojo: un respaldo que nunca se probó no es un respaldo. Hay que restaurarlo de vez en cuando para saber si sirve.

[LUCÍA|es-AR] [LENTO] Hicimos el backup y además probamos restaurarlo.

[DIEGO|es-ES] Nosotros solemos decir copia de seguridad. He visto copias que llevaban un año fallando sin que nadie se diera cuenta.

[LUCÍA|es-AR] Antes de aplicar cualquier medida conviene saber qué hay. Se arma un inventario: qué equipo es, qué versión tiene, quién lo usa y con qué habla.

[LUCÍA|es-AR] Y se prueba primero fuera de producción, en un equipo de prueba o en una máquina virtual. Si ahí algo se rompe, no pasa nada.

[LUCÍA|es-AR] [LENTO] Primero lo probamos fuera de producción.

[LUCÍA|es-AR] Si no hay equipo de prueba, decilo claramente. No tenemos dónde probarlo, así que vamos paso a paso y con la vuelta atrás lista.

[LUCÍA|es-AR] Ahora, la gestión de cambios. Un cambio es cualquier modificación: una regla, una versión, un cable, una línea de programa.

[LUCÍA|es-AR] Un buen pedido de cambio contesta cinco preguntas. Qué se cambia, por qué, cuándo, qué riesgo tiene y cómo se vuelve atrás.

[LUCÍA|es-AR] La vuelta atrás ya la conocés. Es el plan para dejar todo como estaba. Sin ese plan, el comité de cambios no debería aprobar nada.

[LUCÍA|es-AR] El comité de cambios es el grupo que revisa y autoriza. Suelen estar producción, mantenimiento, automatización y seguridad.

[LUCÍA|es-AR] Los verbos son presentar, aprobar, rechazar y postergar. Postergar es dejar para más adelante. El comité postergó el cambio hasta el mes que viene.

[DIEGO|es-ES] Aquí decimos más bien aplazar. Han aplazado el cambio hasta el mes que viene. Postergar se entiende, pero suena más de vuestro lado.

[LUCÍA|es-AR] Hay cambios de tres tipos, según cómo se aprueban. El estándar es repetido y de bajo riesgo, así que ya está autorizado de antemano.

[LUCÍA|es-AR] El normal pasa por el comité. Y el de emergencia se hace primero, con una autorización rápida, y se documenta enseguida.

[LUCÍA|es-AR] Ojo con la palabra urgente. Si todo es urgente, el comité deja de servir. Para saltearse el proceso tiene que haber un daño real que evitar.

[LUCÍA|es-AR] Después del cambio viene la verificación. Se comprueba que la línea produce, que las pantallas muestran datos y que las alarmas llegan.

[LUCÍA|es-AR] Y se cierra el pedido escribiendo qué pasó de verdad, incluso lo que salió distinto de lo planificado.

[LUCÍA|es-AR] Una última regla de la casa: en la planta no se cambia nada un viernes a la tarde. Si algo falla el sábado, no hay nadie para arreglarlo.

[LUCÍA|es-AR] Y antes de tocar la estación, avisale al jefe de turno. Aunque el cambio sea pequeño, él tiene que saber que estás ahí y qué vas a hacer.

[LUCÍA|es-AR] [LENTO] Voy a tocar la estación. ¿Es un buen momento?

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Presento al comité un cambio en la estación de ingeniería. Diego preside la reunión desde Madrid y Martín defiende la parte de la planta.

[DIEGO|es-ES] Bien, siguiente punto. Lucía, ¿qué nos traes?

[LUCÍA|es-AR] Quiero endurecer la estación de ingeniería de la línea dos. Hoy usa un usuario compartido, tiene los puertos USB abiertos y servicios que no usa nadie.

[DIEGO|es-ES] ¿Y por qué no la actualizáis directamente?

[MARTÍN|es-AR] Porque el programa de los PLC solo funciona en ese sistema. Si actualizamos, no podemos programar más.

[LUCÍA|es-AR] Entonces proponemos medidas compensatorias: usuarios individuales, USB bloqueados, lista de permitidos y la estación en su propia VLAN.

[DIEGO|es-ES] ¿Qué puede salir mal?

[LUCÍA|es-AR] Que la lista de permitidos bloquee algo que el programa necesita. Por eso la vamos a dejar una semana en modo aviso, sin bloquear.

[MARTÍN|es-AR] En modo aviso solo registra. Después revisamos los registros y recién ahí la activamos.

[DIEGO|es-ES] ¿Y si un técnico necesita un pendrive a las tres de la mañana?

[MARTÍN|es-AR] Buena pregunta. Vamos a dejar uno autorizado en la sala de control, que se revisa antes de usarlo.

[DIEGO|es-ES] ¿Y los usuarios individuales? En la planta de Valencia los operarios se quejaron mucho al principio.

[MARTÍN|es-AR] Acá la estación la usan solo cuatro técnicos. Ya hablé con ellos y están de acuerdo.

[DIEGO|es-ES] ¿Qué pasa si uno olvida la contraseña en plena avería?

[LUCÍA|es-AR] Dejamos una cuenta de emergencia en un sobre cerrado, guardado en la sala de control. Si alguien la usa, queda anotado y se cambia la clave.

[DIEGO|es-ES] ¿La vuelta atrás?

[LUCÍA|es-AR] Antes de tocar nada hacemos una imagen completa del disco. Si algo falla, la restauramos en menos de una hora.

[DIEGO|es-ES] ¿La habéis probado alguna vez?

[LUCÍA|es-AR] Todavía no. Es justo. La probamos esta semana en un disco de repuesto.

[DIEGO|es-ES] Entonces lo apruebo con una condición: sin prueba de restauración, no hay cambio.

[MARTÍN|es-AR] De acuerdo. ¿Lo hacemos en la parada del dieciocho?

[DIEGO|es-ES] Me parece bien. Avisad a producción y enviadme el resultado de la prueba antes del quince.

[LUCÍA|es-AR] Perfecto. Te lo mando apenas lo tengamos.

[LUCÍA|es-AR] Repasemos cuatro cosas. La primera: ¿qué nos traes? Es una forma informal de abrir un punto. Nosotros diríamos ¿qué nos traés?, con el acento al final.

[LUCÍA|es-AR] La segunda: modo aviso. La herramienta avisa y registra, pero no bloquea. Es una gran manera de bajar el miedo al cambio.

[LUCÍA|es-AR] La tercera: es justo. Quiere decir tenés razón en pedirlo. Acepta la crítica sin ponerse a la defensiva.

[LUCÍA|es-AR] Y la cuarta: sin prueba de restauración, no hay cambio. Una condición dicha en pocas palabras, que nadie puede malentender.

[NARRADOR|pt-BR] Duas notas. A imagem do diálogo é a imagem de disco, como em português. E a expressão curta que Martín usou antes de ativar a lista quer dizer "só então".

[LUCÍA|es-AR] Escuchá otra vez cómo respondemos cuando preguntan por el riesgo.

[DIEGO|es-ES] ¿Qué puede salir mal?

[LUCÍA|es-AR] Que la lista de permitidos bloquee algo que el programa necesita. Por eso la vamos a dejar una semana en modo aviso, sin bloquear.

[MARTÍN|es-AR] En modo aviso solo registra. Después revisamos los registros y recién ahí la activamos.

[LUCÍA|es-AR] Fijate en la fórmula: que bloquee algo. Primero el riesgo, con subjuntivo, y enseguida lo que vamos a hacer para reducirlo.

[LUCÍA|es-AR] Nunca digas que un cambio no tiene riesgo. El comité confía más en quien nombra el riesgo y trae un plan.

[LUCÍA|es-AR] Un detalle del español de Diego: dijo avería. Nosotros, en la planta, diríamos falla o rotura. Y olvidar la contraseña, acá, suele ser olvidarse de la contraseña.

[LUCÍA|es-AR] [LENTO] Me olvidé de la contraseña.

[LUCÍA|es-AR] Notá también que el comité no discutió la tecnología. Preguntó por el riesgo, por la vuelta atrás y por la gente. Prepará siempre esas tres respuestas.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca a vos. Ocho frases para presentar un cambio. Primero despacio, después a velocidad normal. Imaginá al comité escuchando.

[LUCÍA|es-AR] Frase uno. El problema.

[LUCÍA|es-AR] [LENTO] Este equipo no tiene soporte y no se puede parchear.

[PAUSA 5s]

[LUCÍA|es-AR] Este equipo no tiene soporte y no se puede parchear.

[PAUSA 5s]

[LUCÍA|es-AR] Frase dos. La propuesta.

[LUCÍA|es-AR] [LENTO] Proponemos medidas compensatorias hasta que podamos reemplazarlo.

[PAUSA 6s]

[LUCÍA|es-AR] Proponemos medidas compensatorias hasta que podamos reemplazarlo.

[PAUSA 6s]

[LUCÍA|es-AR] Frase tres. Endurecer.

[LUCÍA|es-AR] [LENTO] Vamos a deshabilitar los servicios que no se usan.

[PAUSA 5s]

[LUCÍA|es-AR] Vamos a deshabilitar los servicios que no se usan.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cuatro. Los usuarios.

[LUCÍA|es-AR] [LENTO] Cada técnico va a tener su propio usuario.

[PAUSA 5s]

[LUCÍA|es-AR] Cada técnico va a tener su propio usuario.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cinco. El riesgo.

[LUCÍA|es-AR] [LENTO] El riesgo es que se bloquee un programa que necesitamos.

[PAUSA 6s]

[LUCÍA|es-AR] El riesgo es que se bloquee un programa que necesitamos.

[PAUSA 6s]

[LUCÍA|es-AR] Frase seis. La vuelta atrás.

[LUCÍA|es-AR] [LENTO] Si algo falla, restauramos la imagen del disco.

[PAUSA 5s]

[LUCÍA|es-AR] Si algo falla, restauramos la imagen del disco.

[PAUSA 5s]

[LUCÍA|es-AR] Frase siete. La fecha.

[LUCÍA|es-AR] [LENTO] Queremos hacerlo en la parada del dieciocho.

[PAUSA 5s]

[LUCÍA|es-AR] Queremos hacerlo en la parada del dieciocho.

[PAUSA 5s]

[LUCÍA|es-AR] Frase ocho, la última. El pedido.

[LUCÍA|es-AR] [LENTO] ¿El comité puede aprobar el cambio con esa condición?

[PAUSA 6s]

[LUCÍA|es-AR] ¿El comité puede aprobar el cambio con esa condición?

[PAUSA 6s]

[LUCÍA|es-AR] Muy bien. Decí las frases uno, dos, cinco y seis en ese orden y ya tenés un pedido de cambio completo.

[LUCÍA|es-AR] Si una frase larga te traba, partila en dos. Primero el problema y después la propuesta. En un comité, las frases cortas se entienden mejor y dan más seguridad.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos. Respondé en voz alta en la pausa y después escuchá una respuesta posible.

[LUCÍA|es-AR] Desafío uno. Te preguntan qué es endurecer un equipo. Explicalo en una frase.

[PAUSA 7s]

[LUCÍA|es-AR] Es sacarle todo lo que no necesita y proteger lo que queda.

[LUCÍA|es-AR] Desafío dos. El comité pregunta qué pasa si el cambio sale mal. Contestá.

[PAUSA 7s]

[LUCÍA|es-AR] Volvemos atrás con la imagen del disco, que ya probamos.

[LUCÍA|es-AR] Desafío tres. Un colega quiere cambiar algo sin avisar, porque es chiquito. Frenalo con cortesía.

[PAUSA 7s]

[LUCÍA|es-AR] Aunque sea chiquito, cargalo como pedido de cambio, por favor.

[DIEGO|es-ES] En España le diríamos: aunque sea pequeño, regístralo como petición de cambio, por favor.

[LUCÍA|es-AR] Resumen de hoy. Un equipo legado se protege aunque no se pueda parchear: contraseñas nuevas, menos servicios, USB controlados, lista de permitidos, usuarios propios y respaldos probados.

[LUCÍA|es-AR] Y un cambio se presenta con qué, por qué, cuándo, riesgo y vuelta atrás.

[LUCÍA|es-AR] Antes de la próxima, elegí un equipo viejo de tu trabajo y contá en voz alta tres medidas que podrías aplicar sin reemplazarlo.

[LUCÍA|es-AR] Si una de esas medidas te da miedo, mejor todavía. Anotá por qué te da miedo: ese es el riesgo que vas a explicarle al comité.

[LUCÍA|es-AR] Y pensá también cómo volverías atrás. Con esas dos respuestas, la reunión ya está a mitad de camino.

[LUCÍA|es-AR] En la próxima clase pensamos qué pasa cuando algo se rompe igual: alta disponibilidad, redundancia y plantas remotas. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau! Voy a buscar ese disco de repuesto.

[DIEGO|es-ES] ¡Hasta luego!
