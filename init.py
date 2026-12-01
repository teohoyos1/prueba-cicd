import tkinter as tk
from tkinter import messagebox

def saludar():
    nombre = caja.get() or "mundo"
    version = 1.0
    messagebox.showinfo("Saludo", f"¡Hola, {nombre}! Esto corre fuera de la consola, versión: {version}")

ventana = tk.Tk()
ventana.title("App Nativa")
ventana.geometry("300x150")

tk.Label(ventana, text="Escribe tu nombre:").pack(pady=5)
caja = tk.Entry(ventana)
caja.pack(pady=5)
tk.Button(ventana, text="Saludar", command=saludar).pack(pady=10)

ventana.mainloop()