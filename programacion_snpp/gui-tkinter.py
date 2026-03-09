from tkinter import *
from tkinter import ttk

def saludar():
    print("Saldo Actual: 2000")

ventana = Tk()
ventana.title("Login")
ventana.geometry("400x300")

frm = ttk.Frame(ventana, padding=10)
frm.grid()

ttk.Label(frm, text="Descubre el texto").grid(column=0, row=0)
ttk.Button(frm, text="Ver Saldo", command=saludar).grid(column=1, row=0)

ventana.mainloop()