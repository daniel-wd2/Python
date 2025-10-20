# Hacemos un import random para que nos de los números aleatorios del dado
import random

#Aqui ponemos las variables tanto del usuario a participar como las del banco
usuario_saldo = 100
banca_saldo = 1000
#Además hacemos un lista historial para despúes ya meter todos los datos que pondremos a continuación, también las rondas 
historial = []
ronda = 0

empezar_partida=input("¿Quieres empezar una partida? ")
empezar_partida=empezar_partida.lower()

if empezar_partida == "si":

    print("Has entrado al juego de todo o nada")

    print("Tu saldo:" + str(usuario_saldo)+"€")
    print("Saldo de la banca:"+str(banca_saldo)+ "€")

    while usuario_saldo > 0:
        apuesta = int(input("¿Cuánto quieres apostar? "))
        
        if apuesta == 0:
            break

        if apuesta > usuario_saldo:
            print("No tienes suficiente saldo para esa apuesta.")
        elif apuesta < 0:
            print("La apuesta no puede ser negativa.")
        else:
            apuesta
            # Aqui tiramos ya el dado con el random randint
            dado = random.randint(1, 6)
            if dado in [1, 2]:
                ganancia = apuesta * 2
                usuario_saldo = usuario_saldo + ganancia
                banca_saldo = banca_saldo - ganancia
                resultado = "Gana"
                print("¡Ganaste! "+ "El dado era :"+ str(dado) + "\nganaste " + str(ganancia) +" €")
            elif dado in [3, 6]:
                usuario_saldo = usuario_saldo - apuesta
                banca_saldo = banca_saldo + apuesta
                resultado = "Pierde"
                print("Perdiste, " + " el dado era :"+ str(dado) + "\nperdiste "+ str(apuesta)+ " €")
            else:
                # Registrar el resultado normal
                ronda = ronda + 1
                historial.append([ronda, dado, resultado, apuesta, usuario_saldo, banca_saldo])

            # Preguntar si quiere hacer el doble o nada
            doble_o_nada=input("¿Quieres hacer doble o nada? ").lower()
            if doble_o_nada == "si":
                if usuario_saldo == 0:
                    print("No tienes dinero para hacer el doble o nada")
                    break
                # Tiramos el dado nuevamente
                dadodoble = random.randint(1, 6)
                if dadodoble in [1, 2]:
                    gananciadoble = usuario_saldo * 2
                    usuario_saldo = usuario_saldo + gananciadoble
                    banca_saldo = banca_saldo - gananciadoble
                    resultadodoble = "Gana"
                    print("¡Ganaste! "+ "El dado era :"+ str(dado) + "\nganaste " + str(gananciadoble) +" €")
                elif dadodoble in [3, 6]: 
                    banca_saldo = banca_saldo + usuario_saldo
                    usuario_saldo = 0
                    resultadodoble = "Pierde"
                    print("Perdiste"+ " El dado era :"+ str(dado) + "\nperdiste todo")

                # Registrar el resultado de doble o nada
                ronda = ronda + 1
                historial.append([str("\nDoble o nada"),ronda,dadodoble, resultadodoble,usuario_saldo, banca_saldo])

            


        # Esto es en casa de que no tenga dinero para continuar
        if usuario_saldo <= 0:
            print("\nNo tienes dinero suficiente para continuar. Fin del juego.")
            break

        # Preguntar si desea continuar
        continuar = input("\n¿Quieres continuar con la partida? ").lower()
        # Si la respuesta es si nos lleva al bucle
        if continuar == "si":
            apuesta
        else:
            break

print("\nGracias por jugar")
for h in historial:
    print("Ronda: "+ str(h[0])+ " Dado: "+ str(h[1])+"\nResultado: " +str(h[2])+", Apuesta: "+ str(h[3])+" €"+ "\nSaldo Usuario: " + str(h[4])+" €"+", Saldo Banca: "+ str(h[5])+" €")

