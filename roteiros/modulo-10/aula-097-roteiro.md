# Aula 097 — Protocolos industriales: disponibilidad o seguridad

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! ¿Cómo andás? Clase noventa y siete. La vez pasada recorrimos la línea y conocimos el PLC, la HMI y el SCADA. Hoy vamos a escuchar cómo se hablan entre ellos.

[LUCÍA|es-AR] El tema son los protocolos industriales y una discusión que vas a tener mil veces: qué es más importante, que todo siga funcionando o que todo esté protegido.

[LUCÍA|es-AR] Son tres objetivos. Primero, describir tres protocolos muy comunes: Modbus, OPC UA y PROFINET. Segundo, explicar sus riesgos sin exagerar. Y tercero, defender una postura con matices.

[LUCÍA|es-AR] Empecemos por la palabra protocolo. Un protocolo es el idioma que usan dos equipos para entenderse. Si no hablan el mismo, necesitás un traductor.

[LUCÍA|es-AR] En la planta, ese traductor suele llamarse pasarela o gateway. Toma los datos en un protocolo y los entrega en otro.

[LUCÍA|es-AR] Para estos debates hay una fórmula muy útil: depende de, más aquello que decide. Depende del riesgo. Depende del equipo. Depende de cuánto cueste parar.

[LUCÍA|es-AR] [LENTO] Depende de cuánto cueste parar la línea.

[NARRADOR|pt-BR] Uma nota importante. Em espanhol, a palavra para "segurança" cobre duas ideias que em inglês são separadas: a segurança das pessoas e a proteção digital. Quando houver dúvida, escute como a Lucía separa as duas.

[LUCÍA|es-AR] Exacto. Para las personas decimos seguridad laboral o seguridad de las personas. Para lo digital decimos ciberseguridad o seguridad informática.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Primer protocolo: Modbus. Es viejo, simple y está en todas partes. Un equipo pregunta y el otro responde. Se leen y se escriben registros.

[LUCÍA|es-AR] Antes se hablaba de maestro y esclavo. En los documentos nuevos vas a leer cliente y servidor. El cliente pide y el servidor contesta.

[LUCÍA|es-AR] Hay dos versiones muy usadas. Modbus RTU va por cable serie, muchas veces RS cuatrocientos ochenta y cinco. Modbus TCP va por la red, en el puerto quinientos dos.

[LUCÍA|es-AR] [LENTO] Modbus clásico no pide usuario ni contraseña.

[LUCÍA|es-AR] Ese es el problema central. Tampoco cifra los datos. Cualquiera que llegue al equipo por la red puede leer valores, y en muchos casos también escribirlos.

[LUCÍA|es-AR] Existe una variante segura, con cifrado, pero en las plantas se ve poco. Por eso lo protegemos desde afuera: segmentando y filtrando quién puede hablarle.

[LUCÍA|es-AR] Para hablar de Modbus vas a usar dos verbos: leer y escribir. Leer un registro es consultar un valor. Escribirlo es cambiarlo, y eso puede mover algo real.

[LUCÍA|es-AR] [LENTO] Leer es mirar. Escribir es tocar el proceso.

[LUCÍA|es-AR] Por eso, cuando alguien pide acceso, la primera pregunta es esta: ¿necesitás solo lectura o también escritura?

[LUCÍA|es-AR] Segundo protocolo: OPC UA. Es más moderno y sirve para compartir datos entre sistemas de distintos fabricantes. No solo manda el valor: también dice qué significa.

[LUCÍA|es-AR] OPC UA sí permite autenticar, firmar y cifrar. Pero ojo: que lo permita no quiere decir que esté activado. Hay que revisar el modo de seguridad.

[LUCÍA|es-AR] Los tres modos son: ninguno, firmar, y firmar y cifrar. Si está en ninguno, estás usando un protocolo moderno como si fuera uno viejo.

[LUCÍA|es-AR] [LENTO] Firmar permite comprobar que nadie cambió el mensaje. Cifrar evita que lo lean.

[LUCÍA|es-AR] En OPC UA también hay certificados. Cada equipo presenta el suyo, y vos decidís en cuáles confiar. Si un certificado vence, la conexión puede cortarse.

