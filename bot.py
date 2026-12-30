print("BOT: ¡Hola! Soy tu primer bot.")

while True:
    mensaje = input("Tú: ").lower()

    if mensaje == "hola":
        print("BOT: ¡Hola! ¿Cómo estás?")

    elif mensaje == "como estas":
        print("BOT: ¡Estoy funcionando perfectamente!")

    elif mensaje == "ayuda":
        print("BOT: Puedes escribirme hola, como estas o salir.")

    elif mensaje == "salir":
        print("BOT: ¡Hasta pronto!")
        break

    else:
        print("BOT: Todavía no conozco esa respuesta.")
