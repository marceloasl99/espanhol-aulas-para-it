# Aula 105 — Identidad y acceso: SSO, MFA y chau a las contraseñas compartidas

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! Esta es la clase ciento cinco. La vez pasada dijimos que cada acceso se verifica. Pero para verificar a alguien, primero hay que saber quién es.

[LUCÍA|es-AR] De eso se ocupa la gestión de identidades y accesos. En las reuniones vas a escuchar la sigla IAM.

[LUCÍA|es-AR] Hoy vamos a explicar cuatro cosas. El inicio de sesión único, el segundo factor, dos protocolos con nombres raros y el problema más común de la fábrica: la contraseña que saben todos.

[LUCÍA|es-AR] Empecemos por dos palabras que suenan parecidas. Autenticar es comprobar que sos quien decís ser. Autorizar es decidir qué podés hacer una vez adentro.

[LUCÍA|es-AR] Primero te autenticás y después se revisa si estás autorizado. Un visitante puede identificarse perfectamente y, aun así, no tener permiso para entrar a la sala de control.

[NARRADOR|pt-BR] Na Argentina, no dia a dia, a senha costuma ser chamada de "clave". "Contraseña" também se usa, sobretudo em telas e documentos.

[LUCÍA|es-AR] Un ejemplo de todos los días. En un hotel, mostrás el documento en la recepción: eso es autenticarte. La tarjeta que te dan abre tu habitación y no las demás: eso es autorización.

[LUCÍA|es-AR] En los sistemas pasa igual. La identidad es una sola, pero los permisos dependen del rol. El operador opera, el de mantenimiento configura y el auditor solamente mira.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] El inicio de sesión único, o SSO, significa que te identificás una vez y entrás a varias aplicaciones sin volver a escribir la clave en cada una.

[LUCÍA|es-AR] La gran ventaja es que hay un solo lugar donde crear, cambiar y dar de baja cuentas. Si alguien se va de la empresa, se corta todo desde ahí.

[LUCÍA|es-AR] La contracara es que esa cuenta vale mucho. Por eso el inicio único casi siempre va acompañado de un segundo factor.

[LUCÍA|es-AR] La autenticación multifactor, o MFA, combina pruebas de distinto tipo. Algo que sabés, como una clave. Algo que tenés, como un celular o una tarjeta. Y algo que sos, como la huella.

[LUCÍA|es-AR] Ojo: dos claves no son dos factores. Las dos son algo que sabés. Para que sea multifactor, tienen que ser de tipos distintos.

[LUCÍA|es-AR] Vamos a los protocolos. SAML y OIDC sirven para que una aplicación confíe en un sistema central de identidad, sin recibir tu contraseña.

[LUCÍA|es-AR] Ese sistema central se llama proveedor de identidad. La aplicación le pregunta: ¿quién es esta persona? Y el proveedor le contesta con un mensaje firmado.

[LUCÍA|es-AR] En SAML, ese mensaje es un documento en formato XML y se llama aserción. Es muy común en aplicaciones de empresa, sobre todo las que ya tienen sus años.

[LUCÍA|es-AR] OIDC se apoya en otro protocolo, OAuth dos punto cero, y usa un token de identidad. Es más liviano y muy usado en aplicaciones web y móviles nuevas.

[LUCÍA|es-AR] Una forma corta de recordarlo: OAuth sirve para dar permisos y OIDC le agrega la identidad. Para explicarlo a la dirección, alcanza con decir que la aplicación nunca ve tu clave.

[DIEGO|es-ES] En España hablamos de proveedor de identidad igual. Lo que vais a oír mucho es la palabra contraseña. Y os diría: no escribáis la contraseña en un papel.

[LUCÍA|es-AR] Nosotros diríamos: no escriban la clave en un papel. Y a un compañero: no anotes la clave en un papel.

[LUCÍA|es-AR] Una advertencia sobre el segundo factor en planta. En muchos sectores no se puede usar el celular, y con guantes puestos es muy incómodo. Ahí conviene una tarjeta o una llave física.

