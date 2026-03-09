num1 = int(input("numero 1: "))
num2 = int(input("numero 2: "))
menor = min(num1, num2)
mayor = max(num1, num2)
print(f"Números pares entre {menor} y {mayor}:")
for num in range(menor, mayor + 1):
    if num % 2 == 0:
        print(num)  