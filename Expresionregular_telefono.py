import re

telefono = "+34 675 32 32 12"

patron = r"^\+?\d{1,4}[\s.-]?(\d{2,4}[\s.-]?){2,4}\d{2,4}$"

if re.match(patron, telefono):
    print("Teléfono validado")
else:
    print("Teléfono no validado")