[LUCÍA|es-AR] También existen las cuentas de servicio, que usan los programas para hablar entre sí. No tienen una persona delante, pero igual necesitan un responsable.

[LUCÍA|es-AR] Esas claves no se comparten por chat ni se dejan escritas en un archivo. Se guardan en la bóveda que vimos con los proveedores.

[LUCÍA|es-AR] Ahora, la fábrica. En muchas salas de control hay un usuario que se llama operador, con una clave que conocen todos los turnos, incluso gente que ya se fue.

[LUCÍA|es-AR] El problema principal es la trazabilidad. Si alguien cambia un parámetro, el registro dice operador. ¿Cuál de los veinte operadores? No hay forma de saberlo.

[LUCÍA|es-AR] La solución tiene que ser rápida, porque el operador tiene guantes, está apurado y comparte la pantalla. Una opción muy usada es identificarse con la tarjeta de la empresa y un PIN corto.

[LUCÍA|es-AR] Así cada acción queda con nombre, y cambiar de usuario lleva pocos segundos. La pantalla puede seguir mostrando el proceso aunque nadie haya iniciado sesión.

[LUCÍA|es-AR] Y un consejo para presentar este cambio. No lo vendas como un control más. Presentalo como una forma de proteger al operador.

[LUCÍA|es-AR] Porque con una cuenta propia, nadie le puede echar la culpa de algo que hizo otro turno. Ese argumento suele convencer más que cualquier norma.

[LUCÍA|es-AR] Y empezá por una sola sala. Medí cuánto tarda un operador en identificarse, escuchá las quejas y corregí antes de seguir con las demás.

[LUCÍA|es-AR] Si identificarse lleva más tiempo que escribir la clave compartida, van a buscar un atajo. Y con razón.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Son las dos de la tarde, cambio de turno. Estoy con Martín en la sala de control y veo un papelito pegado en el monitor. Después llamamos a Diego.

[LUCÍA|es-AR] Martín, ¿eso que está pegado en el monitor es lo que me imagino?

[MARTÍN|es-AR] Sí, la clave de operador. Ya sé, no me digas nada.

[LUCÍA|es-AR] No vengo a retarte. Quiero entender. ¿Por qué está ahí?

[MARTÍN|es-AR] Porque la pantalla se bloquea a los cinco minutos. Si salta una alarma y el que está no se acuerda de la clave, perdemos tiempo.

[LUCÍA|es-AR] Tiene sentido. Entonces el problema no es la gente, es que el bloqueo no está pensado para una sala de control.

[MARTÍN|es-AR] Exacto. Si me sacás el papel y dejás el bloqueo, mañana hay otro papel.

[LUCÍA|es-AR] Te propongo algo. La pantalla del proceso no se bloquea nunca para mirar. Para cambiar un parámetro, cada uno pasa su tarjeta y pone un PIN.

[MARTÍN|es-AR] ¿Y para reconocer una alarma?

[LUCÍA|es-AR] Lo decidimos con la jefa de turno. Yo dejaría las acciones de emergencia siempre disponibles y pediría identificación para los cambios.

[MARTÍN|es-AR] Eso me gusta. ¿Y si alguien se olvida la tarjeta?

[LUCÍA|es-AR] Hay una cuenta de emergencia en un sobre cerrado. Si se abre, queda anotado quién, cuándo y por qué, y se cambia la clave.

[MARTÍN|es-AR] La pantalla vieja de calderas no acepta usuarios. Tiene una sola clave y punto.

[LUCÍA|es-AR] En esa no podemos hacer magia. Controlamos quién entra a la sala, anotamos el turno y cambiamos la clave cuando alguien se va.

[MARTÍN|es-AR] Ahí atiende Diego.

[DIEGO|es-ES] Hola, ¿qué tal? He oído que habéis encontrado el famoso papelito.

[LUCÍA|es-AR] El mismo. Estamos diseñando el acceso con tarjeta. ¿Ustedes cómo conectaron las aplicaciones de oficina?

[DIEGO|es-ES] Casi todo va con inicio de sesión único. La aplicación de mantenimiento usa SAML y el portal nuevo, OIDC. Os paso la guía.

