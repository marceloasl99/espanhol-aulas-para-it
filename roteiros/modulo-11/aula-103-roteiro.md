# Aula 103 — Acceso remoto seguro y PAM: proveedores externos sin frenar la operación

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! Esta es la clase ciento tres. La vez pasada armamos el inventario y pusimos un sensor a escuchar. Y en casi todas las plantas, el sensor muestra lo mismo: gente de afuera que se conecta.

[LUCÍA|es-AR] Son los proveedores que dan soporte a las máquinas. Los necesitamos, porque muchas veces solo ellos saben arreglarlas. El problema no es que entren, sino cómo entran.

[LUCÍA|es-AR] Hoy vamos a hablar de acceso remoto seguro y de gestión de accesos privilegiados. En las reuniones vas a escuchar las siglas SRA y PAM.

[LUCÍA|es-AR] La primera es la puerta controlada para conectarse desde afuera. La segunda es el control de las cuentas que pueden hacer cambios importantes: administradores, ingeniería, proveedores.

[LUCÍA|es-AR] Y el desafío del día es decirlo sin sonar como el que traba todo. La meta es que entre la persona correcta, al equipo correcto, en el momento correcto, y que quede registro.

[NARRADOR|pt-BR] O verbo "trabar", no espanhol da Argentina, é o nosso atrapalhar ou emperrar. Quem "traba todo" é aquela área que segura tudo.

[LUCÍA|es-AR] Un detalle sobre la palabra privilegiado. No tiene que ver con un premio. Una cuenta privilegiada es la que puede cambiar configuraciones, crear usuarios o borrar registros.

[LUCÍA|es-AR] Y por eso es la que más le interesa a un atacante. Con una sola cuenta de esas, puede hacer casi cualquier cosa sin llamar la atención.

[LUCÍA|es-AR] Entonces la regla de trabajo es el mínimo privilegio, que ya vimos: cada uno tiene solo lo que necesita y solo durante el tiempo que lo necesita.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Empecemos por lo que suele haber y no queremos. Una VPN que deja al proveedor parado dentro de toda la red de planta. Un programa de escritorio remoto que quedó instalado. Un módem que nadie controla.

[LUCÍA|es-AR] Y una clave compartida que conocen cinco personas del proveedor, incluidas dos que ya no trabajan ahí. Suena exagerado, pero pasa.

[LUCÍA|es-AR] Ahora, lo que sí queremos. Primero, cada persona del proveedor tiene su propia cuenta. Nada de usuarios genéricos.

[LUCÍA|es-AR] Segundo, la conexión pide un segundo factor. Además de la clave, un código en el celular, por ejemplo.

[LUCÍA|es-AR] Tercero, el proveedor no llega directo al PLC. Entra a un servidor de salto en la DMZ, y desde ahí llega solo al equipo que tiene que atender.

[LUCÍA|es-AR] Cuarto, el acceso es a pedido y con vencimiento. Se habilita para una ventana, por ejemplo de dos horas, y después se cierra solo.

[LUCÍA|es-AR] Quinto, alguien de la planta aprueba la conexión, porque es quien sabe si la máquina está produciendo o parada.

[LUCÍA|es-AR] Sexto, la sesión se graba y se puede cortar. Si algo raro pasa, apretás un botón y el proveedor queda desconectado.

[LUCÍA|es-AR] Una herramienta de PAM además puede guardar las claves en una bóveda. El proveedor entra sin ver la contraseña, y la clave se puede cambiar después de cada uso.

[LUCÍA|es-AR] También conviene pedirle al proveedor una cosa por contrato: que avise cuando una persona de su equipo se va, para dar de baja la cuenta ese mismo día.

[LUCÍA|es-AR] Y cada tanto, una revisión. Se toma la lista de cuentas de proveedores y se pregunta, una por una: ¿quién es, para qué entra y cuándo entró por última vez?

[LUCÍA|es-AR] Si nadie sabe contestar, esa cuenta se desactiva. Si alguien la necesitaba, va a aparecer, y entonces se da de alta bien, con nombre y apellido.

