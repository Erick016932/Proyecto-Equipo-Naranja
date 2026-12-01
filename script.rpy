# Personajes
define coral = Character('Coral', color="#EB6FED")
define tony = Character('Tony', color="#4D4541")
define jefe = Character('Jefe', color="#F70000")

# Variables del juego
default valentia_tony = 0
default confianza_coral = 0
default ruta_coral = ""

# Imágenes
image cafeteria = im.Scale("cafeteria.jpg", 2560, 1440)
image alegre = im.Scale("alegre.jpg", 1920, 1080)
image diez = im.Scale("diez.jpg", 1900, 1070)
image sorpresa = im.Scale("sorpresa.jpg", 1900, 1070)
image sonrojo = im.Scale("sonrojo.jpg", 1900, 1070)
image amor = im.Scale("amor.jpg", 1900, 1070)
image fondo = im.Scale("fondo.jpg", 1900, 1070)
image dia = im.Scale("dia.jpg", 1900, 1070)
image tony = im.Scale("tony.jpg", 1900, 1070)
image entrada = im.Scale("entrada.jpg", 1900, 1070)
image caminando = im.Scale("caminando.jpg", 1900, 1070)
image nosoyese = im.Scale("nosoyese.jpg", 1900, 1070)
image tarde = im.Scale("tarde.jpg", 1900, 1070)
image ranas = im.Scale("ranas.jpg", 1900, 1070)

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

    scene alegre
    with dissolve
    coral "¡Claro que sí! estara listo en diez minutos"
    tony "Gracias"

    scene diez
    with dissolve
    "Diez minutos despues"

    scene alegre
    with dissolve
    coral "Aqui tiene."
    tony "Gracias señorita"
    coral "Puede decirme solo Coral"
    tony "Gracias Coral, usted es muy linda"

    scene sorpresa
    with dissolve
    coral "oh"

    scene sonrojo
    with dissolve
    coral "oh gracias"
    coral "es muy lindo de su parte"
    tony "Lo siento ,no era mi intencion"

    scene alegre
    with dissolve
    coral "No, descuida, gracias por el cumplido"
    coral "eres un chico muy amable"
    tony "Ok, gracias por el cafe ,nos vemos mañna"

    scene amor
    with dissolve
    coral "No hay de que ,nos vemos ,cuidate"
    tony "Si,adios"

    scene fondo
    with dissolve
    stop music fadeout 1.5

    tony "Creo que hoy no fue tan mal dia"
    tony "Coral, espero verte mañana"

    scene dia
    with dissolve
    "Al dia siguiente."

    scene tony
    with dissolve
    play music "audio/aña.mp3" fadeout 1.5 fadein 1.5

    tony "Otra vez a lo mismo"
    "suspiro..."
    tony "creo que debi haber estudiado leyes"
    tony "cuatro años estudiando contabilidad para ganar el salario minimo"

    play music "audio/sus.mp3" fadeout 1.5 fadein 1.5
    tony "no tengo seguro medico,no tengo prestaciones y tengo un destino claro"
    jefe "apurate tony no te pago para estar sentado mirando al reloj"
    jefe "Muy bien ,entoces continua"
    "suspiro mas largo y agotado"
    tony "si jefe"

    scene amor
    with dissolve
    play music "audio/rola.mp3" fadeout 1.5 fadein 1.5

    tony "Oh Coral, espero verte pronto de nuevo"
    tony "una luz en la oscuridad"
    tony "¿estara soltera?"
    tony "no vi que tuviera algun anillo o algo"
    tony "mmmmmm no parece muy joven para estar casada"
    tony "parecia tan feliz,era muy diferente a mi"
    tony "..."

    scene tony
    with dissolve
    tony "Bueno, volvamos al trabajo"

    scene tarde
    with dissolve
    "En la tarde"

    scene nosoyese
    with dissolve
    tony "Bueno ,ahora de nuevo a la casa"
    tony "Aunque voy por un cafe y tal vez"
    tony "La vea de nuevo"

    scene ranas
    with dissolve
    tony "Bueno ,aqui estamos de nuevo"
    tony "Solo guarda la calma"

    scene cafeteria
    with dissolve
    play music "audio/timbre.mp3" fadeout 1.5 fadein 1.5

    coral "¡Hola de nuevo, Tony! ¿Qué te gustaría pedir?"
    tony "Un café, por favor. Y si no tienes prisa, me gustaría platicar un poco."
    coral "Claro. En unos minutos termino de ordenar."

    menu:
        "Pedirle consejo y ordenar mis opciones.":
            $ ruta_coral = "consejo"
            tony "Sí. Voy a pedirle consejo y ordenar mis opciones."
            $ valentia_tony += 1
        "Seguirle el juego con un chiste.":
            $ ruta_coral = "humor"
            coral "La cafetería necesita un inspector oficial de chistes malos."
            tony "Acepto el puesto. ¿Incluye café gratis?"
            $ confianza_coral += 1
        "Preguntarle por sus bocetos.":
            $ ruta_coral = "dibujo"
            coral "Hice otro boceto de una bebida para el menú. ¿Qué color le pondrías?"
            tony "Un poco de rosa y naranja, como el cielo antes del anochecer."
            $ confianza_coral += 1
        "Despedirme por hoy.":
            jump despedida_coral

    "La conversación sigue mientras Coral termina de ordenar las mesas."
    jump dia_tony

label despedida_coral:
    scene tarde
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
    scene cafeteria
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

label final_paso a paso:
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

   

