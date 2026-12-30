import subprocess

subprocess.run([
    "termux-notification",
    "--title", "Mi primer aviso",
    "--content", "¡Mi automatización funciona!"
])

print("Notificación enviada correctamente.")
