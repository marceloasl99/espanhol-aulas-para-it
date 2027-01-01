# Aula 110 — Simulación de una crisis de seguridad

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! Esta es la clase ciento diez, la última del módulo once. Hoy no hay gramática nueva. Hay una crisis simulada, y vos formás parte del equipo.

[LUCÍA|es-AR] Cuando en la historia te toque hablar, vas a escuchar una pausa. Respondé en voz alta, como el colega de Brasil. Después una voz te da una respuesta posible.

[LUCÍA|es-AR] Antes de empezar, repasemos el mapa del módulo. Vimos zonas y conductos, defensa en profundidad, inventario, acceso remoto, confianza cero e identidad.

[LUCÍA|es-AR] Y después, las evaluaciones, la sala de crisis, la comunicación con la dirección y las lecciones aprendidas. Todo eso aparece hoy en un mismo caso.

[LUCÍA|es-AR] La regla de la simulación es la de siempre en una crisis: primero las personas y el proceso, después los datos. Informá lo que sabés, decí lo que no sabés y poné hora al próximo informe.

[NARRADOR|pt-BR] Se travar numa resposta, não tem problema. Diga a ideia com as palavras que tiver. A resposta que vem depois é só uma das possíveis.

[LUCÍA|es-AR] El escenario. Es un sábado a la noche. En la cámara de frío de la planta, alguien cambió la temperatura de trabajo. Nadie del turno dice haberlo hecho.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Primero, calentamos con el vocabulario que vas a necesitar. Para describir el hallazgo: la consigna cambió sin que nadie la modificara desde la pantalla.

[LUCÍA|es-AR] La consigna es el valor que le pedimos al sistema. En esta historia, la temperatura que la cámara tiene que mantener.

[DIEGO|es-ES] En España también decimos consigna. Muchos técnicos dicen setpoint, en los dos países, y en confianza se entiende perfectamente.

[LUCÍA|es-AR] Para hablar del acceso: hubo una conexión con una cuenta del proveedor de refrigeración, fuera de horario y sin pedido aprobado.

[LUCÍA|es-AR] Para aislar sin romper: cerrá el conducto entre la zona del proveedor y la zona de refrigeración. No apagues el controlador.

[LUCÍA|es-AR] Para cuidar el proceso: pasá la cámara a control manual y pedile a alguien que mida la temperatura cada quince minutos.

[DIEGO|es-ES] Nosotros diríamos: pasad la cámara a modo manual y que alguien compruebe la temperatura cada cuarto de hora. Donde Lucía suele decir chequear, yo digo comprobar.

[LUCÍA|es-AR] Para investigar: ¿qué muestran los registros del acceso remoto? ¿La sesión quedó grabada? ¿La cuenta tenía segundo factor?

[LUCÍA|es-AR] Para comunicar a la dirección: la mercadería está segura, se cambió un valor y lo corregimos, y estamos investigando quién se conectó.

[LUCÍA|es-AR] Y para cerrar, después: ¿qué permitió que pasara y qué cambiamos? Fijate que son las mismas preguntas de la clase anterior.

[DIEGO|es-ES] Y una cortesía de la casa: en una sala con españoles os van a hablar directo. No es enfado. Si oís "eso no me cuadra", contestad con el dato.

[LUCÍA|es-AR] Y en Argentina vas a escuchar "che, no me cierra". Es lo mismo. Contestá con el dato y sin ponerte a la defensiva.

[LUCÍA|es-AR] Tené a mano tres fórmulas. Para preguntar: ¿a qué hora pasó? Para proponer: propongo que cerremos ese acceso. Y para admitir una duda: eso todavía no lo sé, lo averiguo.

[LUCÍA|es-AR] Los roles de esta noche: Martín está en la planta, Diego ayuda desde Madrid, yo coordino y vos investigás, proponés y comunicás conmigo.

[LUCÍA|es-AR] Un consejo antes de arrancar. No busques la frase perfecta. En una crisis vale más una frase corta y clara que llegue a tiempo.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Empieza la simulación. Son las diez y veinte de la noche. Martín está de guardia en la planta y te llama a vos y a mí.

[MARTÍN|es-AR] Chicos, perdón por la hora. La cámara de frío está en ocho grados y tiene que estar en dos. Alguien cambió la consigna.

[LUCÍA|es-AR] ¿Se puede corregir ya? Lo primero es la mercadería.