[DIEGO|es-ES] En España lo explicamos igual: el proveedor no tiene que saber la contraseña. Vosotros le abrís la sesión, la grabáis y, cuando termina, se cierra.

[LUCÍA|es-AR] Acá, con ustedes, diríamos: ustedes le abren la sesión, la graban y, cuando termina, se cierra.

[NARRADOR|pt-BR] "Bóveda" é o cofre, no sentido de caixa-forte digital. É o termo usado para o cofre de senhas.

[LUCÍA|es-AR] Un punto clave para no frenar la operación: el acceso de emergencia. Tiene que existir un camino rápido, documentado, para cuando la línea está parada a las tres de la mañana.

[LUCÍA|es-AR] Ese camino tiene menos pasos antes, pero más control después. Se avisa, se graba y al día siguiente se revisa.

[LUCÍA|es-AR] Fijate estas formas de decirlo. En lugar de "está prohibido conectarse", decí "te conectás por este camino, que es rápido y queda registrado".

[LUCÍA|es-AR] Otra: en lugar de "esto es por seguridad", que no explica nada, decí qué pasaría sin el control. Por ejemplo: sin la aprobación, alguien podría reiniciar la máquina en plena producción.

[LUCÍA|es-AR] La gente de planta entiende muy bien ese riesgo, porque es el suyo. Cuando ve que el control también la protege, deja de buscar atajos.

[DIEGO|es-ES] Y a mí me funciona mucho decir: no os estamos vigilando, os estamos protegiendo. Si pasa algo, la grabación demuestra lo que habéis hecho.

[LUCÍA|es-AR] Y una aclaración para cuando prepares la reunión. No hace falta cambiar todo de un día para el otro. Podés empezar por el proveedor que más se conecta.

[LUCÍA|es-AR] Lo probás durante un mes, juntás las quejas, corregís lo que molesta y recién después sumás a los demás.

[LUCÍA|es-AR] Así, cuando llegues a la reunión de dirección, no vas con una promesa. Vas con un caso que ya funciona en tu propia planta.

[LUCÍA|es-AR] Una frase para proponerlo: empecemos con un proveedor, midamos cuánto tarda cada conexión y, si funciona, lo extendemos.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Es viernes a la noche. Martín está de guardia en la planta, una llenadora dejó de andar y el técnico del proveedor está en otra provincia. Yo estoy en mi casa con la notebook.

[MARTÍN|es-AR] Lucía, perdoná la hora. La llenadora está clavada y necesito que entre el técnico del fabricante ya.

[LUCÍA|es-AR] Dale, sin problema. ¿Ya tiene usuario en el sistema de acceso remoto?

[MARTÍN|es-AR] No sé. Él dice que siempre entró con la clave de la VPN que le dieron hace años.

[LUCÍA|es-AR] Esa VPN la dimos de baja el mes pasado. Pero no te preocupes, que hay un procedimiento de emergencia.

[MARTÍN|es-AR] Lucía, cada minuto son botellas que no salen. No me hagas llenar un formulario de tres páginas.

[LUCÍA|es-AR] No hace falta. Mandame el nombre del técnico, su correo y el número del ticket. En diez minutos tiene la cuenta.

[MARTÍN|es-AR] Te los paso. ¿Y va a poder entrar a todo?

[LUCÍA|es-AR] No, solo a la estación de la llenadora. Desde ahí llega al PLC de esa máquina y a nada más.

[MARTÍN|es-AR] ¿Y la clave de ingeniería?

[LUCÍA|es-AR] No se la doy. El sistema la pone por él. Así no queda en un chat ni en un papelito.

[MARTÍN|es-AR] Bueno. ¿Yo tengo que hacer algo?

[LUCÍA|es-AR] Sí. Quedate al lado de la máquina y aprobá la conexión desde el celular. Si el técnico va a cambiar algo, que te avise antes.

[MARTÍN|es-AR] Me llegó el pedido. Aprobado. Ya está adentro.

[LUCÍA|es-AR] Perfecto. La ventana dura dos horas. Si necesita más, la extendemos, pero me avisás.

