# Personajes
define coral = Character('Coral', color="#EB6FED")
define tony = Character('Tony', color="#4D4541")
define jefe = Character('Jefe', color="#F70000")

# Imágenes (es mejor declararlas todas aquí arriba)
image cafeteria = im.Scale("cafeteria.jpg", 2560, 1440)
image alegre = im.Scale("alegre.jpg", 1920, 1080)
image diez = im.Scale("diez.jpg" ,1900, 1070)
image sorpresa = im.Scale("sorpresa.jpg" ,1900, 1070)
image sonrojo = im.Scale("sonrojo.jpg" ,1900, 1070)
image amor = im.Scale("amor.jpg" ,1900, 1070)
image fondo = im.Scale("fondo.jpg" ,1900, 1070)
image dia = im.Scale("dia.jpg" ,1900, 1070)
image tony = im.Scale("tony.jpg" ,1900, 1070)
image entrada = im.Scale("entrada.jpg" ,1900, 1070)
image caminando = im.Scale("caminando.jpg" ,1900, 1070)
image nosoyese = im.Scale("nosoyese.jpg" ,1900, 1070)
image tarde = im.Scale("tarde.jpg" ,1900, 1070)
image ranas = im.Scale("ranas.jpg" ,1900, 1070)
# Inicio del juego
label start:

    scene cafeteria
    play music "audio/rola.mp3" fadein 1.5
    coral "Hola, qué tal señor"
    coral "Buenas tardes"
    coral "Yo soy Coral ¿en que puedo ayudarlo?"

    tony "Hola, buenas tardes"
    tony "no te habia visto aqui antes"
    coral "soy nueva en la ciudad,comense a trabajar ayer"
    tony "Me puede dar un café negro, por favor"

    # Cambio de fondo con transición suave
    scene alegre
    with dissolve

    coral "¡Claro que sí! estara listo en diez minutos"
    tony "Gracias"
    
    
    # Cambio de fondo con transición suave
    scene diez
    with dissolve
    "Diez minutos despues"

    # Cambio de fondo con transición suave
    scene alegre
    with dissolve
    
    coral "Aqui tiene."
    tony "Gracias señorita"
    coral "Puede decirme solo Coral"
    tony "Gracias Coral, usted es muy linda" # Cambio de fondo con transición suave
    scene sorpresa
    with dissolve
    coral "oh" # Cambio de fondo con transición suave
    scene sonrojo
    with dissolve
    coral "oh gracias"
    coral "es muy lindo de su parte"
    tony "Lo siento ,no era mi intencion" # Cambio de fondo con transición suave
    scene alegre
    with dissolve
    coral "No, descuida, gracias por el cumplido"
    coral "eres un chico muy amable"
    tony "Ok, gracias por el cafe ,nos vemos mañna"
    
    # Cambio de fondo con transición suave
    scene amor
    with dissolve
    
    coral "No hay de que ,nos vemos ,cuidate"
    tony "Si,adios"  # Cambio de fondo con transición suave
    scene fondo
    with dissolve

    # Se detiene la música en esta escena
    scene fondo
    with dissolve
    stop music fadeout 1.5

    tony "Creo que hoy no fue tan mal dia"
    tony "Coral, espero verte mañana"
    
    # Cambio de fondo con transición suave
    scene dia
    with dissolve
    "Al dia siguiente." # Cambio de fondo con transición suave
    scene tony
    with dissolve

    # Cambio directo a la nueva canción en la siguiente escena
    scene tony
    with dissolve
    play music "audio/aña.mp3" fadeout 1.5 fadein 1.5

    tony "Otra vez a lo mismo"
    "suspiro..."
    tony "creo que debi haber estudiado leyes"
    tony "cuatro años estudiando contabilidad para ganar el salario minimo"

    # Se detinen a la nueva canción en la siguiente escena
    scene tony
    with dissolve
    play music "audio/aña.mp3" fadeout 1.5 fadein 1.5
    
     # Cambio directo a la nueva canción en la siguiente escena
    scene tony
    with dissolve
    play music "audio/sus.mp3" fadeout 1.5 fadein 1.5


    tony "no tengo seguro medico,no tengo prestaciones y tengo un destino claro"
    jefe "apurate tony no te pago para estar sentado mirando al reloj"
    jefe "Muy bien ,entoces continua"
    "suspiro mas largo y agotado"
    tony "si jefe"

    # Se detinen a la nueva canción en la siguiente escena
    scene tony
    with dissolve
    play music "audio/sus.mp3" fadeout 1.5 fadein 1.5
    
    # Cambio de fondo con transición suave
    scene amor
    with dissolve

    # Vuelve a sonar la canción en la siguiente escena
    scene amor
    with dissolve
    play music "audio/rola.mp3" fadein 1.5

    tony "Oh Coral, espero verte pronto de nuevo"
    tony "una luz en la oscuridad"
    tony "¿estara soltera?"
    tony "no vi que tuviera algun anillo o algo"
    tony "mmmmmm no parece muy joven para estar casada"
    tony "parecia tan feliz,era muy diferente a mi"
    tony "..."


     # Cambio de fondo con transición suave
    scene tony
    with dissolve
    tony "Bueno, volvamos al trabajo"
     # Cambio de fondo con transición suave
    scene tarde
    with dissolve
    "En la tarde"
     # Cambio de fondo con transición suave
    scene nosoyese
    with dissolve
    tony "Bueno ,ahora de nuevo a la casa"
    tony "Aunque voy por un cafe y tal vez"
    tony "La vea de nuevo"
    # Cambio de fondo con transición suave
    scene ranas
    with dissolve
    tony "Bueno ,aqui estamos de nuevo"
    tony "Solo guarda la calma"
    
    # Cambio de fondo con transición suave