[LUCÍA|es-AR] Así que anotá las fechas de vencimiento. Un certificado vencido un domingo a la madrugada es una forma muy tonta de perder datos.

[LUCÍA|es-AR] Tercer protocolo: PROFINET. Es Ethernet industrial. Conecta el PLC con las remotas, los variadores y otros equipos de campo, con tiempos muy cortos.

[LUCÍA|es-AR] Un dato clave para los de redes: el tráfico de tiempo real de PROFINET va directo sobre Ethernet, sin IP. Por eso no se rutea entre subredes.

[LUCÍA|es-AR] Así que no podés poner un router en el medio, entre el PLC y sus remotas, y esperar que todo siga andando.

[DIEGO|es-ES] En España se ve mucho PROFINET en las plantas de automoción. Nosotros decimos automoción. Vosotros, en Argentina, soléis decir automotriz.

[LUCÍA|es-AR] Así es: la industria automotriz. Ahora, el dilema. En la oficina, lo primero suele ser la confidencialidad. En la planta, primero está la seguridad de las personas y después la disponibilidad.

[LUCÍA|es-AR] La disponibilidad es que el sistema esté funcionando cuando lo necesitás. Muchos le dicen uptime, en inglés. Una planta vive de la disponibilidad.

[LUCÍA|es-AR] [LENTO] En la planta, una medida de ciberseguridad no puede parar la producción.

[LUCÍA|es-AR] Por ejemplo: si la HMI bloquea al operario después de tres contraseñas mal puestas, quizá no pueda detener algo urgente. Lo que en la oficina es normal, acá puede ser peligroso.

[LUCÍA|es-AR] Otro ejemplo: un antivirus que se actualiza solo y reinicia la estación en pleno turno. Protege, sí, pero puede dejarte sin control de la línea.

[LUCÍA|es-AR] Un último ejemplo: actualizar el firmware de un PLC. La versión nueva corrige una falla de seguridad, pero hay que detener el equipo para instalarla.

[LUCÍA|es-AR] Ahí no alcanza con decir que es urgente. Hay que explicar qué riesgo corrige, cuánto dura la parada y cómo volvemos atrás si algo sale mal.

[LUCÍA|es-AR] Para dar matices usamos varias frases. Por un lado, por otro lado. Es cierto que, pero. No se trata de elegir, sino de equilibrar.

[DIEGO|es-ES] Yo suelo decirlo así: una cosa no quita la otra. Quiere decir que las dos pueden convivir. Lo he dicho en más de una reunión difícil.

[LUCÍA|es-AR] Esa frase la usamos también. Y fijate: Diego dijo lo he dicho. Nosotros, para lo que ya pasó, diríamos casi siempre lo dije.

[LUCÍA|es-AR] Y una pregunta que ordena cualquier discusión: ¿qué pasa si esto falla? Preguntalo por el equipo y preguntalo también por la medida de seguridad.

[LUCÍA|es-AR] Si el firewall falla y corta todo, la línea para. Si falla y deja pasar todo, la línea sigue, pero queda expuesta. Cada caso se decide con la gente de producción.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Queremos que el historiador lea datos de unos equipos viejos que hablan Modbus. Martín y yo no estamos del todo de acuerdo, y Diego da su opinión.

[MARTÍN|es-AR] Lucía, el medidor de energía solo habla Modbus TCP. Lo conecto a la red y que el historiador lo lea. Es media hora de trabajo.

[LUCÍA|es-AR] Esperá. Si lo conectás así, ¿quién más le puede hablar?

[MARTÍN|es-AR] Cualquiera que esté en esa VLAN. Pero son las máquinas de la línea, nada raro.

[LUCÍA|es-AR] Hoy sí. Mañana alguien enchufa una notebook y puede escribir registros sin que nadie le pida una contraseña.

[MARTÍN|es-AR] Es un medidor, no una prensa. Si alguien le escribe, no se lastima nadie.

[LUCÍA|es-AR] Tenés un punto. Pero el mismo switch lleva el tráfico del PLC de la prensa. Ese sí me preocupa.

[MARTÍN|es-AR] ¿Y qué proponés? ¿Un firewall en el medio de todo? Si falla, paramos la línea.

[LUCÍA|es-AR] En el medio de la línea, no. Pondría el medidor en otra VLAN y dejaría que solo el historiador lo lea por el puerto quinientos dos.