[MARTÍN|es-AR] Ya la volví a poner en dos. La temperatura está bajando. Calidad dice que no hubo tiempo de perder nada.

[LUCÍA|es-AR] Bien. Colega, te toca. Preguntale a Martín cuándo se hizo el cambio y desde dónde.

[PAUSA 8s]

[LUCÍA|es-AR] Martín, ¿a qué hora se cambió la consigna y desde qué equipo se hizo?

[MARTÍN|es-AR] A las nueve y cuarto. No fue desde la pantalla de la sala. Aparece una conexión de la cuenta del proveedor de refrigeración.

[LUCÍA|es-AR] Declaramos un incidente. Yo coordino. Diego se está conectando.

[DIEGO|es-ES] Buenas noches. He leído el mensaje. ¿El proveedor ha confirmado que ha sido él?

[MARTÍN|es-AR] Llamé a su guardia. Dicen que no tienen a nadie trabajando.

[DIEGO|es-ES] Entonces esa cuenta está comprometida, o alguien la está usando sin avisar.

[LUCÍA|es-AR] Colega, proponé la primera acción de contención.

[PAUSA 8s]

[LUCÍA|es-AR] Propongo bloquear la cuenta del proveedor y cortar su acceso remoto, sin apagar el controlador.

[MARTÍN|es-AR] De acuerdo. Bloqueo la cuenta. Dejo la cámara en manual y pongo al operador a medir cada quince minutos.

[DIEGO|es-ES] Una duda. ¿Hay más equipos a los que esa cuenta podía llegar?

[LUCÍA|es-AR] Colega, contestá vos. Acordate de lo que vimos sobre zonas y conductos.

[PAUSA 8s]

[LUCÍA|es-AR] Según el diseño, la cuenta solo podía llegar a la zona de refrigeración. Voy a comprobarlo en las reglas del firewall.

[MARTÍN|es-AR] Ahí está el problema. Hay una regla vieja que permite llegar también al historiador.

[DIEGO|es-ES] Eso no me cuadra. En la última evaluación esa regla figuraba como cerrada.

[LUCÍA|es-AR] Colega, respondé sin ponerte a la defensiva y decí qué vas a revisar.

[PAUSA 9s]

[LUCÍA|es-AR] Tenés razón, no coincide. Voy a revisar cuándo se volvió a abrir y quién aprobó el cambio.

[DIEGO|es-ES] Perfecto. Yo miro en Madrid si hay conexiones de esa cuenta hacia nuestra red.

[MARTÍN|es-AR] Son las diez y cincuenta. La cámara está en tres grados. Bajando bien.

[LUCÍA|es-AR] Anotado. Informe a las once y media. Colega, resumí para la bitácora: confirmado, sospechado y desconocido.

[PAUSA 12s]

[LUCÍA|es-AR] Confirmado: la consigna cambió desde la cuenta del proveedor. Sospechado: la cuenta está comprometida. Desconocido: si el atacante tocó otros equipos.

[DIEGO|es-ES] Y una noticia: no hay nada de esa cuenta en Madrid. Por nuestro lado, está limpio.

[MARTÍN|es-AR] La directora de planta me está llamando. ¿Quién le habla?

[LUCÍA|es-AR] Hablale vos, colega. Tres frases y sin siglas.

[PAUSA 12s]

[LUCÍA|es-AR] Alguien cambió la temperatura de la cámara a distancia y ya la corregimos. La mercadería está segura. A las once y media le damos más información.

[MARTÍN|es-AR] Dice que gracias, que entendió perfecto. Y pregunta si puede volver a pasar.

[LUCÍA|es-AR] Colega, última respuesta de la noche. Sé honesto y contá qué hiciste.

[PAUSA 10s]

[LUCÍA|es-AR] Podría, pero ya bloqueamos esa cuenta y cortamos el acceso. El lunes vamos a presentar el plan para que no se repita.

[MARTÍN|es-AR] Antes de cerrar, una cosa. El operador quiere volver a poner la cámara en automático. ¿Lo dejo?

[LUCÍA|es-AR] Colega, contestá. ¿Qué habría que chequear antes?

[PAUSA 10s]

[LUCÍA|es-AR] Antes hay que chequear que la consigna sea la correcta y que la cuenta siga bloqueada. Después, sí.