# Segundo encuentro: aquí comienzan las rutas nuevas.
    scene cafeteria
    with dissolve
    coral "¡Hola de nuevo, Tony! ¿Qué te gustaría pedir?"
    tony "Un café, por favor. Y si no tienes prisa, me gustaría platicar un poco."
    coral "Claro. En unos minutos termino de ordenar."
    jump rutas_nuevas

image cafe_tarde = im.Scale("images/cafeteria_atardecer.jpg", 1900, 1070)
image calle_noche = im.Scale("images/calle_noche.jpg", 1900, 1070)
image entrada_calida = im.MatrixColor(im.Scale("entrada.jpg", 1900, 1070), im.matrix.tint(1.0, 0.78, 0.68))

default confianza_coral = 0
default ruta_coral = ""
default valentia_tony = 0

label rutas_nuevas:
    $ confianza_coral = 0
    $ valentia_tony = 0
    play music "audio/rola.mp3" fadein 1.0
    scene cafe_tarde
    with dissolve
    play sound "audio/campanilla_cafe.wav"
    coral "Ya quedó libre la mesa junto a la ventana. ¿Cómo estuvo tu día?"

    menu:
        "Ser sincero: contarle que el trabajo me está pesando.":
            $ ruta_coral = "sincera"
            $ confianza_coral += 2
            jump ruta_sincera
        "Hacer una broma sobre el café de la oficina.":
            $ ruta_coral = "humor"
            $ confianza_coral += 1
            jump ruta_humor
        "Preguntarle qué le gusta hacer cuando termina su turno.":
            $ ruta_coral = "dibujo"
            $ confianza_coral += 1
            jump ruta_dibujo

label ruta_sincera:
    tony "La verdad, mi trabajo me tiene cansado. No quiero quejarme toda la tarde; solo necesitaba decirlo."
    coral "No tienes que fingir que todo está perfecto. ¿Qué te gustaría cambiar primero?"
    menu:
        "Contarle que quiero organizarme y buscar otras oportunidades.":
            tony "Quiero hacer un plan y buscar un trabajo con mejores condiciones."
            coral "Suena a un buen primer paso. No tienes que resolverlo todo hoy."
            $ valentia_tony += 1
        "Preguntarle cómo se adaptó ella a una ciudad nueva.":
            tony "Tú también empezaste de nuevo aquí. ¿Qué te ayudó al principio?"
            coral "Conocer lugares poco a poco y hablar con gente amable. Como ahora."
            $ confianza_coral += 1
    jump invitacion_coral

