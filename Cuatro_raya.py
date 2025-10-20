class Juego:
    def __init__(self, filas, columnas):
        # Inicializamos el juego con el número de filas y columnas
        self.filas = filas
        self.columnas = columnas
        # Llamamos al método para crear el tablero vacío
        self.tablero = self.crearTablero()
        # Iniciamos con el jugador 0 (X)
        self.turno = 0
    
    def crearTablero(self):
        # Creamos un tablero vacío de las dimensiones dadas (filas x columnas)
        tablero = [None] * self.filas
        for f in range(self.filas):
            tablero[f] = ["."] * self.columnas  # Rellenamos cada fila con puntos
        return tablero
    
    def mostrarTablero(self):
        # Imprimimos el tablero mostrando cada fila
        for linea in self.tablero:
            print(linea)
    
    def insertarFicha(self, columna):
        # Comprobamos si la columna seleccionada es válida
        if columna < 0 or columna >= self.columnas:
            print("Error: columna no válida")
            return False  # Retornamos False si la columna no es válida
        else:
            # Recorremos las filas de abajo hacia arriba buscando el primer espacio vacío
            for fila in range(self.filas - 1, -1, -1):
                if self.tablero[fila][columna] == ".":
                    # Asignamos la ficha dependiendo del turno del jugador
                    self.tablero[fila][columna] = "X" if self.turno == 0 else "O"
                    return True  # Retornamos True si la ficha fue insertada correctamente
            
            print("Error: columna llena")
            return False  # Retornamos False si la columna está llena
    
    def cambiarTurno(self):
        # Alternamos el turno entre jugador 1 (0) y jugador 2 (1)
        self.turno = 1 - self.turno
    
    def comprobarTablero(self):
        # Comprobamos si hay una victoria en el tablero revisando filas, columnas y diagonales
        return self.revisar_filas() or self.revisar_columnas() or self.revisar_diagonales()
    
    def revisar_filas(self):
        # Recorremos todas las filas buscando cuatro fichas consecutivas
        for fila in self.tablero:
            for c in range(self.columnas - 3):  # Recorremos hasta la penúltima columna válida para 4 fichas
                if fila[c] != "." and fila[c] == fila[c + 1] == fila[c + 2] == fila[c + 3]:
                    return True  # Si encontramos una secuencia de 4 fichas, retornamos True
        return False
    
    def revisar_columnas(self):
        # Recorremos todas las columnas buscando cuatro fichas consecutivas
        for c in range(self.columnas):
            for r in range(self.filas - 3):  # Recorremos hasta la penúltima fila válida para 4 fichas
                if self.tablero[r][c] != "." and self.tablero[r][c] == self.tablero[r + 1][c] == self.tablero[r + 2][c] == self.tablero[r + 3][c]:
                    return True  # Si encontramos una secuencia de 4 fichas en una columna, retornamos True
        return False
    
    def revisar_diagonales(self):
        # Revisamos las diagonales de izquierda a derecha (\)
        for r in range(self.filas - 3):
            for c in range(self.columnas - 3):
                if self.tablero[r][c] != "." and self.tablero[r][c] == self.tablero[r + 1][c + 1] == self.tablero[r + 2][c + 2] == self.tablero[r + 3][c + 3]:
                    return True  # Si encontramos una secuencia de 4 fichas en una diagonal, retornamos True
        
        # Revisamos las diagonales de derecha a izquierda (/)
        for r in range(self.filas - 3):
            for c in range(3, self.columnas):
                if self.tablero[r][c] != "." and self.tablero[r][c] == self.tablero[r + 1][c - 1] == self.tablero[r + 2][c - 2] == self.tablero[r + 3][c - 3]:
                    return True  # Si encontramos una secuencia de 4 fichas en una diagonal, retornamos True
        
        return False  # Retornamos False si no hay ninguna diagonal ganadora
    
    # Métodos get para obtener las dimensiones del tablero y el turno actual
    def getFilas(self):
        return self.filas
    
    def getColumnas(self):
        return self.columnas
    
    def getTurno(self):
        return self.turno
    
    def getTablero(self):
        return self.tablero
    
    # Métodos set para cambiar las dimensiones del tablero, turno o tablero
    def setFilas(self, filas):
        self.filas = filas
    
    def setColumnas(self, columnas):
        self.columnas = columnas
    
    def setTurno(self, turno):
        self.turno = turno
    
    def setTablero(self, tablero):
        self.tablero = tablero


# ------ MAIN ------
# Pedimos las dimensiones del tablero, asegurándonos de que sean mayores o iguales a 4
filas = 0
columnas = 0
while filas < 4 or columnas < 4:
    filas = int(input("Filas (mínimo 4): "))
    columnas = int(input("Columnas (mínimo 4): "))
    if filas < 4 or columnas < 4:
        print("Las dimensiones no son correctas")

# Creamos una instancia del juego con las dimensiones que hemos puesto
j = Juego(filas, columnas)

# Comienza el ciclo principal del juego
while True:
    j.mostrarTablero()  # Mostramos el tablero después de cada turno
    print("Turno de jugador " + str(j.getTurno() + 1))  # Mostramos de quién es el turno (jugador 1 o 2)

    try:
        # Pedimos al jugador que elija una columna para insertar la ficha
        columna = int(input("Elige una columna: "))
        
        # Verificamos si la columna seleccionada está dentro del rango válido
        if 0 <= columna < columnas:  
            # Intentamos insertar la ficha en la columna elegida
            if j.insertarFicha(columna):
                # Comprobamos si hay un ganador después de la jugada
                if j.comprobarTablero():
                    j.mostrarTablero()  # Mostramos el tablero final
                    print("Ha ganado el jugador " + str(j.getTurno() + 1))  # Anunciamos al ganador
                    break  # Terminamos el juego si hay un ganador
                j.cambiarTurno()  # Cambiamos el turno al siguiente jugador
        else:
            print("Columna inválida. Intenta de nuevo.")  # Si la columna no es válida
    except ValueError:
        print("Por favor, ingresa un número válido.")  # Si la entrada no es un número


    
    