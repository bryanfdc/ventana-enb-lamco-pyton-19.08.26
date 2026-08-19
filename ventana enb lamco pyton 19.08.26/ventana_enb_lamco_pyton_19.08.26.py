########Encabezado de script
import tkinter as tk
from tkinter import messagebox
###funciones secundarias 
def enviar_msjbox():
    nombre=tbNombre.get()
    messagebox.showinfo("Programacion Avanzada", "bienvenido " + nombre) 
ventana = tk.Tk()
ventana.title("actividad 02 - pantalla en blanco ")
ventana.geometry("450x250")
ventana.configure(bg="#663E78")
####elementoz graficoz
lbNombre=tk.Label(text="Nombre :")
lbNombre.place(x=60,y=60)
tbNombre=tk.Entry()
tbNombre.place(x=128,y=60)
btnAcepar=tk.Button(ventana, text="Aceptar", command=enviar_msjbox)
btnAcepar.place(x=120,y=120)
btnCerrar= tk.Button(ventana, text="Cerrar", command= ventana.quit)
btnCerrar.place(x=180,y=120)
ventana.mainloop()