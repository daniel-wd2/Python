import random

class TrileGame:
    def __init__(self):
        self.bolsas = ["Caja 1", "Caja 2", "Caja 3"]  # Tres cajas
        self.pelota_posicion = random.randint(0, 2)  # Colocamos la pelota de manera aleatoria (0, 1 o 2)
        self.intentos = 0  # Contador de intentos
        self.intentos_totales = 3  # Número máximo de intentos

    def mostrar_estado(self):
        """Muestra el estado del juego (las cajas y la pelota oculta)."""
        return "Las cajas están colocadas. Adivina dónde está la pelota...\n1) Caja 1\n2) Caja 2\n3) Caja 3"

    def hacer_intento(self, eleccion):
        """Permite hacer un intento para adivinar la caja con la pelota."""
        self.intentos += 1
        if eleccion == self.pelota_posicion + 1:
            return True  # El juego termina con éxito
        else:
            return False  # El juego continúa

    def reiniciar_juego(self):
        """Reinicia el juego, colocando la pelota en una nueva posición aleatoria."""
        self.pelota_posicion = random.randint(0, 2)
        self.intentos = 0


# ----- MAIN -----

if __name__ == "__main__":
    juego = TrileGame()

    while True:
        # Reiniciar el juego cada vez que el jugador decida intentarlo nuevamente
        juego.reiniciar_juego()

        print(juego.mostrar_estado())
        
        while juego.intentos < juego.intentos_totales:
            try:
                # Pedir al jugador que elija una caja
                eleccion = int(input("¿Bajo cuál caja está la pelota? (1, 2, 3): "))
                if eleccion not in [1, 2, 3]:
                    print("Por favor, elige un número entre 1 y 3.")
                    continue
            except ValueError:
                print("Por favor, ingresa un número válido.")
                continue
            
            # Hacer el intento y verificar si ha acertado
            if juego.hacer_intento(eleccion):
                print(f"¡Correcto! La pelota estaba en la {juego.bolsas[juego.pelota_posicion]}.")
                print(f"¡Lo lograste en {juego.intentos} intento(s)!")
                break  # Termina el juego si adivina correctamente
            else:
                print(f"Intento {juego.intentos}: ¡Incorrecto! La pelota no está ahí.")
            
        # Si se agotaron los intentos, mostrar el resultado final
        if juego.intentos == juego.intentos_totales:
            print("¡Has agotado tus 3 intentos!")
            print(f"La pelota estaba en la {juego.bolsas[juego.pelota_posicion]}.")
        
        # Preguntar si el jugador quiere volver a intentar
        reiniciar = input("¿Quieres volver a intentarlo (si/no)? ").lower()
        if reiniciar != 'si':
            print("Gracias por jugar. ¡Hasta la próxima!")
            break


