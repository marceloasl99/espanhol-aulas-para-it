# Aula 112 — Gobierno de la IA, Shadow AI y uso seguro de asistentes

## Bloco 1 — Conceito do dia

[LUCÍA|es-AR] ¡Hola! ¿Cómo va? Esta es la clase ciento doce. En la anterior hablamos de modelos que vigilan máquinas. Hoy hablamos de otra inteligencia artificial, la que ya está en tu teclado.

[LUCÍA|es-AR] Me refiero a los asistentes que resumen documentos, explican un error, escriben un procedimiento o revisan un pedazo de código. Son muy útiles, y justamente por eso hay que hablar de cómo usarlos.

[LUCÍA|es-AR] El tema tiene tres partes. Primero, el gobierno de la inteligencia artificial: quién decide qué se puede usar. Segundo, la llamada Shadow AI. Y tercero, cómo pedir ayuda a un asistente sin entregar información sensible.

[LUCÍA|es-AR] Shadow AI es el uso de herramientas de inteligencia artificial que la empresa no conoce ni aprobó. No suele haber mala intención. Casi siempre es alguien apurado que quiere terminar antes.

[LUCÍA|es-AR] También se le dice IA en la sombra. Y cuando hablamos de gobierno de la IA, hablamos de las reglas y de los responsables.

[NARRADOR|pt-BR] Nota de vocabulário: a palavra que parece "governo" aqui quer dizer governança, ou seja, as regras e quem responde por elas.

[LUCÍA|es-AR] La regla del día es una estructura para hablar de permisos sin sonar a policía. Se puede, no se puede, y se puede siempre que. La tercera es la más útil.

[LUCÍA|es-AR] Por ejemplo: se puede usar el asistente para resumir un manual público. No se pueden pegar contraseñas. Y se puede analizar un registro de errores, siempre que antes lo anonimices.

[LUCÍA|es-AR] Fijate: después de "siempre que", con este sentido de condición, va el subjuntivo. Siempre que lo anonimices. Siempre que alguien revise la respuesta.

## Bloco 2 — Exemplos e contraste

[LUCÍA|es-AR] Empecemos por la pregunta que conviene hacerse antes de escribir nada: esta información, ¿es pública, interna o confidencial?

[LUCÍA|es-AR] Pública es lo que cualquiera puede encontrar, como un manual publicado. Interna es lo que circula dentro de la empresa. Confidencial es lo que haría daño si saliera.

[LUCÍA|es-AR] En una planta, son confidenciales las contraseñas, los diagramas de red, las direcciones de los equipos, la configuración de un firewall, los programas de los PLC y los datos personales.

[LUCÍA|es-AR] Anonimizar es sacar o reemplazar los datos que identifican algo. En lugar del nombre real del servidor, escribís "servidor A". En lugar de la dirección real, una dirección de ejemplo.

[LUCÍA|es-AR] Anonimizar no es magia. Un diagrama sin nombres puede seguir mostrando cómo está armada tu red. Si la duda es grande, no lo pegues.

[DIEGO|es-ES] En España decimos anonimizar, igual que vosotros. Y yo a mi equipo le digo: no peguéis la configuración en una herramienta que no hayáis revisado.

[LUCÍA|es-AR] Segundo punto: la herramienta. Una herramienta aprobada es la que la empresa evaluó. Conviene saber dónde se guardan los datos, cuánto tiempo y si se usan para entrenar el modelo.

[LUCÍA|es-AR] Esa es una buena pregunta para el proveedor: ¿nuestros datos se usan para entrenar sus modelos? Y otra: ¿podemos pedir que los borren?

[LUCÍA|es-AR] Tercer punto: la respuesta del asistente. Puede sonar muy segura y estar mal. Cuando inventa un dato, un comando o una norma, decimos que alucina.

[LUCÍA|es-AR] Por eso la regla de oro: el asistente escribe un borrador y una persona responde por el resultado. En documentación técnica, se prueba antes de publicar.

[LUCÍA|es-AR] Y hay un riesgo más nuevo: la inyección de instrucciones. Alguien esconde una orden dentro de un correo o de un documento, y el asistente la obedece cuando lo lee.

[LUCÍA|es-AR] Si el asistente solo resume, el daño es limitado. Si además puede mandar correos o tocar sistemas, el daño puede ser serio. Por eso conviene darle los permisos mínimos.

