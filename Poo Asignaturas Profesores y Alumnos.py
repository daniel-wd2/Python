class Profesor:
    """Constructor de la clase Profesor"""
    def __init__(self, dni, nombrecompleto):
        """Inicializa un profesor con su DNI y nombre completo, estableciendo un sueldo base."""
        self.dni=dni
        self.nombrecompleto=nombrecompleto
        self.sueldo=1000 #Sueldo base del profesor

    #GETTERS Y SETTERS, para tener y modificar los atributos de la clase
    def get_dni(self):
        """Devuelve el DNI del profesor."""
        return self.dni
    
    def get_nombrecompleto(self):
        """Devuelve el nombre completo del profesor."""

        return self.nombrecompleto

    def set_nombrecompleto(self, nombrecompleto):
        """Establece un nuevo nombre completo para el profesor."""

        self.nombrecompleto=nombrecompleto

    def set_dni(self, dni):
        """Establece un nuevo DNI para el profesor."""

        self.dni=dni

    #FUNCIONES/METODOS
    def verdatos(self):
        """Imprime el DNI y el nombre completo del profesor."""

        print("DNI_Profesor: "+str(self.dni)+" Nombre: "+str(self.nombrecompleto))
    
    def versueldo(self):
        """Imprime el sueldo del profesor."""

        print("Sueldo: "+str(self.sueldo))


class Alumno:
    """Constructor de la clase Alumno"""
    def __init__(self, dni, nombre):
        """Inicializa un alumno con su DNI, nombre y una lista vacía de asignaturas matriculadas."""

        self.dni=dni
        self.nombre=nombre
        self.asignaturas=[] #Lista para almacenar las asignaturas matriculadas
        
    #GETTERS Y SETTERS, para tener y modificar los atributos de la clase
    def get_dni(self):
        """Devuelve el DNI del alumno."""

        return self.dni
    
    def get_nombre(self):
        """Devuelve el nombre del alumno."""

        return self.nombre
    
    def set_dni(self, dni):
        """Establece un nuevo DNI para el alumno."""

        self.dni=dni
    
    def set_nombre(self, nombre):
        """Establece un nuevo nombre para el alumno."""

        self.nombre=nombre

    #FUNCIONES/METODOS 
    def verdatos(self): 
        """Imprime el DNI y el nombre del alumno."""

        print("DNI: "+str(self.dni)+" Nombre: "+str(self.nombre))
    
    def verAsignaturas(self):
        """Muestra las asignaturas en las que el alumno está matriculado."""

        Asignatura.verdatos()

    def agregar_nota(self, asignatura, nota):
        """Agrega una nota a una asignatura para el alumno."""

        self.notas[asignatura]=nota

    def ver_notas(self): 
        """Imprime las notas del alumno. Si no hay notas, indica que no se han registrado."""

        if listaAsigAlum: #si alumno tiene notas registrada, para ver sino esta vacio
            #si hay notas recorremos el diccionario donde asignatura es la clave y nota el valor
            for asignatura, nota in listaAsigAlum.items():
                print(asignatura +": " + nota)
        else: #sino hay notas, mostramos que no tiene registradas
            print("No tiene notas registradas")
    
    def matricular(self, asignatura): 
        """Matricula al alumno en una asignatura y agrega al alumno a dicha asignatura."""

        self.asignaturas.append(asignatura)
        asignatura.agregar_alumno(self) #Agrega al alumno a la asignatura
        print(self.nombre+"ha sido matriculado en "+ asignatura.nombre)
    
    def matricular_en_asignatura(self, asignatura):
        """Agrega la asignatura a la lista del alumno si aún no está matriculado en ella."""

        if asignatura not in self.asignaturas:
            self.asignaturas.append(asignatura) #Sino la añadimos
    
    def ver_alumno_asignaturas_matriculadas(self): # Para ver cuantas asignaturas tiene un alumno
        """Imprime las asignaturas en las que el alumno está matriculado."""

        if self.asignaturas:
            print("Asignaturas de "+self.nombre)
            for asignatura in self.asignaturas: #recorremos la lisa en busca de la asignatura y si la encontramos
                print("- Asignatura Matriculada: "+asignatura.nombre) #pues la printeamos con nombre
        else:
            print(self.nombre+" no esta matriculado/a a ninguna asignatura")


