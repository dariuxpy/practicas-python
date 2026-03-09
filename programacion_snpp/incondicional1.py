num1= int(input("Ingrese num1:"))
num2= int(input("Ingrese num2:"))
print("----------SI ES MAYOR O NO ------------")
if num1 > num2:
    print(f"{num1} es mayor a {num2}")
    if num1 % 2 ==0:
         print("--------SI ES PAR O NO--------------")
         print(f"el num1: {num1} es par")
    else:
         print(f"el num1: {num1} es impar")
elif num1 < num2:
      print(f"{num2} es mayor a {num1}")
      if num2 % 2 ==0:
           print("--------SI ES PAR O NO--------------")
           print(f"El num2: {num2} es par")
      else:
           print(f"el nuM2: {num2} es impar")
else:
     print("Ambos numeros son iguales")