[MARTÍN|es-AR] La consigna está en dos grados y la cuenta sigue bloqueada. La paso a automático y la miro media hora más.

[DIEGO|es-ES] Por precaución, comparad también el programa del controlador con vuestra última copia. Si han cambiado una consigna, pueden haber cambiado otra cosa.

[LUCÍA|es-AR] Buen punto. Martín, solo leer y comparar, sin escribir nada en el equipo.

[MARTÍN|es-AR] Comparé. El programa es igual al del repositorio. Lo único distinto era la consigna.

[LUCÍA|es-AR] Perfecto. Colega, cerrá el informe de las once y media en dos frases.

[PAUSA 10s]

[LUCÍA|es-AR] El proceso está normal y la cuenta del proveedor sigue bloqueada. Seguimos investigando, y el próximo informe es mañana a las nueve.

[DIEGO|es-ES] Muy bien llevado. Os propongo que mañana revisemos juntos todas las cuentas externas.

[LUCÍA|es-AR] Dale. Martín, andá a dormir un rato. Te relevo hasta las siete.

[MARTÍN|es-AR] Gracias. Dejo todo anotado en la bitácora antes de irme.

[LUCÍA|es-AR] Fin de la simulación. Repasemos cuatro cosas. La primera: nadie discutió causas antes de proteger la mercadería.

[LUCÍA|es-AR] La segunda: se bloqueó la cuenta, pero no se apagó el controlador. La cámara siguió funcionando y la evidencia quedó.

[LUCÍA|es-AR] La tercera: cuando Diego dijo que algo no le cuadraba, la respuesta fue reconocerlo y proponer una revisión.

[LUCÍA|es-AR] La cuarta: el mensaje para la directora tuvo tres frases, sin siglas y con la hora del próximo informe.

[LUCÍA|es-AR] Escuchá una vez más el momento del desacuerdo.

[DIEGO|es-ES] Eso no me cuadra. En la última evaluación esa regla figuraba como cerrada.

[LUCÍA|es-AR] Tenés razón, no coincide. Voy a revisar cuándo se volvió a abrir y quién aprobó el cambio.

[LUCÍA|es-AR] Ahora la reunión del lunes, más corta. Colega, abrila vos con la frase para no buscar culpables.

[PAUSA 9s]

[LUCÍA|es-AR] Gracias por venir. No buscamos culpables, queremos entender qué permitió que pasara.

[MARTÍN|es-AR] La regla vieja la abrimos en agosto para una prueba, y nadie la cerró.

[LUCÍA|es-AR] Colega, proponé una acción para que no vuelva a pasar.

[PAUSA 9s]

[LUCÍA|es-AR] Propongo que toda regla temporal tenga fecha de vencimiento y que se cierre sola.

[DIEGO|es-ES] Y yo añadiría el segundo factor obligatorio para todos los proveedores. La cuenta no lo tenía.

[LUCÍA|es-AR] Aprobado. Martín, las reglas. Yo, las cuentas. Y el colega prepara el resumen para la dirección antes del viernes.

[LUCÍA|es-AR] Una última observación sobre la simulación. Hubo tres momentos en que la tentación era correr: apagar, discutir y prometer. En los tres, una pregunta corta fue mejor.

[LUCÍA|es-AR] ¿Qué pasa con el proceso? ¿Qué dato tenemos? ¿Qué podemos cumplir? Guardá esas tres preguntas, porque sirven en cualquier crisis, sea técnica o no.

[LUCÍA|es-AR] Y mirá cuánto hablaste vos. Preguntaste, propusiste una contención, contestaste una objeción, informaste a la dirección y abriste la reunión. Hace más de cien clases estabas aprendiendo el alfabeto, y hoy sostuviste una crisis entera en español. Eso merece un buen café antes de seguir.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca. Ocho frases que juntan el módulo. Repetí con la calma de quien ya pasó la simulación.

[LUCÍA|es-AR] Frase uno. El hallazgo.

[LUCÍA|es-AR] [LENTO] Hubo una conexión fuera de horario y sin pedido aprobado.

[PAUSA 5s]

[LUCÍA|es-AR] Hubo una conexión fuera de horario y sin pedido aprobado.

[PAUSA 5s]

[LUCÍA|es-AR] Frase dos. El proceso.

[LUCÍA|es-AR] [LENTO] Pasá la cámara a manual y medí la temperatura cada quince minutos.

[PAUSA 6s]