[MARTÍN|es-AR] Así el PLC no pasa por el firewall.

[LUCÍA|es-AR] Exacto. El control sigue como está y lo único filtrado es la lectura de datos.

[MARTÍN|es-AR] ¿Y quién mantiene esa regla? Porque después se suma otro equipo y nadie se acuerda.

[LUCÍA|es-AR] La documento yo: origen, destino, puerto y para qué sirve. Si alguien pide un cambio, pasa por un ticket.

[MARTÍN|es-AR] Bueno, así sí. Pero probémoslo en la parada del sábado, no un lunes a la mañana.

[LUCÍA|es-AR] De acuerdo. Y si el historiador deja de recibir datos, volvemos a como estaba.

[LUCÍA|es-AR] Diego, ¿cómo lo ves?

[DIEGO|es-ES] Me parece sensato. Nosotros tuvimos un caso parecido y pusimos una pasarela que solo permitía leer. Nadie podía escribir en los registros.

[MARTÍN|es-AR] ¿Y la pasarela no es un equipo más que se puede romper?

[DIEGO|es-ES] Claro que sí. Pero si se rompe, perdéis datos de energía, no la producción. Una cosa no quita la otra.

[LUCÍA|es-AR] Estoy de acuerdo. Y el historiador, ¿con qué habla hacia arriba?

[MARTÍN|es-AR] Con OPC UA. Lo dejamos en modo ninguno para probar.

[LUCÍA|es-AR] Para probar está bien, pero antes de producción lo pasamos a firmar y cifrar. Anotalo en el pedido de cambio.

[MARTÍN|es-AR] Dale. Lo anoto con fecha, porque lo provisorio suele quedarse para siempre.

[DIEGO|es-ES] Eso, ponedle fecha. Y si no llegáis, avisadme y lo hablamos.

[LUCÍA|es-AR] Repasemos cuatro cosas. La primera: tenés un punto. Es una forma de reconocer que el otro tiene algo de razón, sin darle toda la razón.

[LUCÍA|es-AR] La segunda: pondría y dejaría. El condicional suaviza la propuesta. No estoy ordenando, estoy sugiriendo.

[LUCÍA|es-AR] La tercera: sin que nadie le pida una contraseña. Después de sin que va siempre el subjuntivo.

[LUCÍA|es-AR] Y la cuarta: Martín dijo no se lastima nadie. Lastimarse es hacerse daño. En una planta se usa para hablar de accidentes.

[NARRADOR|pt-BR] Um aviso sobre a máquina que Martín citou. Em espanhol, a prensa de fábrica e a imprensa têm o mesmo nome. Aqui, o contexto resolve: é a máquina.

[LUCÍA|es-AR] Escuchá otra vez cómo proponemos una solución intermedia.

[MARTÍN|es-AR] ¿Y qué proponés? ¿Un firewall en el medio de todo? Si falla, paramos la línea.

[LUCÍA|es-AR] En el medio de la línea, no. Pondría el medidor en otra VLAN y dejaría que solo el historiador lo lea por el puerto quinientos dos.

[MARTÍN|es-AR] Así el PLC no pasa por el firewall.

[LUCÍA|es-AR] Exacto. El control sigue como está y lo único filtrado es la lectura de datos.

[LUCÍA|es-AR] Fijate que nadie dijo no de entrada. Primero preguntamos quién puede hablarle al equipo, y recién después buscamos dónde poner el control.

[LUCÍA|es-AR] Fijate también en el final. Quedaron tres cosas concretas: separar el medidor, dejar solo al historiador y cambiar el modo de OPC UA antes de producción.

[LUCÍA|es-AR] Cuando cierres una discusión así, repetí los acuerdos en voz alta. Podés empezar con entonces quedamos en esto.

[LUCÍA|es-AR] [LENTO] Entonces, quedamos en esto.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca a vos. Ocho frases para discutir protocolos y riesgos. Primero despacio, después a velocidad normal.

[LUCÍA|es-AR] Frase uno. El límite de Modbus.

[LUCÍA|es-AR] [LENTO] Modbus clásico no pide contraseña ni cifra los datos.

[PAUSA 6s]

