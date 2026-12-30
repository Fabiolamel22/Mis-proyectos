import subprocess
import json

resultado = subprocess.check_output(
    ["termux-battery-status"]
)

bateria = json.loads(resultado)

print("===== MI BATERÍA =====")
print("Porcentaje:", bateria["percentage"], "%")
print("Estado:", bateria["status"])
print("Temperatura:", bateria["temperature"], "°C")
print("Salud:", bateria["health"])
