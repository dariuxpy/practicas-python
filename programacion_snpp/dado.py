import os
import time
import random

def lanzar_dado():
    n = random.randint(1,6)
    print("El dado esta cayendo....")
    time.sleep(0.5)
    print(f"Salio el número: {n}")
    return n

while True:
    op = int(input("Elige el numero del dado: "))
    if op >=1 and op <= 6:
        os.system("cls")    
        dado = lanzar_dado()
        if op == dado:
            print("Ganaste!!!!")
            print("Gracias por participar :)")
            break
        else:
            print("Perdiste, vuelve a intentarlo :(")

    else:
        print("ERROR!!")