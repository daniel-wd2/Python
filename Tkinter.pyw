import tkinter as tk
from tkinter import messagebox

def buscar_palabra():
    texto = entrada_texto.get("1.0", tk.END).lower() # El tk .END lo hago por que garantiza que se obtenga todo el texto, osea cojo desde el primer caracter que es 1.0 hasta el final
    palabra = entrada_busqueda.get().strip().lower()
    if palabra in texto:
        messagebox.showinfo("Resultado", f"La palabra '{palabra}' fue encontrada en el texto.")
    else:
        messagebox.showinfo("Resultado", f"La palabra '{palabra}' NO fue encontrada en el texto.")

def contar_palabras():
    texto = entrada_texto.get("1.0", tk.END) # El tk .END lo hago por que garantiza que se obtenga todo el texto, osea cojo desde el primer caracter que es 1.0 hasta el final
    palabras = len(texto.split())
    messagebox.showinfo("Conteo", f"Palabras: {palabras}")

def espalindromo():
    texto = entrada_texto.get("1.0", tk.END).strip().lower() # El tk .END lo hago por que garantiza que se obtenga todo el texto, osea cojo desde el primer caracter que es 1.0 hasta el final
    if texto == texto[::-1] and texto != "":
        messagebox.showinfo("Palíndromo", "El texto es un palíndromo.")
    else:
        messagebox.showinfo("Palíndromo", "El texto NO es un palíndromo.")

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Trabajando con cadena")

# Input de texto grande
entrada_texto = tk.Text(ventana, height=10, width=60)
entrada_texto.pack(pady=10)

# Opción 1: Buscar palabra
frame_busqueda = tk.Frame(ventana)
frame_busqueda.pack(pady=5)

tk.Label(frame_busqueda, text="Palabra a buscar:").pack(side=tk.LEFT)
entrada_busqueda = tk.Entry(frame_busqueda)
entrada_busqueda.pack(side=tk.LEFT, padx=5)
btn_buscar = tk.Button(frame_busqueda, text="Buscar palabra", command=buscar_palabra)
btn_buscar.pack(side="left", padx=5)

# Opción 2: Contar caracteres y palabras
btn_contar = tk.Button(ventana, text="Contar palabras", command=contar_palabras)
btn_contar.pack(pady=5)

# Opción 3: Verificar palíndromo
btn_palindromo = tk.Button(ventana, text="¿Es palíndromo?", command=espalindromo)
btn_palindromo.pack(pady=5)

# Iniciar aplicación infinitivamente para que siempre se mantenga abierta
ventana.mainloop()