class Asignatura:
    """Clase que representa una asignatura."""

    def __init__(self, id_asignatura, nombre, descripcion, id_profesor ):
        """Inicializa una asignatura con su ID, nombre, descripción y el ID del profesor asignado."""

        self.id_asignatura=id_asignatura
        self.nombre=nombre
        self.descripcion=descripcion
        self.id_profesor=id_profesor
        self.alumnos_matriculados=[] #Lista de alumnos matriculados en cada asignatura
        
    #GETTERS Y SETTERS, para tener y modificar los atributos de la clase
    def get_id_asignatura(self):
        """Devuelve el ID de la asignatura."""

        return self.id_asignatura
    
    def get_nombre(self):
        """Devuelve el nombre de la asignatura."""

        return self.nombre
    
    def get_descripcion(self):
        """Devuelve la descripción de la asignatura."""

        return self.descripcion

    def get_id_profesor(self):
        """Devuelve el ID del profesor asignado a la asignatura."""

        return self.id_profesor
    
    def set_id_asignatura(self, id_asignatura):
        """Establece un nuevo ID para la asignatura."""

        self.id_asignatura=id_asignatura
    
    def set_nombre(self, nombre):
        """Establece un nuevo nombre para la asignatura."""

        self.nombre=nombre
    
    def set_descripcion(self, descripcion):
        """Establece una nueva descripción para la asignatura."""

        self.descripcion=descripcion
    
    def set_id_profesor(self, id_profesor):
        """Establece el ID de un nuevo profesor para la asignatura."""

        self.id_profesor=id_profesor

    #FUNCIONES/METODOS
    
    def verdatos(self): 
        """Imprime los datos de la asignatura."""

        print("\n id: "+str(self.id_asignatura)+"\n Nombre: "+str(self.nombre)+"\n Desrcipción: "+str(self.descripcion)+"\n Id_Profesor: "+str(self.id_profesor))

    def matricular_alumno(self, alumno):
        """Matricula un alumno en la asignatura si no está ya matriculado."""

        if alumno not in self.alumnos_matriculados:
            self.alumnos_matriculados.append(alumno) #Añadir el alumno a la lista si no esta en ella de antemano
            alumno.matricular_en_asignatura(self) #esto lo que hace es registrar al alumno en una asignatura en particular
            print("Alumno "+alumno.nombre+" ya esta matriculado/a en "+self.nombre)

    def ver_alumnos(self):
        """Imprime la lista de alumnos matriculados en la asignatura."""

        if self.alumnos_matriculados: #Si hay datos en alumnos matriculados 
            print("Alumnos matriculados en "+ self.nombre) #Escibimos esto
            for alumno in self.alumnos_matriculados: #recorremos la lista alumnos matriculados
                print("- "+ alumno.get_nombre()+"\n- Dni: "+alumno.get_dni()+"\n") #Cogemos el nombre y el dni de esa lista

        else:
            print("No hay alumnos matriculados en "+self.nombre)
    
    def asignar_profesor_a_asignatura(self, profesor):
        """Asigna un profesor a la asignatura utilizando el DNI del profesor."""

        self.id_profesor=profesor.get_dni() #Asignamos el dni del profesor a la asignatura
        print("Profesor "+profesor.nombrecompleto+" asignado a "+self.nombre) #Mostramos que el profesor ha sido asignado a la asignatura

