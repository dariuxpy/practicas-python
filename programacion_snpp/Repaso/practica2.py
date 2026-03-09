#Escriba un programa para validar si los datos de acceso (usuario y contraseña) se encuentran en el diccionario.
#Validar a solo 3 intentos erroneos de contraseña utilizando ciclo while.

# Diccionario con usuarios y contraseñas
usuarios ={
    "juan": "1234",
    "maria": "abcd",
    "carlos": "pass2024"
}

# Solicitar usuario
usuario = input("Ingrese su usuario: ")

# Verificar si el usuario existe
if usuario in usuarios:
    intentos = 0
    acceso = False

    # Permitir solo 3 intentos
    while intentos < 3 and not acceso:
        contraseña = input("Ingrese su contraseña: ")

        if contraseña == usuarios[usuario]:
            print("Acceso concedido")
            acceso = True
        else:
            intentos += 1
            print(f"Contraseña incorrecta. Intento {intentos} de 3")

    if not acceso:
        print("Demasiados intentos fallidos")
else:
    print("El usuario no existe")