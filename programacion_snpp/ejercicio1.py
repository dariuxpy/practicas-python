print("bienvenido al curso")
nombre=input("ingrese su nombre ")
print("Hola " + nombre)
dividendo=int(input("Ingrese dividendo "))
divisor=int(input("ingrese divisor "))
if divisor !=0:
    res=dividendo/divisor
else:
    res="indeterminado"
print("El resultado es"+str(res))