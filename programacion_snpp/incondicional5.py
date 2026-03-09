lado = 4
caracter = "*"

print(f"Cuadrado de {lado}x{lado}:")
for i in range(lado):
    for j in range(lado):
        print(caracter, end=" ") 
    print() 

altura = 4
caracter = "*"

print(f"Triángulo de altura {altura}:")
for i in range(1, altura + 1):
    for j in range(i):
        print(caracter, end=" ")
    print()
