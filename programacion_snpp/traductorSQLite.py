import sqlite3

# Crear base de datos y tabla
conexion = sqlite3.connect("bdTraductor.db")

try:
    conexion.execute("""
        CREATE TABLE traductor (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            espanol TEXT,
            ingles TEXT
        )
    """)
    print("Se creó la tabla traductor")
except sqlite3.OperationalError:
    print("La tabla traductor ya existe")

conexion.close()


# Cargar datos
conexion = sqlite3.connect("bdTraductor.db")

conexion.execute("INSERT INTO traductor (espanol, ingles) VALUES (?, ?)", ("casa", "house"))
conexion.execute("INSERT INTO traductor (espanol, ingles) VALUES (?, ?)", ("lapiz", "pen"))
conexion.execute("INSERT INTO traductor (espanol, ingles) VALUES (?, ?)", ("oro", "gold"))

conexion.commit()
conexion.close()


# Traductor
while True:
    print("\nTRADUCTOR ESPAÑOL A INGLÉS")
    palabra = input("Ingrese una palabra a traducir (o 'salir' para terminar): ")

    if palabra.lower() == "salir":
        break

    conexion = sqlite3.connect("bdTraductor.db")

    sentencia = "SELECT ingles FROM traductor WHERE espanol = ?"
    cursor = conexion.execute(sentencia, (palabra,))

    resultado = cursor.fetchone()

    if resultado:
        print(f"{palabra}: {resultado[0]}")
    else:
        print("Palabra no encontrada.")

    conexion.close()