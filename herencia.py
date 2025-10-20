class Vehiculo:

    numRuedas=4

    def __init__(self, marca, modelo, velocidad, numPlazas):

        self.marca=marca
        self.modelo=modelo
        self.velocidad=velocidad
        self.numPlazas=numPlazas

    def get_marca(self):
        return self.marca
    def get_numRuedas(self):
        return self.numRuedas
    def get_modelo(self):
        return self.modelo
    def get_velocidad(self):
        return self.velocidad
    def get_numPlazas(self):
        return self.numPlazas
    
    def set_marca(self, marca):
        self.marca=marca
    def set_numRuedas(self, numRuedas):
        self.numRuedas=numRuedas
    def set_modelo(self, modelo):
        self.modelo=modelo
    def set_velocidad(self, velocidad):
        self.velocidad=velocidad
    def set_numPlazas(self, numPlazas):
        self.numPlazas=numPlazas
    
    def verDatos(self):
        print("Marca: "+self.marca+" numRuedas: "+str(self.numRuedas)+" modelo: "+self.modelo+" velocidad: "+self.velocidad+" numPlazas: "+str(self.numPlazas))
    

class Coche(Vehiculo):
    
    numRuedas=4

    def __init__(self, marca, modelo, velocidad, numPlazas, capacidadMaletero):
        super().__init__(marca, modelo, velocidad, numPlazas)

        self.capacidadMaletero=capacidadMaletero

    def get_capacidadMaletero(self):
        return self.capacidadMaletero
    
    def set_capacidadMaletero(self,capacidadMaletero):
        self.capacidadMaletero=capacidadMaletero


    def verDatos(self):
        super().verDatos()
        print("capacidadMaletero: "+str(self.capacidadMaletero))        
    
class Avion(Vehiculo):

    numRuedas=2
    numAlas=2

    def __init__(self, marca, modelo, velocidad, numPlazas):
        super().__init__(marca, modelo, velocidad, numPlazas)

    def get_numalas(self):
        return self.numAlas
    
    def set_capacidadMaletero(self,numAlas):
        self.numAlas=numAlas
    
    def verDatos(self):
        super().verDatos()
        print("Numero de alas: "+str(self.numAlas)) 
    

    
class Bicicleta(Vehiculo):

    numRuedas=2

    def __init__(self, marca, modelo, velocidad,numPlazas, tipoSillin):
        super().__init__(marca, modelo, velocidad, numPlazas)
    
        self.tipoSillin=tipoSillin

    def get_tipoSillin(self):
        return self.tipoSillin
    
    def set_tipoSillin(self, tipoSillin):
        self.tipoSillin=tipoSillin
    
    def verDatos(self):
        super().verDatos()
        print("Tipo de sillin: "+self.tipoSillin)

coche1=Coche("Mercedes","AMG","200 km/h", 4, "10kg")
coche2=Coche("Audi","A4","250 km/h", 2, "10kg")


avion1=Avion("Boing 747", "5", "1040 km/h",100)
avion2=Avion("Boing 774", "7", "1040 km/h",200)

bicicleta1=Bicicleta("BMX", "5", "20 km/h",2,"normal")
bicicleta2=Bicicleta("KTM", "3", "20 km/h",1,"normal")

print("\nDATOS DE COCHE")
coche1.verDatos()
coche2.verDatos()
print("\nDATOS DE AVION")
avion1.verDatos()
avion2.verDatos()
print("\nDATOS DE BICICLETA")
bicicleta1.verDatos()
bicicleta2.verDatos()
    

        