class Programa:
    """Clase que representa el programa de gestión de alumnos, profesores y asignaturas."""

    def __init__(self, listaA, listaP, listaAsig, listaAlum, listaAsigAlum):    
        """Inicializa el programa con las listas de alumnos, profesores, asignaturas y notas."""

        self.listaA = listaA #lista de alumnos
        self.listaP = listaP #lista de profesores
        self.listAsig = listaAsig #lista de asignatura
        self.listAlum = listaAlum #lista de alumnos
        self.listAsigAlum=listaAsigAlum #Lista para las asignaturas de los alumnos

    #FUNCIONES/METODOS
    def vermenu(self):
        """Muestra el menú del programa."""

        print("----- Menú del Programa -----")
        print("1) Ver Alumnos")
        print("2) Ver Profesor")
        print("3) Ver Asignaturas")
        print("4) Alta Alumno")
        print("5) Alta Profesor")
        print("6) Alta Asignatura")
        print("7) Baja Profesor")
        print("8) Baja Alumno")
        print("9) Baja Asignatura")
        print("10) Ver notas (alumno)")
        print("11) Agregar nota a alumno")
        print("12) Ver mis asignaturas (alumno)")
        print("13) Ver mis profesores (alumno)")
        print("14) Matricular alumno (asignatura)")
        print("15) Ver alumnos (asignatura)")
        print("16) Asignar profesor (asignatura)")  
        print("17) Ver sueldo (profesor)")
        print("18) Modificar usuario")
        print("19) Modificar profesor")
        print("20) Modificar asignatura")
        print("21) Salir") 

    def veralumnos(self):
        """Muestra todos los alumnos registrados."""
        for alumno in self.listaA: #recorre la lista y despues nos da sus datos llamando a la funcion
           alumno.verdatos()
    
    def verprofesores(self):
        """Muestra todos los profesores registrados."""
        for profe in self.listaP: #recorre la lista y despues nos da sus datos llamando a la funcion
            profe.verdatos()
        
    def verAsig(self):
        """Muestra todas las asignaturas registradas."""
        for asignatura in self.listAsig: #recorre la lista y despues nos da sus datos llamando a la funcion
           asignatura.verdatos()
            
    def altaAlumno(self, dni, nombre):
        """Crea y añade un alumno a la lista, si no existe ya."""

        alumno = Alumno(dni, nombre)
        if alumno not in self.listaA: #Si el alumno no esta en la lista de alumnos
            self.listaA.append(alumno) #Lo añadimos
            print("Alumno "+nombre+" añadido") #Y mostramos que ha sido añadido
    
    def altaProfesor(self, dni, nombrecompleto):
        """Crea y añade un profesor a la lista."""

        profesor=Profesor(dni, nombrecompleto)
        self.listaP.append(profesor)
        print("El profesor "+nombrecompleto+" ha sido añadido")
    
    def altaAsig(self, id, nombre, descripcion, id_profesor):
        """Crea y añade una asignatura a la lista."""

        asignatura=Asignatura(id, nombre, descripcion, id_profesor)
        self.listAsig.append(asignatura)
        print("La asignatura "+nombre+" ha sido añadida")
    
    def baja_profesor(self, dni):
        """Elimina un profesor de la lista comparando su DNI."""

        for profesor in self.listaP: #Recorremos la lista de profesores
            if profesor.get_dni() == dni: #Si el dni del profesor coincide con el dni que le pasamos
                self.listaP.remove(profesor) #Lo eliminamos
                print("Profesor "+profesor.get_nombrecompleto()+" eliminado") #Y mostramos que ha sido eliminado
                break
                
    def baja_alumno(self, dni):
        """Elimina un alumno de la lista comparando su DNI."""

        for alumno in self.listaA: #Recorremos la lista de alumnos
            if alumno.get_dni() == dni: #Si el dni del alumno coincide con el dni que le pasamos
                self.listaA.remove(alumno) #Lo eliminamos
                print("Alumno "+alumno.get_nombre()+" eliminado") #Y mostramos que ha sido eliminado
                break
    
    def baja_asignatura(self, id_asignatura):
        """Elimina una asignatura de la lista comparando su ID."""
        for asignatura in self.listAsig: #Recorremos la lista de asignaturas
            if asignatura.get_id_asignatura() == id_asignatura: #Si el id de la asignatura coincide con el id que le pasamos
                self.listAsig.remove(asignatura)
                print("Asignatura "+asignatura.get_nombre()+" eliminada") #Y mostramos que ha sido eliminada
                break
        
        
        
    def agregar_nota(self, listaAsigAlum):
        """Solicita al usuario los datos para agregar una nota a un alumno y la añade a la lista de notas."""

        dni_alumno = input("Dime el DNI del alumno: ") #pedimos por un input el dni, asignatura, nota
        asignatura = input("Dime la asignatura: ")
        nota = float(input("Dime la nota: "))

        listaAsigAlum.append({"dni_alumno":dni_alumno,"asignatura":asignatura,"nota":nota}) #añadimos a la lista de diccionarios
        
        print(listaAsigAlum)

        print("Han sido añadidas correctamente")
        
    def ver_notas_alumno(self, dni_alumno, nombre):
        """Muestra las notas de un alumno identificado por su DNI."""


        encontrado = False #Esto es para que si no encuentra el alumno me muestre un mensaje de error

        for diccionario in self.listAsigAlum: #recorremos la lista de diccionarios

            if diccionario["dni_alumno"] == dni_alumno: # si coindice el dni que he pasado con el almacenado pues paso a la siguiente
                
                if not encontrado:  #Si no se ha encontrado aún, se imprime el mensaje
                    
                    encontrado = True #si lo encuentra pues me lo printea
                    
                    print("Las notas del alumno "+ nombre +" con dni "+ dni_alumno + " son: ") #me printea esto 
                
            print("Asignatura: "+diccionario["asignatura"]+":"+str(diccionario["nota"])) #me printea esto

        # Si no hemos encontrado al alumno, mostramos un mensaje de error
        if not encontrado:
            print("El alumno con dni "+dni_alumno+" no ha sido encontrado.")
            
    def asignarprofesor(self, dni):
        """Asigna un profesor a una asignatura, buscando al profesor por su DNI."""

        profesor_encontrado = None #Esto es para que si no encuentra el profesor me muestre un mensaje de error
        
        for profesor in self.listaP:  # Recorremos la lista de profesores
            
            if profesor.get_dni() == dni:  # Comparamos el dni del profesor
                
                profesor_encontrado = profesor # Guardamos el profesor
                
                break # Salimos del bucle
            
        if profesor_encontrado: # Si el profesor ha sido encontrado
            print(f"Profesor {profesor_encontrado.get_nombrecompleto()} encontrado") # Mostramos el nombre del profesor
            
            nombre_asignatura = input("Dime el nombre de la asignatura: ") # Pedimos el nombre de la asignatura
            
            for asignatura in self.listAsig:  # Recorremos la lista de asignaturas
                
                if asignatura.get_nombre().lower() == nombre_asignatura.lower(): # Comparamos el nombre de la asignatura
                    
                    asignatura.asignar_profesor_a_asignatura(profesor_encontrado)  # Asignamos el profesor a la asignatura
            print("Profesor asignado correctamente")
        else:
            print("Profesor no encontrado")
    
    def ver_alumnos_asignatura(self, asignatura):
        """Muestra los alumnos matriculados en una asignatura especifica"""

        #Comprobamos que la lista no esta vacia

        if asignatura.alumnos_matriculados:

            #si hay alumnos matriculados, recorremos la lista de alumnos

            for alumno in asignatura.alumnos_matriculados: 

                print("- "+alumno.nombre) #imprime el nombre del alumno

        else: #sino pues le pones un mensaje de error

            print("No hay alumnos matriculados en esta asignatura")
    
    def modificar_profesor(self, dni):
        """Modifica el nombre de un profesor identificándolo por su DNI."""

        
        encontrado = False # Variable para verificar si encontramos al alumno
        
        nombre_anterior = "" #Guardamos el nombre anterior del profesor
        
        for profesor in self.listaP: #Recorremos la lista en busca del profesor o mas especificamente en el dni del profesor

            if profesor.get_dni() == dni: #comparamos que el dni del profesor extraido de la lista self.listaP con el que nosotros ponemos y si hay concordancia ponemos el print siguiente
                
                encontrado=True #Si lo encuentra, se pone a True
                
                nombre_anterior = profesor.get_nombrecompleto() #Guardamos el nombre del profesor, para mostrarlo después
                
                print("Profesor encontrado: "+profesor.get_nombrecompleto()) #Printeamos que lo ha encontrado

                nuevo_nombre=input("Dime el nuevo nombre del profesor: ") #Despues de eso le paso el input para poner el nuevo nombre

                profesor.set_nombrecompleto(nuevo_nombre)# Y ya lo que hace es coger el nuevo nombre y sobreescribir el que habia antes

                print("El profesor "+nombre_anterior+" ha sido modificado a "+ nuevo_nombre) #Y ya printeo el resultado de como quedaría el cambio
        
        if not encontrado: #Si no encuentra la variable pues me imprime este error
            print("No se ha encontrado un profesor con dni "+dni)   

    def modificar_alumno(self, dni):
        """Modifica el nombre de un alumno identificado por su DNI."""

        
        encontrado = False # Variable para verificar si encontramos al alumno
        
        nombre_anterior = "" #Guardamos el nombre anterior del alumno
        
        for alumno in self.listaA: #Recorremos la lista en busca del alumno o mas especificamente en el dni del alumno

            if alumno.get_dni() == dni: #comparamos que el dni del alumno extraido de la lista self.listaP con el que nosotros ponemos y si hay concordancia ponemos el print siguiente
                
                encontrado=True #Si lo encuentra, se pone a True
                
                nombre_anterior = alumno.get_nombre() #Guardamos el nombre del alumno, para mostrarlo después
                
                print("Alumno encontrado: "+ str(alumno.get_nombre())) #Printeamos que lo ha encontrado

                nuevo_nombre=input("Dime el nuevo nombre del alumno: ") #Despues de eso le paso el input para poner el nuevo nombre

                alumno.set_nombre(nuevo_nombre) # Y ya lo que hace es coger el nuevo nombre y sobreescribir el que habia antes

                print("El alumno "+nombre_anterior+" ha sido modificado a "+ nuevo_nombre) #Y ya printeo el resultado de como quedaría el cambio
        
        if not encontrado: #Si no encuentra la variable pues me imprime este error
            print("No se ha encontrado un alumno con dni "+dni)
    
    
    def modificar_asignatura(self, id_asignatura):
        """Modifica el nombre de una asignatura identificándola por su ID."""
       
        encontrado= False # Variable para verificar si encontramos la asignatura
        nombre_anterior = "" #Guardamos el nombre anterior de la asignatura
        
        # Comprobamos las asignaturas y vemos si el id coincide
        
        if asignatura1.get_id_asignatura() == id_asignatura:
            
            encontrado = True #Si lo encuentra, se pone a True
            
            nombre_anterior = asignatura1.get_nombre() #Guardamos el nombre del alumno, para mostrarlo después
            
            print("Asignatura encontrada: "+asignatura1.get_nombre()) #Printeamos que lo ha encontrado   
            
            nuevo_nombre = input("Dime el nuevo nombre de la asignatura: ") #Despues de eso le paso el input para poner el nuevo nombre
            
            asignatura1.set_nombre(nuevo_nombre) # Y ya lo que hace es coger el nuevo nombre y sobreescribir el que habia antes
            
            print("La asignatura "+ nombre_anterior+ " ha sido modificada a " +nuevo_nombre) #Y ya printeo el resultado de como quedaría el cambio
            
        
        elif asignatura2.get_id_asignatura() == id_asignatura: # Comprobamos las asignaturas y vemos si el id coincide
            
            encontrado = True #Si lo encuentra, se pone a True
            
            nombre_anterior = asignatura2.get_nombre() #Guardamos el nombre del alumno, para mostrarlo después
            
            print("Asignatura encontrada: "+asignatura2.get_nombre()) #Printeamos que lo ha encontrado
            
            nuevo_nombre = input("Dime el nuevo nombre de la asignatura: ") #Despues de eso le paso el input para poner el nuevo nombre
            
            asignatura2.set_nombre(nuevo_nombre) # Y ya lo que hace es coger el nuevo nombre y sobreescribir el que habia antes
            
            print("La asignatura "+ nombre_anterior+ " ha sido modificada a " +nuevo_nombre) #Y ya printeo el resultado de como quedaría el cambio
        
        elif asignatura3.get_id_asignatura() == id_asignatura: # Comprobamos las asignaturas y vemos si el id coincide
            
            encontrado = True #Si lo encuentra, se pone a True
            
            nombre_anterior = asignatura3.get_nombre() #Guardamos el nombre del alumno, para mostrarlo después
            
            print("Asignatura encontrada: "+asignatura3.get_nombre()) #Printeamos que lo ha encontrado
            
            nuevo_nombre = input("Dime el nuevo nombre de la asignatura: ") #Despues de eso le paso el input para poner el nuevo nombre
            
            asignatura3.set_nombre(nuevo_nombre) # Y ya lo que hace es coger el nuevo nombre y sobreescribir el que habia antes
            
            print("La asignatura "+ nombre_anterior+ " ha sido modificada a " +nuevo_nombre)  #Y ya printeo el resultado de como quedaría el cambio

        if not encontrado: #Si no encuentra la variable pues me imprime este error
            print("No se ha encontrado una asignatura con id "+id_asignatura)
    
    def ver_misprofesores(self, nombre):
        """Muestra los profesores de las asignaturas en las que está matriculado un alumno, identificándolo por su nombre."""

    
        for alumno in self.listaA:  # Recorremos la lista de alumnos
            
            if alumno.get_nombre() == nombre:  # Si el nombre del alumno coincide con el nombre que le pasamos
                
                if alumno.asignaturas:  # Si el alumno tiene asignaturas matriculadas
                    
                    for asignatura in alumno.asignaturas:  # Recorremos las asignaturas del alumno
                        
                        for profesor in self.listaP:  # Recorremos la lista de profesores
                            
                            if profesor.get_dni() == asignatura.get_id_profesor():  # Si el dni del profesor coincide con el id del profesor de la asignatura
                                
                                print("Profesor de "+ asignatura.get_nombre()+": "+profesor.get_nombrecompleto())  # Mostramos el nombre del profesor
                                
                else:
                    print("El alumno"+ nombre +"no está matriculado en ninguna asignatura") # Si el alumno no tiene asignaturas matriculadas, mostramos un mensaje de error
    
