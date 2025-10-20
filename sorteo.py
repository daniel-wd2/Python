import random
import csv


lista_asistentes=[]
sorteo_ganadores=[]

with open("Security_High_School_X_Edición_SHSX2k25_Attendees_131268021731_20250217.csv", "r", encoding="UTF-8") as f:
    reader=csv.DictReader(f)


    for linea in reader:
        lista_asistentes.append(linea)

while True:
    print("Menú del programa")
    print("1) Participar en el sorteo?")
    opcion=input("Elige una opcion: ")

    if opcion == "1":
        ganador=random.choice(lista_asistentes)

        nombre_ganador=ganador["Nombre del asistente"]
        apellidos_ganador=ganador["Apellidos del asistente"]
        Correo_ganador=ganador["Correo electrónico del asistente"]
        if nombre_ganador + apellidos_ganador not in  sorteo_ganadores:
            sorteo_ganadores.append(nombre_ganador + apellidos_ganador)
            print("El asistente "+str(nombre_ganador)+" "+str(apellidos_ganador)+" con correo "+str(Correo_ganador)+" ha ganado el sorteo!!!")
            break
        else:
            print("Error, este asistente ya ha ganado anteriormente, repetimos el sorteo")

        
        
while True:
    repetir=input("¿Quieres repetir? (si/no): ")
    if repetir == "si":
        ganador=random.choice(lista_asistentes)

        nombre_ganador=ganador["Nombre del asistente"]
        apellidos_ganador=ganador["Apellidos del asistente"]
        Correo_ganador=ganador["Correo electrónico del asistente"]
        if nombre_ganador + apellidos_ganador not in  sorteo_ganadores:
            sorteo_ganadores.append(nombre_ganador + apellidos_ganador)
            print("El asistente "+str(nombre_ganador)+" "+str(apellidos_ganador)+" con correo "+str(Correo_ganador)+" ha ganado el sorteo!!!")
        else:
            print("Error, este asistente ya ha ganado anteriormente, repetimos el sorteo")
            break
    elif repetir == "no":
        print("Gracias por su visita")
        break          







