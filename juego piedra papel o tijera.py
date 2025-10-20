import random

def eleccion():
    return random.choices(["piedra","papel","tijera"], weights=[30,20,50])[0]

def ganador(j, pc):
    if j == pc: return "empate"
    return "jugador" if {"piedra":"tijera","papel":"piedra","tijera":"papel"}[j] == pc else "pc"

def valido(n):
    for c in n:
        if c in "0123456789": return False
    return bool(n)

nombre = input("Dime tu nombre: ").capitalize()
while not valido(nombre):
    nombre = input("Nombre inválido. Intenta de nuevo: ").capitalize()

puntos = {"jugador":0,"pc":0}

for i in range(3):
    print(f"\nRonda {i+1}")
    intentos = 3
    while intentos:
        j = input(f"{nombre}, elige piedra, papel o tijera: ").lower()
        pc = eleccion()
        print("pc eligió", pc)
        r = ganador(j, pc)
        if r == "empate":
            intentos -= 1
            if intentos: print(f"Empate. Te quedan {intentos} intentos.")
        else:
            ganador_nombre = nombre if r == "jugador" else "pc"
            print(f"{ganador_nombre} gana")
            puntos[r] += 1
            break

print(f"\nPuntuación final: {nombre} {puntos['jugador']} - pc {puntos['pc']}")
print("¡Gracias por jugar!")
