import random

class RuletaJuego:
    def __init__(self, nombre1, nombre2, saldo_inicial=100):
        self.jugador1 = {'nombre': nombre1, 'saldo': saldo_inicial}, {'nombre': nombre2, 'saldo': saldo_inicial}
        self.jugador2 = {'nombre': nombre2, 'saldo': saldo_inicial}
        self.numero_ganador = None

    def apostar(self, jugador, cantidad, numero):
        if cantidad > jugador['saldo']:
            return False
        jugador['saldo'] = jugador['saldo'] - cantidad
        return (cantidad, numero)

    def girar_ruleta(self):
        self.numero_ganador = random.randint(0, 36)
        return self.numero_ganador

    def evaluar_apuesta(self, jugador, apuesta):
        cantidad, numero = apuesta
        if numero == self.numero_ganador:
            ganancia = cantidad * 35
            jugador['saldo'] = jugador['saldo'] + ganancia + cantidad
            return "¡" + jugador['nombre'] + " ha ganado " + str(ganancia) + " monedas!"
        return jugador['nombre'] + " ha perdido " + str(cantidad) + " monedas."

    def mostrar_estado(self):
        estado = ""
        for jugador in self.jugadores:
            estado = estado + jugador['nombre'] + " - Saldo: " + str(jugador['saldo']) + " | "
        # Eliminar los últimos 3 caracteres " | " de forma explícita
        estado = estado[:len(estado) - 3]
        return estado

if __name__ == "__main__":
    nombre1 = input("Ingrese el nombre del Jugador 1: ")
    nombre2 = input("Ingrese el nombre del Jugador 2: ")
    juego = RuletaJuego(nombre1, nombre2)

    print("¡Bienvenidos a la Ruleta!")
    while True:
        for jugador in juego.jugadores:
            print("\nTurno de " + jugador['nombre'] + ". " + juego.mostrar_estado())
            try:
                cantidad = int(input("Apostar (Saldo actual: " + str(jugador['saldo']) + "): "))
                numero = int(input("Elige un número (0-36): "))
                if 0 <= numero <= 36:
                    apuesta = juego.apostar(jugador, cantidad, numero)
                    if apuesta:
                        numero_ganador = juego.girar_ruleta()
                        print("¡El número ganador es " + str(numero_ganador) + "!")
                        print(juego.evaluar_apuesta(jugador, apuesta))
                else:
                    print("Número fuera de rango. Intenta de nuevo.")
            except ValueError:
                print("Entrada inválida. Intenta de nuevo.")
                continue

        if input("¿Seguir jugando? (s/n): ").lower() != 's':
            print("Gracias por jugar.")
            break


