pi = 3.14

def menu():
    print("\n--- Menú de Cálculos Geométricos ---")
    print("1.Calcular area Triángulo")
    print("2.Calcular perímetro Triángulo")
    print("3.Calcular area Rectángulo")
    print("4.Calcular perímetro Rectángulo")
    print("5.Calcular area Círculo (Elipse)")
    print("6.Calcular perímetro Círculo (Elipse)")
    print("0.Salir")
    op = input("Opción: ")
    return op

def getAreaTriangulo(base, altura):
    return (base * altura) / 2

def getPerimetroTriangulo(lado1, lado2, lado3):
    return lado1 + lado2 + lado3

def getAreaRectangulo(largo, ancho):
    return largo * ancho

def getPerimetroRectangulo(largo, ancho):
    return (largo + ancho) * 2

def getAreaElipse(radio):
    return pi * (radio ** 2)

def getPerimetroElipse(radio):
    return 2 * pi * radio

if __name__ == "__main__":
    while True:
        op = menu()
        
        if op == "1":
            base = float(input("Base: "))
            altura = float(input("Altura: "))
            resultado = getAreaTriangulo(base, altura)
            print(f"El área es {resultado} u²")
            
        elif op == "2":
            l1 = float(input("Lado 1: "))
            l2 = float(input("Lado 2: "))
            l3 = float(input("Lado 3: "))
            resultado = getPerimetroTriangulo(l1, l2, l3)
            print(f"El perímetro es {resultado} u")
            
        elif op == "3":
            largo = float(input("Largo: "))
            ancho = float(input("Ancho: "))
            resultado = getAreaRectangulo(largo, ancho)
            print(f"El área del rectángulo es {resultado} u²")
            
        elif op == "4":
            largo = float(input("Largo: "))
            ancho = float(input("Ancho: "))
            resultado = getPerimetroRectangulo(largo, ancho)
            print(f"El perímetro del rectángulo es {resultado} u")
            
        elif op == "5":
            radio = float(input("Radio: "))
            resultado = getAreaElipse(radio)
            print(f"El área del círculo es {resultado} u²")
            
        elif op == "6":
            radio = float(input("Radio: "))
            resultado = getPerimetroElipse(radio)
            print(f"El perímetro del círculo es {resultado} u")
            
        elif op == "0":
            print("Saliendo del programa")
            break
        else:
            print("Opción no válida, intenta de nuevo")