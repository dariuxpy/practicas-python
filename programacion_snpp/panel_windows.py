import os
import time

def esperar(texto):
    for x in range(5):
        os.system("cls")
        print(f"Cargando {texto} {x * 25} %")
        time.sleep(0.5)

while True:
    os.system("cls")
    print("Panel de Windows")
    op = input("1.Calc\n2.Paint\n3.Apagar\n4.No apagar\n5.Salir\nOpcion:")
    
    if op == "1":
        esperar("Calculadora")
        os.system("Calc")

    if op == "2":
        esperar("Paint")
        os.system("mspaint")

    if op == "3":
        os.system("shutdown /s")

    if op == "4":
        os.system("shutdown /h")

    if op == "5":
        print("Saliendo del panel de Windows")
        break