label ruta_humor:
    tony "El café de mi oficina sabe a agua con tristeza. Este sí parece café de verdad."
    coral "¡Tendré que defender el honor de nuestra cafetera! ¿Qué le falta al de tu oficina?"
    menu:
        "Inventar una receta absurda para mejorarlo.":
            tony "Canela, una galleta y una advertencia que diga: 'consumir bajo supervisión'."
            coral "¡La receta queda aprobada! Pero aquí el café viene sin advertencias."
            $ confianza_coral += 1
        "Preguntarle qué bebida recomienda del menú.":
            tony "Mejor me dejo aconsejar. ¿Cuál es tu bebida favorita de aquí?"
            coral "El chocolate con canela. Lo preparo cuando necesito animarme."
            $ confianza_coral += 1
    jump invitacion_coral

label ruta_dibujo:
    tony "¿Qué te gusta hacer cuando sales de aquí?"
    coral "Me gusta dibujar. A veces diseño postres que todavía no existen."
    menu:
        "Preguntarle si quiere enseñarme uno de sus dibujos.":
            tony "Si te apetece, me gustaría ver alguno."
            coral "Traje mi cuaderno. Te enseño un boceto, pero todavía está a medias."
            $ confianza_coral += 2
        "Preguntarle qué postre le gustaría inventar.":
            tony "¿Qué postre te gustaría crear primero?"
            coral "Un pastelito de fresa con forma de flor. Quiero que se vea alegre."
            $ confianza_coral += 1
    tony "Eso suena mucho más creativo que mis reportes de contabilidad."
    jump invitacion_coral

label invitacion_coral:
    scene entrada_calida
    with dissolve
    coral "Ya casi termino mi turno. ¿Te gustaría hacer algo un rato?"
    menu:
        "Dar un paseo corto por la plaza, si a ella también le apetece.":
            tony "Podemos caminar un poco. Si prefieres descansar, lo dejamos para otro día."
            coral "Un paseo corto me parece bien. Gracias por preguntar."
            $ confianza_coral += 1
            jump paseo_corto
        "Quedarnos en la cafetería y seguir conversando.":
            tony "Podemos quedarnos aquí. No hay prisa."
            coral "Me gusta la idea. Así termino de ordenar mientras hablamos."
            jump sobremesa
        "Despedirme por hoy y dejar que descanse.":
            tony "Mejor te dejo descansar. Me gustó verte, Coral."
            coral "Gracias por entenderlo. Que tengas buena noche, Tony."
            jump despedida_coral

label paseo_corto:
    scene fondo
    with dissolve
    if ruta_coral == "sincera":
        coral "Gracias por contarme lo del trabajo. Empezar con un paso pequeño puede ayudar."
        tony "Mañana voy a revisar mis opciones y actualizar mi currículum."
    elif ruta_coral == "humor":
        coral "La próxima vez tienes que traer esa receta de café para el menú."
        tony "Solo si prometes ponerle un nombre elegante."
    else:
        scene caminando
        with dissolve
        coral "Cuando dibujo, me olvido un rato de las preocupaciones."
        tony "Me gusta cómo conviertes una idea en algo que se puede compartir."
    "Caminan por la plaza un rato y luego cada quien vuelve a casa."
    jump dia_tony

label sobremesa:
    scene cafeteria
    with dissolve
    if ruta_coral == "sincera":
        coral "¿Hay alguien de confianza con quien puedas hablar de tu trabajo?"
        tony "Sí. Voy a pedirle consejo y ordenar mis opciones."
        $ valentia_tony += 1
    elif ruta_coral == "humor":
        coral "La cafetería necesita un inspector oficial de chistes malos."
        tony "Acepto el puesto. ¿Incluye café gratis?"
        $ confianza_coral += 1
    else:
        coral "Hice otro boceto de una bebida para el menú. ¿Qué color le pondrías?"
        tony "Un poco de rosa y naranja, como el cielo antes del anochecer."
        $ confianza_coral += 1
    "La conversación sigue mientras Coral termina de ordenar las mesas."
    jump dia_tony

label despedida_coral:
    scene calle_noche
    with dissolve
    tony "Me alegra haber pasado por la cafetería. Mañana pensaré con más calma en lo que quiero hacer."
    jump dia_tony