[MARTÍN|es-AR] Dice que era un parámetro que se había perdido. Ya arrancó la llenadora.

[LUCÍA|es-AR] ¡Buenísimo! Pedile que anote qué cambió. El lunes actualizamos el respaldo del programa.

[MARTÍN|es-AR] ¿Sabés qué? Pensé que iba a tardar una hora. Tardamos menos que con la VPN vieja.

[LUCÍA|es-AR] Esa es la idea. El lunes le cuento a Diego, que quiere implementar lo mismo en Madrid.

[LUCÍA|es-AR] Ya es lunes. Le conté todo a Diego y ahora nos llama desde Madrid.

[DIEGO|es-ES] Pues ya he leído el registro. Me gusta que hayáis cortado la sesión al terminar. En nuestra planta algunos proveedores dejan la sesión abierta todo el fin de semana.

[LUCÍA|es-AR] Ponele un tiempo máximo a la sesión y cortala cuando no haya actividad. Con eso se arregla casi todo.

[DIEGO|es-ES] Lo haremos. Mándame la configuración cuando puedas y la comparo con la nuestra.

[MARTÍN|es-AR] Yo agregaría una cosa al procedimiento. El viernes no sabía a quién llamar primero. Tardé cinco minutos buscando tu número.

[LUCÍA|es-AR] Buen punto. Ponemos el teléfono de la guardia impreso en el tablero de cada línea, con los tres datos que hay que mandar.

[DIEGO|es-ES] Y apuntad también quién aprueba si el de guardia no contesta. Un procedimiento que depende de una sola persona se rompe el primer sábado.

[MARTÍN|es-AR] Que apruebe el jefe de turno. Él siempre está en la planta.

[LUCÍA|es-AR] Perfecto. Guardia de sistemas como primera opción y jefe de turno como respaldo. Lo escribo hoy y lo probamos el mes que viene.

[LUCÍA|es-AR] Repasemos cuatro cosas. La primera: "la llenadora está clavada". Una máquina clavada es una máquina trabada, que no avanza. Es muy coloquial.

[LUCÍA|es-AR] La segunda: "dar de baja". Dar de baja una cuenta o un servicio es eliminarlo o dejarlo sin efecto. Lo contrario es dar de alta.

[LUCÍA|es-AR] La tercera: "no me hagas llenar un formulario". Es un reclamo directo, típico de alguien apurado. No te ofendas y respondé con una solución.

[LUCÍA|es-AR] La cuarta: "que te avise antes". Con "que" y subjuntivo pasás un pedido para una tercera persona.

[NARRADOR|pt-BR] Reforçando a segunda expressão: "dar de baja" é desativar ou cancelar, e "dar de alta" é criar ou cadastrar. Em espanhol, como em português, também se fala em alta no hospital. O contexto esclarece.

[LUCÍA|es-AR] Y fijate cómo contesté el reclamo de Martín: primero le dije que no hacía falta, y enseguida le pedí tres datos concretos. Nada de sermones.

[MARTÍN|es-AR] Ahora escuchá otra vez cómo se lo pedí a Lucía el viernes. Así suena un colega apurado.

[MARTÍN|es-AR] Lucía, cada minuto son botellas que no salen. No me hagas llenar un formulario de tres páginas.

[LUCÍA|es-AR] No hace falta. Mandame el nombre del técnico, su correo y el número del ticket. En diez minutos tiene la cuenta.

[LUCÍA|es-AR] Una última observación sobre el diálogo. Martín no quería saltearse ningún control: quería que la máquina arrancara. Si el camino seguro es rápido, la gente lo usa.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca. Ocho frases para hablar con proveedores y con la gente de planta. Repetí en cada pausa.

[LUCÍA|es-AR] Frase uno. La regla principal.

[LUCÍA|es-AR] [LENTO] Cada persona entra con su propia cuenta y un segundo factor.

[PAUSA 6s]

[LUCÍA|es-AR] Cada persona entra con su propia cuenta y un segundo factor.

[PAUSA 6s]

[LUCÍA|es-AR] Frase dos. El alcance.