#MAIN

listaA=[] #Esto sera una lista de alumnos
listaP=[] #Esto sera una lista de profesores
listAsig=[] #Esto sera una lista de asignaturas
listAlum=[] #Esto sera una lista de alumnos
listaAsigAlum=[] #Esto sera una lista de diccionarios

#Creamos la instancia de programa para poder trabajar mejor
programa=Programa(listaA, listaP, listAsig, listAlum, listaAsigAlum)

#Creamos las 3 asignaturas 
asignatura1=Asignatura(1,"lengua","Aqui das lengua", 3)
asignatura2=Asignatura(2,"matematicas","Aqui das matemáticas",4)
asignatura3=Asignatura(3,"plastica","Aqui das plastica",5)

#creamos los 3 profesores
profesor1=Profesor("96452718", "Juan pascual")
profesor2=Profesor("96451518", "Hector namito" )
profesor3=Profesor("96892718", "Amador rivas")

#Añadimos a su lista correspondiente
listaP.append(profesor1)
listaP.append(profesor2)
listaP.append(profesor3)


#La añadimos a su lista correspondiente
listAsig.append(asignatura1)
listAsig.append(asignatura2)
listAsig.append(asignatura3)

#Creamos los 20 alumnos
alumno1 = Alumno("12345", "Carlos")
alumno2 = Alumno("67890", "Ana")
alumno3 = Alumno("11223", "José")
alumno4 = Alumno("44556", "Anaz")
alumno5 = Alumno("77889", "Luis")
alumno6 = Alumno("99100", "Elena")
alumno7 = Alumno("22334", "Pablo")
alumno8 = Alumno("55667", "Laura")
alumno9 = Alumno("88990", "Javier")
alumno10 = Alumno("10112", "Carmen")
alumno11 = Alumno("13141", "Diego")
alumno12 = Alumno("15161", "Isabel")
alumno13 = Alumno("17181", "Fernando")
alumno14 = Alumno("19101", "Andrea")
alumno15 = Alumno("20212", "Ricardo")
alumno16 = Alumno("22232", "Natalia")
alumno17 = Alumno("24252", "Hugo")
alumno18 = Alumno("26272", "Beatriz")
alumno19 = Alumno("28292", "Manuel")
alumno20 = Alumno("30312", "Silvia")

