import random
x = 10 
calificaciones = [random.randint(1, 5) for _ in range(x)]
promedio = sum(calificaciones)/len(calificaciones)
print("Calificaciones de los Alumnos de Programacion Python")
print("----------------------------------------------------")
for i in range(x):
    print(f"Alumno" + str(i+1) + ": " + str(calificaciones[i]))
print("-----------------------------------------------------")
print(f"Promedio final: {promedio}")