[MARTÍN|es-AR] ¿Y en la planta usan lo mismo?

[DIEGO|es-ES] No. En la planta tenemos un directorio separado. Si la oficina se queda sin servicio, la fábrica tiene que poder seguir entrando.

[LUCÍA|es-AR] Esa es una buena decisión. Nosotros vamos a hacer lo mismo, con el directorio de planta dentro de la zona industrial.

[DIEGO|es-ES] Perfecto. Y tirad ese papel antes de que lo vea un auditor.

[MARTÍN|es-AR] Lo tiro el día que funcionen las tarjetas, no antes.

[MARTÍN|es-AR] Una duda más. Con el ingreso por tarjeta, ¿qué pasa con la gente que entra a trabajar por una semana?

[LUCÍA|es-AR] Se le da una cuenta propia con fecha de vencimiento. Cuando llega ese día, la cuenta se desactiva sola.

[DIEGO|es-ES] Nosotros la creamos desde recursos humanos. Cuando alguien entra, ya tiene su usuario, y cuando se marcha, se cierra el mismo día.

[LUCÍA|es-AR] Eso es lo ideal. Que el alta y la baja salgan de un solo lugar, y que nadie tenga que acordarse.

[MARTÍN|es-AR] ¿Y quién revisa que los permisos sigan teniendo sentido?

[LUCÍA|es-AR] Cada jefe, dos veces por año. Le mandamos la lista de su gente y confirma quién necesita qué. El que cambió de puesto no se lleva los permisos viejos.

[LUCÍA|es-AR] Repasemos cuatro cosas. La primera: "no vengo a retarte". En Argentina, retar es llamar la atención, reprender. Con eso bajás la tensión antes de preguntar.

[LUCÍA|es-AR] La segunda: "saltar una alarma". Las alarmas saltan. También vas a escuchar que suenan o que se disparan.

[LUCÍA|es-AR] La tercera: "y punto". Martín la usó para decir que no hay otra opción.

[LUCÍA|es-AR] La cuarta: "antes de que lo vea un auditor". Después de "antes de que" va el subjuntivo. "Aunque" también lo lleva cuando hablamos de algo que puede pasar o no: "aunque nadie haya iniciado sesión".

[NARRADOR|pt-BR] Atenção ao verbo "retar". Na Espanha, ele quer dizer desafiar. Na Argentina, no dia a dia, quer dizer dar uma bronca.

[LUCÍA|es-AR] Y ahora escuchá otra vez cómo se abre la conversación sin acusar a nadie.

[LUCÍA|es-AR] No vengo a retarte. Quiero entender. ¿Por qué está ahí?

[MARTÍN|es-AR] Porque la pantalla se bloquea a los cinco minutos. Si salta una alarma y el que está no se acuerda de la clave, perdemos tiempo.

[LUCÍA|es-AR] Tiene sentido. Entonces el problema no es la gente, es que el bloqueo no está pensado para una sala de control.

[LUCÍA|es-AR] Fijate en el orden que usé. Primero pregunté el motivo, después reconocí que tenía sentido y recién entonces propuse un cambio.

[LUCÍA|es-AR] Si empezás por el reto, la gente esconde el papel. Si empezás por la pregunta, te muestra dónde más hay uno.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca. Ocho frases para hablar de identidad con claridad. Repetí en cada pausa.

[LUCÍA|es-AR] Frase uno. Las dos palabras.

[LUCÍA|es-AR] [LENTO] Primero te autenticás y después se revisa qué podés hacer.

[PAUSA 6s]

[LUCÍA|es-AR] Primero te autenticás y después se revisa qué podés hacer.

[PAUSA 6s]

[LUCÍA|es-AR] Frase dos. El inicio único.

[LUCÍA|es-AR] [LENTO] Con el inicio de sesión único, entrás una vez y usás varias aplicaciones.

[PAUSA 6s]

[LUCÍA|es-AR] Con el inicio de sesión único, entrás una vez y usás varias aplicaciones.

[PAUSA 6s]

[LUCÍA|es-AR] Frase tres. Los factores.