#Los agregamos a sus listas correspondientes
listaA.append(alumno1)
listaA.append(alumno2)
listaA.append(alumno3)
listaA.append(alumno4)
listaA.append(alumno5)
listaA.append(alumno6)
listaA.append(alumno7)
listaA.append(alumno8)
listaA.append(alumno10)
listaA.append(alumno11)
listaA.append(alumno12)
listaA.append(alumno13)
listaA.append(alumno14)
listaA.append(alumno15)
listaA.append(alumno16)
listaA.append(alumno17)
listaA.append(alumno18)
listaA.append(alumno19)
listaA.append(alumno20)



#menú
while True:

    programa.vermenu()
    opcion=int(input("Elige una opcion: "))

    if opcion == 1:
        #Ver Alumnos
        programa.veralumnos()

        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 2:
        #ver profesores
        programa.verprofesores()

        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 3:
        #ver asignaturas
        programa.verAsig()
        input("Pulsa enter para volver a menú: ")
        programa.vermenu()

    elif opcion == 4:
        #alta alumno
        dni=input("Dime un dni:")
        nombre=input("Dime un nombre: ")
        programa.altaAlumno(dni, nombre)

        input("Pulsa enter para volver a menú: ")
        programa.vermenu()

    elif opcion == 5:
        #alta profesor
        dni=input("Dime un dni:")
        nombrecompleto=input("Dime un nombre completo: ")
        programa.altaProfesor(dni, nombrecompleto)

        input("Pulsa enter para volver a menú")
        programa.vermenu()
    elif opcion == 6:
        #alta Asignatura
        id=input("Dime un id:")
        nombre=input("Dime un nombre: ").capitalize()
        descripcion=input("Dime una descripcion: ")
        id_profesor=input("Dime el id del profesor: ")
        programa.altaAsig(id, nombre, descripcion, id_profesor)
        input("Pulsa enter para volver a menú")
        programa.vermenu()
    elif opcion == 7:
        #Baja Profesor
        dni=input("Dime un dni: ")
        programa.baja_profesor(dni)
        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 8:
        #Baja Alumno
        dni=input("Dime un dni: ")
        programa.baja_alumno(dni)
        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 9:
        #Baja Asignatura
        id_asignatura=input("Dime un id de asignatura: ")
        programa.baja_asignatura(id_asignatura)
        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 10:
        #ver notas (alumno)
        dni=input("Dime un dni: ")
        nombre=input("Dime un nombre: ").capitalize()
        programa.ver_notas_alumno(dni, nombre)

        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 11:
        #agregar nota a alumno
        programa.agregar_nota(listaAsigAlum)

        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 12:
        #Ver mis asignaturas (alumno)
        nombre=input("Dime el nombre: ").capitalize()

        
        if nombre == nombre:
            alumno10.ver_alumno_asignaturas_matriculadas()
        elif nombre == nombre:
            alumno1.ver_alumno_asignaturas_matriculadas()
        elif nombre == nombre:
            alumno18.ver_alumno_asignaturas_matriculadas()


        input("Pulsa enter para volver a menú: ")
        programa.vermenu()

    elif opcion == 13:
        # Ver mis profesores (alumno)
        nombre=input("Dime el nombre: ").capitalize()
                
        programa.ver_misprofesores(nombre)  
        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 14:
        #Matricular alumno en una asignatura
        asignatura1.matricular_alumno(alumno1)
        asignatura1.matricular_alumno(alumno7)
        asignatura1.matricular_alumno(alumno18)
        asignatura1.matricular_alumno(alumno10)

        asignatura2.matricular_alumno(alumno3)
        asignatura2.matricular_alumno(alumno13)
        asignatura2.matricular_alumno(alumno10)

        asignatura3.matricular_alumno(alumno12)
        asignatura3.matricular_alumno(alumno8)
        asignatura3.matricular_alumno(alumno19)
        asignatura3.matricular_alumno(alumno10)
        asignatura3.matricular_alumno(alumno15)
        
        print("Alumnos matriculados correctamente en sus respectivas asignaturas")

        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 15:
        #Alumnos matriculados en una asignatura
        nombre_asignatura=input("Dime un nombre de cualquier asignatura: ").lower()

        #Lo que hacemos aqui es pedir el nombre de la asignatura mediante input y despues compara que si es el nombre es igual pues vamos llamando a las funciones para que no llame a todas a la vez sino a la que le pido que me enseñe

        if nombre_asignatura == "lengua":
            
            asignatura1.ver_alumnos()
            
        elif nombre_asignatura == "matematicas":
            
            asignatura2.ver_alumnos()
            
        elif nombre_asignatura == "plastica":
            
            asignatura3.ver_alumnos()
            
        else:
            print("Asignatura no reconocida")

        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
        opcion=input("Elige una opcion: ")
    elif opcion == 16:
        #asignar profesor
        dni=input("Dime un dni: ")

        programa.asignarprofesor(dni)
        
        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 17:
        #ver sueldo (profesor)
        nombre=input("Dime un nombre: ").capitalize()
        
        if nombre == profesor1.get_nombrecompleto(): #Si el nombre es igual al nombre del profesor
            
            print("Sueldo del maestro "+profesor1.get_nombrecompleto()+": ") #Printeamos el nombre del profesor
            
            profesor1.versueldo() #Y llamamos a la función para que nos muestre el sueldo
            
        elif nombre == profesor2.get_nombrecompleto():  
            
            print("Sueldo del maestro "+profesor2.get_nombrecompleto()+": ")
            
            profesor2.versueldo()
            
        elif nombre == profesor3.get_nombrecompleto():
            
            print("Sueldo del maestro "+profesor3.get_nombrecompleto()+": ")
            
            profesor3.versueldo()
            
        else:
            print("Profesor no encontrado")
            
        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 18:
        #modificar usuario
        dni=input("Dime un dni: ")
        programa.modificar_alumno(dni)
        
        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 19:
        #modificar profesor
        dni=input("Dime un dni: ")
        programa.modificar_profesor(dni)

        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 20:
        #modificar asignatura
        id_asignatura=int(input("Dime un id de asignatura: "))
        programa.modificar_asignatura(id_asignatura)

        input("Pulsa enter para volver a menú: ")
        programa.vermenu()
    elif opcion == 21:
        break