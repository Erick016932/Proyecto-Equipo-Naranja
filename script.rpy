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
image carro = im.Scale("carro.gif" ,1900, 1070)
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
    
    # Cambio de fondo con transición suave
    scene carro
    with dissolve
    "Conduciendo estoy"




    
    menu:
        "si":
            coral "hola"
            "veo que tienes muchos tamales"
        "no":
            coral "adios"