[LUCÍA|es-AR] Modbus clásico no pide contraseña ni cifra los datos.

[PAUSA 6s]

[LUCÍA|es-AR] Frase dos. OPC UA.

[LUCÍA|es-AR] [LENTO] Hay que revisar qué modo de seguridad está activado.

[PAUSA 6s]

[LUCÍA|es-AR] Hay que revisar qué modo de seguridad está activado.

[PAUSA 6s]

[LUCÍA|es-AR] Frase tres. PROFINET.

[LUCÍA|es-AR] [LENTO] El tráfico de tiempo real no se rutea entre subredes.

[PAUSA 6s]

[LUCÍA|es-AR] El tráfico de tiempo real no se rutea entre subredes.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cuatro. La prioridad.

[LUCÍA|es-AR] [LENTO] En la planta, primero están las personas y después la disponibilidad.

[PAUSA 7s]

[LUCÍA|es-AR] En la planta, primero están las personas y después la disponibilidad.

[PAUSA 7s]

[LUCÍA|es-AR] Frase cinco. Reconocer al otro.

[LUCÍA|es-AR] [LENTO] Tenés un punto, pero me preocupa el PLC de la prensa.

[PAUSA 6s]

[LUCÍA|es-AR] Tenés un punto, pero me preocupa el PLC de la prensa.

[PAUSA 6s]

[LUCÍA|es-AR] Frase seis. Proponer.

[LUCÍA|es-AR] [LENTO] Pondría el medidor en otra VLAN, solo para lectura.

[PAUSA 6s]

[LUCÍA|es-AR] Pondría el medidor en otra VLAN, solo para lectura.

[PAUSA 6s]

[LUCÍA|es-AR] Frase siete. El equilibrio.

[LUCÍA|es-AR] [LENTO] No se trata de elegir, sino de equilibrar.

[PAUSA 5s]

[LUCÍA|es-AR] No se trata de elegir, sino de equilibrar.

[PAUSA 5s]

[LUCÍA|es-AR] Frase ocho, la última. Depende.

[LUCÍA|es-AR] [LENTO] Depende de cuánto cueste parar la línea.

[PAUSA 5s]

[LUCÍA|es-AR] Depende de cuánto cueste parar la línea.

[PAUSA 5s]

[LUCÍA|es-AR] Muy bien. Las frases cinco y seis juntas te sirven para disentir sin romper la reunión.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos. Respondé en voz alta en la pausa y después escuchá una respuesta posible.

[LUCÍA|es-AR] Desafío uno. Un gerente te pregunta por qué Modbus es riesgoso. Explicalo en una frase simple.

[PAUSA 7s]

[LUCÍA|es-AR] Porque no pregunta quién sos: si llegás al equipo, podés leer y escribir.

[LUCÍA|es-AR] Desafío dos. Un colega quiere activar un control que puede parar la línea. Mostrá que entendés, pero pedí cuidado.

[PAUSA 7s]

[LUCÍA|es-AR] Entiendo la idea, pero antes la probaría en una parada programada.

[LUCÍA|es-AR] Desafío tres. Te preguntan si conviene cifrar todo de inmediato. Respondé con depende.

[PAUSA 7s]

[LUCÍA|es-AR] Depende de si los equipos lo soportan y de cuánto cueste el cambio.

[DIEGO|es-ES] Nosotros diríamos igual, depende de si los equipos lo admiten. Admitir y soportar, en este caso, quieren decir lo mismo.

[LUCÍA|es-AR] Resumen de hoy. Modbus es simple y no autentica. OPC UA puede ser seguro, si lo configurás. PROFINET es Ethernet de tiempo real, y ese tráfico no se rutea.

[LUCÍA|es-AR] Y en la planta se protege sin parar: primero las personas, después la disponibilidad, y los controles puestos donde no rompan el proceso.

[LUCÍA|es-AR] Antes de la próxima, pensá en un equipo de tu trabajo y preguntate quién puede hablarle hoy. Si no lo sabés, ya tenés la primera tarea.

[LUCÍA|es-AR] En la próxima clase hablamos de equipos viejos: cómo endurecerlos y cómo cambiar algo en una estación de ingeniería sin sustos. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau! Yo me voy a ver ese medidor.

[DIEGO|es-ES] ¡Hasta luego!