[LUCÍA|es-AR] Por último, el gobierno. Hace falta un responsable, una lista de herramientas aprobadas, una lista de usos permitidos y un canal para pedir algo nuevo.

[LUCÍA|es-AR] Ese canal es importante. Si decís que no a todo, la gente no deja de usar estas herramientas. Las usa a escondidas, y vos te enterás cuando ya es tarde.

[DIEGO|es-ES] En Madrid lo hemos resumido así: si queréis una herramienta nueva, pedidla. La respuesta llega en una semana, no en seis meses.

[LUCÍA|es-AR] Fijate en los verbos de Diego: queréis y pedidla son de vosotros. Con ustedes sería: si quieren una herramienta nueva, pídanla.

[LUCÍA|es-AR] Veamos dos usos de todos los días: analizar y documentar. En los dos el asistente ahorra tiempo, y en los dos hay que saber qué le pedís.

[LUCÍA|es-AR] Para analizar, dale contexto sin datos reales. Por ejemplo: tengo un equipo industrial que pierde la comunicación cada diez minutos. ¿Qué causas revisarías primero?

[LUCÍA|es-AR] Fijate que esa consulta no dice el nombre de la empresa, ni la dirección del equipo, ni dónde está la planta. Y sin embargo alcanza para recibir una lista de hipótesis.

[LUCÍA|es-AR] Después, las hipótesis las probás vos. El asistente no vio tu tablero, no olió el cable quemado y no sabe qué se cambió la semana pasada.

[LUCÍA|es-AR] Para documentar, podés pedirle una estructura: armame el esqueleto de un procedimiento de cambio de contraseña, con objetivo, pasos, vuelta atrás y responsable.

[LUCÍA|es-AR] El esqueleto sirve. Los detalles de tu planta los completás después, fuera del asistente, en el documento que queda en la empresa.

[LUCÍA|es-AR] También podés pedirle que mejore un texto en español. Por ejemplo: revisá este aviso y hacelo más claro. Siempre con un texto que no tenga nada sensible.

[LUCÍA|es-AR] Un consejo para la consulta: decile para quién es el texto. No es lo mismo escribir para un técnico de turno que para la dirección.

[LUCÍA|es-AR] Y pedile que marque lo que no sabe. Una frase útil es: si no estás seguro de un dato, decilo. No elimina los errores, pero a veces ayuda.

[LUCÍA|es-AR] En la documentación técnica hay tres cosas que nunca doy por buenas sin verificar: un comando, un número de versión y la cita de una norma.

[DIEGO|es-ES] Nosotros, además, hemos puesto una línea al final de cada documento: quién lo ha revisado y cuándo. Si nadie lo firma, no se publica.

[LUCÍA|es-AR] Muy buena práctica. Diego dijo "hemos puesto" y "quién lo ha revisado". Nosotros diríamos pusimos y quién lo revisó.

## Bloco 3 — Diálogo

[LUCÍA|es-AR] Vamos al diálogo. Estoy en la oficina y Martín me cuenta, con un poco de culpa, que usó un asistente gratuito para entender un error. Escuchá cómo lo hablamos sin retarlo.

[MARTÍN|es-AR] Lucía, te tengo que contar algo. Ayer pegué el registro de errores del switch en un asistente gratuito que uso en casa.

[LUCÍA|es-AR] Gracias por avisarme. Vamos por partes. ¿Qué tenía ese registro?

[MARTÍN|es-AR] Direcciones internas, nombres de equipos y un par de usuarios. Contraseñas no había.

[LUCÍA|es-AR] Bien. ¿La cuenta es tuya, personal?

[MARTÍN|es-AR] Sí, la personal. Estaba de guardia, eran las dos de la mañana y quería resolverlo rápido.

[LUCÍA|es-AR] Te entiendo. No te voy a retar. Pero tenemos que registrarlo, porque esa información salió de la empresa y no sabemos qué hace el servicio con ella.

[MARTÍN|es-AR] ¿Qué hago ahora?

[LUCÍA|es-AR] Primero, borrá la conversación. Eso no garantiza que se haya borrado del otro lado, así que igual lo anotamos. Segundo, mandame qué usuarios aparecían.

[MARTÍN|es-AR] ¿Les cambiamos la contraseña?

[LUCÍA|es-AR] Sí, por las dudas. Y revisamos que tengan segundo factor.

