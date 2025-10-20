import tkinter as tk
from tkinter import messagebox

# Esta funcion lo que hace es recoger el nombre del usuario y si no hay nombre nos muestra un mensaje de advertencia
def resultado():
    nom = nombre.get().strip()
    if not nom:
        messagebox.showwarning("Nombre", "Introduce tu nombre.")
        return
    puntos = sum(1 for var, correcta in respuestas if var.get() == correcta) # Esta variable lo que hace es sumar 1 por cada respuesta correcta y despues te muestra un mensaje
    messagebox.showinfo("Resultado", f"{nom}, tu puntuación es: {puntos}/10")

# Array de preguntas con una lista de opciones y marcamos cual es la correcta
preguntas = [
    ("Capital de Francia", ["Madrid", "París", "Roma"], 1),
    ("5 x 3", ["10", "15", "20"], 1),
    ("Planeta rojo", ["Venus", "Marte", "Júpiter"], 1),
    ("Autor de 'Cien años de soledad'", ["Benedetti", "García Márquez", "Allende"], 1),
    ("Gas del aire", ["Oxígeno", "Nitrógeno", "Hidrógeno"], 1),
    ("12 / 4", ["2", "3", "6"], 1),
    ("Idioma de Brasil", ["Portugués", "Español", "Inglés"], 0),
    ("Instrumento de cuerdas", ["Batería", "Guitarra", "Flauta"], 1),
    ("Día de Navidad", ["24 dic", "25 dic", "31 dic"], 1),
    ("Océano más grande", ["Atlántico", "Pacífico", "Índico"], 1),
]

ventana = tk.Tk()
ventana.title("Examen tkinter")

# Hacemos un label para el titulo
nombreCompleto=tk.Label(ventana, text="Nombre completo:").grid(row=0, column=0, columnspan=2, sticky="w", padx=10)

# Hacemos un entry para que el usuario pueda introducir su nombre
nombre = tk.Entry(ventana, width=40)
# Con el grid lo que hacemos es colocar el entry en la fila 1 y columna 0, y que ocupe dos columnas
nombre.grid(row=1, column=0, columnspan=2, padx=10, pady=5, sticky="w")

#Lista para almacenar las respuestas
respuestas = []

# Crear 2 columnas con 5 preguntas cada una
for i in range(len(preguntas)):
    fila = 2 + (i % 5) * 4 # Para que cada pregunta ocupe 4 filas
    columna = 0 if i < 5 else 1 # Alternar entre columna 0 y 1 para las preguntas
    texto, opciones, correcta = preguntas[i] # Lo que ponemos en la variable texto, opciones y correcta es lo que nos devuelve el array de preguntas
    pregunta=tk.Label(ventana, text=f"{i+1}. {texto}").grid(row=fila, column=columna, sticky="w", padx=10, pady=(5, 0)) # Aqui hacemos un label para cada pregunta
    
    var = tk.IntVar(value=-1) # Basicamente esto lo que hace es no ponernos niguna respuest por defecto
    respuestas.append((var, correcta)) #Añadimos la variable para que no nos de fallo y también guardamos la respuesta correcta para que las vaya almacenando
    
    for i in range(3): # Creamos 3 opciones para cada pregunta
        
        # Creamos un radiobutton para cada opción de respuesta
        opcionPregunta=tk.Radiobutton(ventana, text=opciones[i], variable=var, value=i).grid( 
            row=fila + i + 1, column=columna, sticky="w", padx=30
        )


# Botón al final para que nos de el resultado
tk.Button(ventana, text="Obtener Resultado", command=resultado).grid(row=25, column=0, columnspan=2, pady=15)

ventana.mainloop()
