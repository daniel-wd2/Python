import csv

try:
    with open("duolingo_data.csv", encoding="utf-8") as archivo_entrada, \
         open("duolingo_data_nuevo.csv", "w", encoding="utf-8", newline="") as archivo_salida:

        lineas = archivo_entrada.readlines()
        if lineas:
            print("Primera línea del archivo:", lineas[0].strip())

        escritor = csv.writer(archivo_salida)
        escritor.writerow(["ID", "Nombre", "Dato"])

        id_contador = 1
        for linea in lineas[1:]:  # Saltar encabezado original
            partes = linea.strip().split(",")
            if len(partes) >= 2:
                nombre = partes[1].capitalize()
                dato = partes[2] if len(partes) > 2 else ""
                escritor.writerow([id_contador, nombre, dato])
                print(f"ID={id_contador}, Nombre={nombre}, Dato={dato}")
                id_contador += 1

        print(f"Total de líneas procesadas: {id_contador}")

except FileNotFoundError:
    print("Archivo 'duolingo_data.csv' no encontrado.")