[MARTÍN|es-AR] Dale. Igual, te digo la verdad: el asistente me ayudó mucho. Encontró el problema en cinco minutos.

[LUCÍA|es-AR] Te creo. Por eso no quiero prohibirlo. Quiero que tengas una herramienta aprobada, con una cuenta de la empresa.

[MARTÍN|es-AR] ¿Y mientras tanto?

[LUCÍA|es-AR] Mientras tanto, preguntá en general. En vez de pegar el registro, describí el error con tus palabras, sin nombres ni direcciones.

[DIEGO|es-ES] Perdonad que me meta. A nosotros nos ha pasado lo mismo con un becario. Lo que funcionó fue preparar una plantilla de consulta ya anonimizada.

[LUCÍA|es-AR] Me gusta. ¿Nos la pasás, Diego?

[DIEGO|es-ES] Claro, os la envío hoy. Usadla y decidme qué le falta.

[MARTÍN|es-AR] Genial. Yo la pruebo en la próxima guardia.

[LUCÍA|es-AR] Al rato, Martín vuelve con otra duda. Ahora quiere usar la herramienta para escribir un procedimiento. Escuchá.

[MARTÍN|es-AR] Lucía, otra consulta. Tengo que documentar el cambio de la fuente del tablero. ¿Puedo pedirle al asistente que lo escriba?

[LUCÍA|es-AR] Podés pedirle el borrador, con la cuenta de la empresa. ¿Qué le vas a dar como entrada?

[MARTÍN|es-AR] Mis notas. Están un poco desordenadas, pero tienen todos los pasos.

[LUCÍA|es-AR] Sacales los nombres de los equipos y cualquier dirección. Y cuando tengas el texto, probalo al lado del tablero, paso por paso.

[MARTÍN|es-AR] ¿Y si el asistente agrega un paso que yo no hice?

[LUCÍA|es-AR] Lo sacás, o lo confirmás antes de dejarlo. Si dice que hay que cortar la energía en otro orden, no lo aceptes sin revisar.

[MARTÍN|es-AR] Claro. Ahí se puede lastimar alguien.

[LUCÍA|es-AR] Exacto. El texto lo firma una persona. El asistente no va a estar en la planta cuando alguien siga las instrucciones.

[LUCÍA|es-AR] Repasemos. "Te tengo que contar algo" es una forma muy común de abrir una confesión chica. En España también se usa.

[LUCÍA|es-AR] Segundo: retar. En Argentina, retar a alguien es llamarle la atención, regañarlo. "No te voy a retar" baja la tensión enseguida.

[DIEGO|es-ES] Cuidado, porque en España retar es desafiar a alguien. Nosotros diríamos: no te voy a echar la bronca.

[LUCÍA|es-AR] Tercero: "por las dudas" significa por precaución. Cambiamos la contraseña por las dudas.

[LUCÍA|es-AR] Cuarto: el orden de mi respuesta. Agradecí, pregunté qué había, actué y después ofrecí una salida. Si empezás retando, la próxima vez nadie te cuenta nada.

[LUCÍA|es-AR] Quinto: "sacales los nombres". Es sacá, más les, referido a las notas. Al juntarlos, la palabra queda grave y termina en ese, así que no lleva tilde.

[NARRADOR|pt-BR] A palavra que o Diego usou para estagiário é a comum na Espanha. Na Argentina ela existe, mas com outro sentido.

[LUCÍA|es-AR] Acá un becario es alguien que tiene una beca, por ejemplo de investigación. Al que hace una práctica en una empresa le decimos pasante.

## Bloco 4 — Treino ativo

[LUCÍA|es-AR] Te toca. Ocho frases para hablar de reglas sin asustar a nadie. Escuchá, repetí despacio y después a velocidad normal.

[LUCÍA|es-AR] Frase uno. Una pregunta previa.

[LUCÍA|es-AR] [LENTO] ¿Esta información es pública, interna o confidencial?

[PAUSA 5s]

[LUCÍA|es-AR] ¿Esta información es pública, interna o confidencial?

[PAUSA 4s]

[LUCÍA|es-AR] Frase dos. Permiso con condición.

[LUCÍA|es-AR] [LENTO] Se puede usar, siempre que antes anonimices los datos.

[PAUSA 5s]

[LUCÍA|es-AR] Se puede usar, siempre que antes anonimices los datos.

[PAUSA 4s]

