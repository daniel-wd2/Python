import random

baraja={"1o":1, "2o":2, "3o":3, "4o":4, "5o":5, "6o":6, "7o":7, "8o":8, "9o":9, "sota_o":10, "caballo_o":10, "rey_o":11,
        "1b":1, "2b":2, "3b":3, "4b":4, "5b":5, "6b":6, "7b":7, "8b":8, "9b":9, "sota_b":10, "caballo_b":10, "rey_b":11,        
        "1c":1, "2c":2, "3c":3, "4c":4, "5c":6, "6c":7, "7c":7, "8c":8, "9c":9, "sota_c":10, "caballo_c":10, "rey_c":11,
        "1e":1, "2e":2, "3e":3, "4e":4, "5e":5, "6e":6, "7e":7, "8e":8, "9e":9, "sota_e":10, "caballo_e":10, "rey_e":11}

listacartaeliminadas=[]
def eleccion(baraja, listacartaeliminadas):

        while True:

                carta=random.choice(list(baraja.keys()))


                if carta not in listacartaeliminadas:
                        break

        listacartaeliminadas.append(carta)

        return carta

usuario_puntos= 0
crupier_puntos= 0

crupier=[]
usuario=[]

usuario.append(eleccion(baraja, listacartaeliminadas))
usuario.append(eleccion(baraja, listacartaeliminadas))

crupier.append(eleccion(baraja, listacartaeliminadas))
crupier.append(eleccion(baraja, listacartaeliminadas))

juego=input("Quieres empezar el juego? (si/no): ")

while True:


        print(" --- Menú ---")
        print("\n1) Jugar")
        print("2) No jugar\n")
        opciones=input("¿Que quieres elegir? ")


        if opciones == "1":
                while usuario_puntos < 21:
                        print("las cartas del crupier son: " + str(crupier))
                        print("tus cartas son: " + str(usuario))
                        seguir=input("¿Quieres otra carta? (si/no): ").lower()
                        if seguir == "si":
                                nueva_carta=eleccion(baraja, listacartaeliminadas)
                                usuario.append(nueva_carta)
                                if usuario_puntos == 21:
                                        print("Has ganado por que tienes blackjack!!!")
                                        break
                                elif usuario_puntos > 21:
                                        print("Has perdido por que te has pasado")
                                        break
                        elif seguir == "no":
                                print("el jugador se planta con "+str(usuario_puntos)+" puntos")
                        elif seguir != "si" and seguir != "no":
                                print("Debes poner si o no")


        if opciones == "2":
                exit()

        seguir_jugador=input("\n¿Quieres seguir jugando? ")
        if seguir_jugador != "si":
                exit()