label dia_tony:
    scene dia
    with dissolve
    "A la mañana siguiente."
    scene tony
    with dissolve
    play music "audio/sus.mp3" fadeout 0.8 fadein 0.8
    tony "No puedo cambiar todo de golpe, pero sí puedo elegir un primer paso."
    play sound "audio/acorde_suspenso.wav"
    jefe "Tony, necesito saber qué vas a terminar primero."
    menu:
        "Pedirle al jefe que aclare las prioridades y los tiempos.":
            tony "Puedo avanzar mejor si acordamos qué es urgente y qué puede esperar."
            jefe "Está bien. Hoy terminamos el informe y mañana vemos lo demás."
            $ valentia_tony += 2
        "Terminar la tarea urgente y después actualizar mi currículum.":
            tony "Primero cierro este informe. Esta noche revisaré mi currículum."
            jefe "Bien. Avísame cuando esté listo."
            $ valentia_tony += 1
        "Tomar un descanso al salir y pensar en mis opciones mañana.":
            tony "Hoy voy a descansar. Mañana haré una lista de lo que quiero cambiar."
            jefe "De acuerdo. Anota lo que queda pendiente."
    stop music fadeout 1.0
    jump reencuentro_final

label reencuentro_final:
    scene cafe_tarde
    with dissolve
    play music "audio/rola.mp3" fadein 1.0
    coral "¡Hola, Tony! ¿Cómo te fue hoy?"
    if valentia_tony >= 2:
        tony "Mejor. Hablé con mi jefe para organizar el trabajo y ya tengo un plan."
        coral "Me alegra. Dar ese primer paso requiere valor."
    elif valentia_tony == 1:
        tony "Estoy empezando a ordenar mis opciones. No tengo que decidirlo todo de una vez."
        coral "Exacto. Paso a paso también se llega lejos."
    else:
        tony "Hoy necesitaba descansar. Mañana pensaré en un plan con la cabeza despejada."
        coral "Cuidarte también cuenta como avanzar."

    if ruta_coral == "dibujo":
        coral "Terminé el boceto del postre que te conté. ¿Quieres verlo?"
        tony "¡Claro! Me da curiosidad ver cómo quedó."
        scene sorpresa
        with dissolve
        coral "Le puse el nombre de 'Atardecer de fresa'."
    elif ruta_coral == "humor":
        coral "Hoy alguien pidió un café con canela. Casi le recomiendo tu receta."
        tony "La receta absurda ya tiene admiradores."
    else:
        coral "¿Te sientes un poco más tranquilo que ayer?"
        tony "Sí. Gracias por escucharme sin intentar resolver todo por mí."

    menu:
        "Decirle que me gustaría conocerla mejor, sin apresurar las cosas.":
            jump final_nuevo_comienzo
        "Proponer que sigamos como amigos y compartamos otro café.":
            jump final_amistad
        "Agradecerle el día y dejar que todo avance con calma.":
            jump final_paso_a_paso

label final_nuevo_comienzo:
    scene amor
    with dissolve
    coral "A mí también me gustaría seguir conociéndote, Tony. Con calma."
    tony "Entonces podemos empezar con otro café y una buena conversación."
    "Final: Un nuevo comienzo."
    call epilogo_tony
    return

label final_amistad:
    scene alegre
    with dissolve
    coral "Me parece bien. Me gusta tener un amigo con quien conversar."
    tony "Y yo ya encontré mi cafetería favorita."
    "Final: Una amistad que empieza."
    call epilogo_tony
    return

label final_paso_a_paso:
    scene cafeteria
    with dissolve
    coral "Gracias por una tarde agradable. Nos vemos cuando vuelvas."
    tony "Seguro. Por ahora voy a enfocarme en dar un paso a la vez."
    "Final: Sin prisa."
    call epilogo_tony
    return

label epilogo_tony:
    scene fondo
    with dissolve
    if valentia_tony >= 2:
        tony "No resolví todo en un día, pero ya empecé a cambiar lo que sí depende de mí."
    elif valentia_tony == 1:
        tony "Mañana continuaré con mi plan. No necesito tener todas las respuestas hoy."
    else:
        tony "Descansar me ayudó. Cuando esté listo, buscaré apoyo y pensaré en mis opciones."
    stop music fadeout 1.5
    return