[LUCÍA|es-AR] [LENTO] Vas a poder entrar solo al equipo que tenés que atender.

[PAUSA 6s]

[LUCÍA|es-AR] Vas a poder entrar solo al equipo que tenés que atender.

[PAUSA 6s]

[LUCÍA|es-AR] Frase tres. El vencimiento.

[LUCÍA|es-AR] [LENTO] El acceso está habilitado por dos horas y después se cierra solo.

[PAUSA 6s]

[LUCÍA|es-AR] El acceso está habilitado por dos horas y después se cierra solo.

[PAUSA 6s]

[LUCÍA|es-AR] Frase cuatro. La aprobación.

[LUCÍA|es-AR] [LENTO] Alguien de la planta tiene que aprobar la conexión.

[PAUSA 5s]

[LUCÍA|es-AR] Alguien de la planta tiene que aprobar la conexión.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cinco. La sesión grabada.

[LUCÍA|es-AR] [LENTO] La sesión queda grabada y la podemos cortar en cualquier momento.

[PAUSA 6s]

[LUCÍA|es-AR] La sesión queda grabada y la podemos cortar en cualquier momento.

[PAUSA 6s]

[LUCÍA|es-AR] Frase seis. La emergencia.

[LUCÍA|es-AR] [LENTO] Para las urgencias hay un camino rápido que se revisa al día siguiente.

[PAUSA 6s]

[LUCÍA|es-AR] Para las urgencias hay un camino rápido que se revisa al día siguiente.

[PAUSA 6s]

[LUCÍA|es-AR] Frase siete. Dar de baja.

[LUCÍA|es-AR] [LENTO] Hay que dar de baja las cuentas que ya no se usan.

[PAUSA 5s]

[LUCÍA|es-AR] Hay que dar de baja las cuentas que ya no se usan.

[PAUSA 5s]

[LUCÍA|es-AR] Frase ocho. Un pedido al técnico.

[LUCÍA|es-AR] [LENTO] Antes de cambiar algo, avisame, por favor.

[PAUSA 5s]

[LUCÍA|es-AR] Antes de cambiar algo, avisame, por favor.

[PAUSA 5s]

[LUCÍA|es-AR] Muy bien. La frase siete te sirve en cualquier auditoría, porque siempre aparece alguna cuenta olvidada.

[LUCÍA|es-AR] Antes de los desafíos, repasá en tu cabeza el recorrido completo: cuenta propia, segundo factor, aprobación, servidor de salto, equipo puntual, grabación y cierre.

[LUCÍA|es-AR] Si podés contarlo en ese orden y sin mirar apuntes, ya podés explicárselo a cualquier proveedor.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos. Respondé en la pausa y después compará.

[LUCÍA|es-AR] Desafío uno. Un proveedor te pide la contraseña de administrador por mensaje. Decile que no, pero ofrecele una salida.

[PAUSA 8s]

[LUCÍA|es-AR] La contraseña no la mando por mensaje, pero te habilito una sesión en diez minutos.

[LUCÍA|es-AR] Desafío dos. El jefe de planta dice que el control nuevo va a frenar todo. Tranquilizalo.

[PAUSA 8s]

[LUCÍA|es-AR] No se va a frenar nada. Hay un camino rápido para las urgencias.

[LUCÍA|es-AR] Desafío tres. Pedile a Martín que apruebe la conexión desde el celular.

[PAUSA 6s]

[LUCÍA|es-AR] Martín, aprobá la conexión desde el celular, por favor.

[DIEGO|es-ES] Y en España, a un compañero: aprueba la conexión desde el móvil, por favor.

[LUCÍA|es-AR] Resumen. Cuenta propia, segundo factor, acceso a pedido, sesión grabada y un camino de emergencia. Así el proveedor ayuda y la planta sigue tranquila.

[LUCÍA|es-AR] En la próxima clase hablamos de Zero Trust en ambientes industriales: una idea muy de moda, que en planta hay que aplicar con cabeza. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau! Que no te despierte nadie este fin de semana.

[DIEGO|es-ES] ¡Hasta luego!
