#escritura
fichero = open('data.txt', 'w')
texto = input('introduce un texto a guardar: ')
fichero.write(texto)
fichero.close()

#append, actualizar fichero
fichero = open('data.txt','a')

texto = input("Agrege otro texto: ")
fichero.write(f"{texto}")
fichero.close()

#leer fichero
fichero = open('data.txt', 'r')
for x in fichero:
    print(x)
fichero.close() 