[LUCÍA|es-AR] Pasá la cámara a manual y medí la temperatura cada quince minutos.

[PAUSA 6s]

[LUCÍA|es-AR] Frase tres. Contener.

[LUCÍA|es-AR] [LENTO] Bloqueá la cuenta del proveedor, pero no apagues el controlador.

[PAUSA 6s]

[LUCÍA|es-AR] Bloqueá la cuenta del proveedor, pero no apagues el controlador.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cuatro. Zonas.

[LUCÍA|es-AR] [LENTO] Esa cuenta solo tenía que llegar a la zona de refrigeración.

[PAUSA 5s]

[LUCÍA|es-AR] Esa cuenta solo tenía que llegar a la zona de refrigeración.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cinco. El desacuerdo.

[LUCÍA|es-AR] [LENTO] Tenés razón, no coincide. Lo reviso y te confirmo.

[PAUSA 5s]

[LUCÍA|es-AR] Tenés razón, no coincide. Lo reviso y te confirmo.

[PAUSA 5s]

[LUCÍA|es-AR] Frase seis. La dirección.

[LUCÍA|es-AR] [LENTO] La mercadería está segura y seguimos investigando.

[PAUSA 5s]

[LUCÍA|es-AR] La mercadería está segura y seguimos investigando.

[PAUSA 5s]

[LUCÍA|es-AR] Frase siete. El relevo.

[LUCÍA|es-AR] [LENTO] Dejo todo anotado en la bitácora antes de irme.

[PAUSA 5s]

[LUCÍA|es-AR] Dejo todo anotado en la bitácora antes de irme.

[PAUSA 5s]

[LUCÍA|es-AR] Frase ocho. La mejora.

[LUCÍA|es-AR] [LENTO] Propongo que toda regla temporal tenga fecha de vencimiento.

[PAUSA 5s]

[LUCÍA|es-AR] Propongo que toda regla temporal tenga fecha de vencimiento.

[PAUSA 5s]

[LUCÍA|es-AR] Muy bien. Si respondiste la mayoría de las pausas de la simulación, ya podés participar en una reunión de crisis en español.

[LUCÍA|es-AR] Ahora un ejercicio libre. Contá el caso en cuatro frases, como si se lo explicaras a un colega que llega el lunes. Tomate tu tiempo.

[PAUSA 15s]

[LUCÍA|es-AR] Una versión posible: el sábado alguien cambió la temperatura de la cámara desde la cuenta de un proveedor. La corregimos y no se perdió mercadería.

[LUCÍA|es-AR] Bloqueamos la cuenta sin apagar el controlador. El lunes revisamos las reglas y acordamos que todo acceso temporal tenga vencimiento.

[LUCÍA|es-AR] Si tu relato tuvo qué pasó, qué hiciste y qué cambia, está completo. No hace falta que coincida palabra por palabra.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos para cerrar el módulo. Respondé en la pausa.

[LUCÍA|es-AR] Desafío uno. Un auditor pregunta cómo controlan a los proveedores. Contestale en dos frases.

[PAUSA 10s]

[LUCÍA|es-AR] Cada persona entra con su propia cuenta y un segundo factor. El acceso se aprueba antes y la sesión queda grabada.

[LUCÍA|es-AR] Desafío dos. Alguien quiere apagar todos los equipos de la planta por las dudas. Frenalo.

[PAUSA 9s]

[LUCÍA|es-AR] Esperá. Primero veamos qué pasa con el proceso y qué evidencia podemos perder.

[LUCÍA|es-AR] Desafío tres. Pedile a Diego que revise los registros de Madrid y te avise.

[PAUSA 7s]

[LUCÍA|es-AR] Diego, ¿podés revisar los registros de Madrid y avisarme?

[DIEGO|es-ES] Claro. En España lo pediríamos así: Diego, ¿puedes revisar los registros de Madrid y avisarme?

[LUCÍA|es-AR] Resumen del módulo. Separá en zonas, controlá quién entra, preguntá sin atacar, contené sin crear peligros, contá las cosas claras y aprendé de cada incidente.

[LUCÍA|es-AR] En la próxima clase empieza el módulo doce con la inteligencia artificial en la industria: mantenimiento predictivo, automatización inteligente y sus riesgos. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau! Fue una buena guardia, aunque fuera inventada.

[DIEGO|es-ES] ¡Hasta luego a todos!
