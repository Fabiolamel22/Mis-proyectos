from datetime import datetime

print("BOT: ¡Hola! Soy tu asistente personal.")
print("Escribe ayuda para ver mis funciones.")

while True:
    mensaje = input("Tú: ").lower().strip()

    if mensaje in ["hola", "buenas", "buenos dias"]:
        print("BOT: ¡Hola! ¿En qué puedo ayudarte?")

    elif mensaje == "hora":
        print("BOT:", datetime.now().strftime("%H:%M:%S"))

    elif mensaje == "fecha":
        print("BOT:", datetime.now().strftime("%d/%m/%Y"))

    elif mensaje == "ayuda":
        print("BOT: Puedes escribir hola, hora, fecha o salir.")

    elif mensaje == "salir":
        print("BOT: ¡Hasta pronto!")
        break

    else:
        print("BOT: No conozco esa palabra todavía.")
