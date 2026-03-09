### Strings o cadenas de texto
nombre = "Dario"
apellido = 'escobar'

print(nombre + " " + apellido)
texto = "Este texto \n tiene salto de lineas y \t tabulacion"
print(texto)

#formatos
user, password, email = "moios", 12345, "admin@gmail.com"
print("Su usuario y contraseña son {} {} y su email {}".format(user, password, email))
print("Su usuario y contraseña sn %s %d y su email %s" % (user, password, email))
print("Su usuario y contraseña son " + user + " " + str(password) + " y su email" + email)
print(f"Su usuario y contraseña son {user} {password} y email {email}")