agenda = {}

def cargar_agenda():
     nombre = input("Nombre:")
     telefono = input("Telefono:")
     agenda[nombre] = telefono

def ver_agenda():
    print(agenda)
while True:
    print("Agenda telefonica:")
    op = input("1.Cargar\n2.ver\n0.Salir\nOpcion:")
    if op == "1":
        cargar_agenda()
    elif op == "2":
        ver_agenda()
    elif op == "0":
        print("Hasta luego")
        break
    else:
        print("Opcion invalida")