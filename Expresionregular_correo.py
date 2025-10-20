import re

correo = "usuario@example.com"

patron = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

if re.match(patron, correo):
    print("Correo válido")
else:
    print("Correo inválido")