[LUCÍA|es-AR] Frase tres. Un límite claro.

[LUCÍA|es-AR] [LENTO] No pegues contraseñas ni diagramas de red en un asistente público.

[PAUSA 6s]

[LUCÍA|es-AR] No pegues contraseñas ni diagramas de red en un asistente público.

[PAUSA 5s]

[LUCÍA|es-AR] Frase cuatro. Una herramienta aprobada.

[LUCÍA|es-AR] [LENTO] Usá la herramienta aprobada, con la cuenta de la empresa.

[PAUSA 5s]

[LUCÍA|es-AR] Usá la herramienta aprobada, con la cuenta de la empresa.

[PAUSA 4s]

[LUCÍA|es-AR] Frase cinco. La revisión.

[LUCÍA|es-AR] [LENTO] La respuesta del asistente es un borrador y hay que verificarla.

[PAUSA 6s]

[LUCÍA|es-AR] La respuesta del asistente es un borrador y hay que verificarla.

[PAUSA 5s]

[LUCÍA|es-AR] Frase seis. Una pregunta al proveedor.

[LUCÍA|es-AR] [LENTO] ¿Nuestros datos se usan para entrenar sus modelos?

[PAUSA 5s]

[LUCÍA|es-AR] ¿Nuestros datos se usan para entrenar sus modelos?

[PAUSA 4s]

[LUCÍA|es-AR] Frase siete. Recibir una confesión.

[LUCÍA|es-AR] [LENTO] Gracias por avisarme. Vamos a ver qué información salió.

[PAUSA 5s]

[LUCÍA|es-AR] Gracias por avisarme. Vamos a ver qué información salió.

[PAUSA 5s]

[LUCÍA|es-AR] Frase ocho, la última. Proponer un canal.

[LUCÍA|es-AR] [LENTO] Si necesitás otra herramienta, pedila y la evaluamos.

[PAUSA 5s]

[LUCÍA|es-AR] Si necesitás otra herramienta, pedila y la evaluamos.

[PAUSA 4s]

[LUCÍA|es-AR] Muy bien. Notá el voseo en los imperativos: usá, pedí, mandame. Y en el negativo: no pegues, igual que en el subjuntivo.

## Bloco 5 — Desafio rápido

[LUCÍA|es-AR] Tres desafíos. Respondé en voz alta en la pausa y después compará con una respuesta posible.

[LUCÍA|es-AR] Desafío uno. Un colega te pregunta si puede usar el asistente para traducir un manual público. Autorizalo con una condición.

[PAUSA 9s]

[LUCÍA|es-AR] Sí, podés, siempre que después revises los términos técnicos.

[LUCÍA|es-AR] Desafío dos. Ves que alguien está por pegar la configuración del firewall. Frenalo con amabilidad.

[PAUSA 9s]

[LUCÍA|es-AR] Pará un segundo, no pegues eso. Tiene información de nuestra red. Describí el problema sin los datos.

[MARTÍN|es-AR] Eso me lo tendrían que haber dicho a mí el otro día.

[LUCÍA|es-AR] Desafío tres. En una reunión, explicá en dos frases qué es la Shadow AI.

[PAUSA 10s]

[LUCÍA|es-AR] Es el uso de herramientas de inteligencia artificial que la empresa no aprobó. El riesgo es que salga información sin que nadie se entere.

[DIEGO|es-ES] Y yo añadiría: la solución no es prohibirlo todo, sino ofrecer una alternativa que funcione.

[LUCÍA|es-AR] Antes de cerrar, una idea para tu equipo. Escribí la política en una sola página, con ejemplos reales de consultas permitidas y prohibidas. Una política de veinte páginas no la lee nadie.

[LUCÍA|es-AR] Y revisala cada pocos meses, porque las herramientas cambian rápido. Lo que hoy no se puede, mañana quizás se pueda, con otras condiciones.

[LUCÍA|es-AR] Resumen de hoy. Se puede, no se puede, y se puede siempre que. Clasificá antes de pegar, anonimizá, usá lo aprobado y verificá la respuesta.

[LUCÍA|es-AR] En la próxima clase vamos a traducir un riesgo técnico al idioma de la dirección: paradas, seguridad de las personas y reputación. ¡Nos vemos!

[MARTÍN|es-AR] ¡Chau! Voy a buscar la plantilla.

[DIEGO|es-ES] ¡Hasta luego!
