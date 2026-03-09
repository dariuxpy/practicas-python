#Leer tres notas por teclado y cargarlos en una lista. 
#Validar que las notas estén en el rango de 1 a 5. 
#Calcular el promedio y si está aprobado o reprobado.
#Si el promedio es mayor a 1.7 entonces aprobado sino reprobado.

#promedio y estado
notas = []
TAM = 3
sumatoria = 0

for x in range(TAM):
    nota = 0
    while nota < 1 or nota > 5:
        nota = int(input(f"Nota: {x + 1}: "))

    notas.append(nota)

for x in range(len(notas)):
    sumatoria = sumatoria + notas[x]

print("----ESTADISTICAS-----")
print(f"Promedio: {sumatoria / TAM}")
estado = ""
if(float(sumatoria / TAM) >1.7):
    estado = "APROBADO"
else:
    estado ="REPROBADO"

print(f"Estado: {estado}")