[LUCÍA|es-AR] [LENTO] Dos claves no son dos factores.

[PAUSA 4s]

[LUCÍA|es-AR] Dos claves no son dos factores.

[PAUSA 4s]

[LUCÍA|es-AR] Frase cuatro. Los protocolos.

[LUCÍA|es-AR] [LENTO] La aplicación confía en el proveedor de identidad y nunca ve tu clave.

[PAUSA 6s]

[LUCÍA|es-AR] La aplicación confía en el proveedor de identidad y nunca ve tu clave.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cinco. El problema.

[LUCÍA|es-AR] [LENTO] Con una cuenta compartida no sabemos quién hizo el cambio.

[PAUSA 6s]

[LUCÍA|es-AR] Con una cuenta compartida no sabemos quién hizo el cambio.

[PAUSA 6s]

[LUCÍA|es-AR] Frase seis. La propuesta.

[LUCÍA|es-AR] [LENTO] Cada operador se identifica con su tarjeta y un PIN.

[PAUSA 5s]

[LUCÍA|es-AR] Cada operador se identifica con su tarjeta y un PIN.

[PAUSA 5s]

[LUCÍA|es-AR] Frase siete. Sin retar a nadie.

[LUCÍA|es-AR] [LENTO] No vengo a retarte, quiero entender cómo trabajan.

[PAUSA 5s]

[LUCÍA|es-AR] No vengo a retarte, quiero entender cómo trabajan.

[PAUSA 5s]

[LUCÍA|es-AR] Frase ocho. La emergencia.

[LUCÍA|es-AR] [LENTO] Las acciones de emergencia tienen que estar siempre disponibles.

[PAUSA 5s]

[LUCÍA|es-AR] Las acciones de emergencia tienen que estar siempre disponibles.

[PAUSA 5s]

[LUCÍA|es-AR] Muy bien. La frase siete abre puertas: la gente te cuenta la verdad cuando no se siente juzgada.

[LUCÍA|es-AR] Antes de los desafíos, pensá en tu propio trabajo: ¿hay alguna cuenta que usen varias personas? Probá decirlo en voz alta con la frase cinco.

[LUCÍA|es-AR] Y otra práctica útil: explicá en voz alta, como si hablaras con tu jefe, la diferencia entre autenticar y autorizar. Si te sale en dos frases, ya la tenés.

[LUCÍA|es-AR] Después sumá un ejemplo de tu planta. Un ejemplo propio vale más que cualquier definición de manual.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos. Respondé en la pausa y compará.

[LUCÍA|es-AR] Desafío uno. Un director te pregunta qué gana la empresa con el inicio de sesión único. Contestale en una frase.

[PAUSA 8s]

[LUCÍA|es-AR] Las cuentas se crean y se dan de baja en un solo lugar.

[LUCÍA|es-AR] Desafío dos. Un operador dice que compartir la clave es más rápido. Explicale el problema.

[PAUSA 8s]

[LUCÍA|es-AR] Es rápido, pero si hay un error no sabemos quién hizo qué. Con la tarjeta va a ser igual de rápido.

[LUCÍA|es-AR] Desafío tres. Pedile a Martín que no anote la clave en un papel.

[PAUSA 6s]

[LUCÍA|es-AR] Martín, no anotes la clave en un papel, por favor.

[DIEGO|es-ES] En España diríamos: Martín, no apuntes la contraseña en un papel, por favor.

[LUCÍA|es-AR] Resumen. Autenticar no es autorizar. Un inicio único con segundo factor ordena las cuentas, SAML y OIDC evitan repartir claves y en la fábrica cada acción tiene que llevar nombre, sin frenar la emergencia.

[LUCÍA|es-AR] En la próxima clase hablamos de auditorías y evaluaciones: cómo hacer preguntas técnicas difíciles con diplomacia y sin que nadie se sienta atacado. ¡Nos vemos!

[LUCÍA|es-AR] Gracias por acompañarme, y que tengas un muy buen día.

[MARTÍN|es-AR] ¡Chau! Voy a pedir las tarjetas.

[DIEGO|es-ES] ¡Hasta la próxima!
