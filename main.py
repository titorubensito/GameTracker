
import json

# Diccionario principal de videojuegos
videojuegos = {}


# CARGAR DATOS DESDE JSON
def cargar_datos():
    """Carga los videojuegos guardados en el archivo JSON."""
    try:
        with open("videojuegos.json", "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

            # Convertimos las claves del JSON a números enteros
            videojuegos_cargados = {}

            for identificador, juego in datos.items():
                videojuegos_cargados[int(identificador)] = juego

            return videojuegos_cargados

    except FileNotFoundError:
        print("No se encuentra el archivo JSON. Se creará uno nuevo.")
        return {}

    except (json.JSONDecodeError, ValueError):
        print("Error al leer el archivo JSON.")
        return {}


# GUARDAR DATOS EN JSON
def guardar_datos(datos):
    """Guarda todos los videojuegos en el archivo JSON."""
    with open("videojuegos.json", "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)


# GENERAR IDENTIFICADOR
def generar_id(datos):
    """Genera un identificador único para cada videojuego."""
    if len(datos) == 0:
        return 1

    return max(datos.keys()) + 1


# INSERTAR VIDEOJUEGO
def insertar_elemento(datos):
    """Solicita los datos de un videojuego y lo añade a la colección."""

    print("\n--- AÑADIR VIDEOJUEGO ---")

    nombre = input("Nombre: ").strip()

    if nombre == "":
        print("Error: el nombre no puede estar vacío.")
        return

    plataforma = input("Plataforma: ").strip()
    if plataforma == "":
        print("Error: la plataforma no puede estar vacía.")
        return

    genero = input("Género: ").strip()
    if genero == "":
        print("Error: el género no puede estar vacío.")
        return

    estado = input("Estado (Pendiente/Jugando/Completado): ").strip().capitalize()

    if estado not in ["Pendiente", "Jugando", "Completado"]:
        print("Error: estado no válido.")
        return

    # Validamos que la valoración sea un número entre 0 y 10
    try:
        valoracion = int(input("Valoración (0-10): "))

        if valoracion < 0 or valoracion > 10:
            print("Error: la valoración debe estar entre 0 y 10.")
            return

    except ValueError:
        print("Error: debes introducir un número.")
        return

    identificador = generar_id(datos)

    # Añadimos el videojuego al diccionario
    datos[identificador] = {
        "nombre": nombre,
        "plataforma": plataforma,
        "genero": genero,
        "estado": estado,
        "valoracion": valoracion
    }

    guardar_datos(datos)

    print("\nVideojuego añadido correctamente.")
    print("ID asignado:", identificador)


# BUSCAR VIDEOJUEGO
def buscar_elemento(datos):
    """Busca un videojuego por su identificador o nombre."""

    print("\n--- BUSCAR VIDEOJUEGO ---")
    criterio = input("Introduce el ID o el nombre: ").strip()

    # Primero intentamos buscar por ID
    try:
        identificador = int(criterio)

        if identificador in datos:
            print("\nVideojuego encontrado:")
            mostrar_elemento(identificador, datos[identificador])
            return datos[identificador]

    except ValueError:
        pass

    # Si no es un ID, buscamos por nombre
    for identificador, juego in datos.items():
        if criterio.lower() in juego["nombre"].lower():
            print("\nVideojuego encontrado:")
            mostrar_elemento(identificador, juego)
            return juego

    print("No se ha encontrado ningún videojuego.")
    return None


# MOSTRAR LOS DATOS DE UN VIDEOJUEGO
def mostrar_elemento(identificador, juego):
    """Muestra los datos de un videojuego individual."""

    print("------------------------------")
    print("ID:", identificador)
    print("Nombre:", juego["nombre"])
    print("Plataforma:", juego["plataforma"])
    print("Género:", juego["genero"])
    print("Estado:", juego["estado"])
    print("Valoración:", str(juego["valoracion"]) + "/10")
    print("------------------------------")


# MODIFICAR VIDEOJUEGO
def modificar_elemento(datos):
    """Permite modificar los datos de un videojuego."""

    print("\n--- MODIFICAR VIDEOJUEGO ---")

    try:
        identificador = int(input("Introduce el ID del videojuego: "))

        if identificador not in datos:
            print("No existe ningún videojuego con ese ID.")
            return

        juego = datos[identificador]

        print("\n¿Qué dato quieres modificar?")
        print("1. Nombre")
        print("2. Plataforma")
        print("3. Género")
        print("4. Estado")
        print("5. Valoración")

        opcion = int(input("Selecciona una opción: "))

        if opcion == 1:
            nuevo_dato = input("Nuevo nombre: ").strip()

            if nuevo_dato == "":
                print("El nombre no puede estar vacío.")
                return

            juego["nombre"] = nuevo_dato

        elif opcion == 2:
            nuevo_dato = input("Nueva plataforma: ").strip()

            if nuevo_dato == "":
                print("La plataforma no puede estar vacía.")
                return

            juego["plataforma"] = nuevo_dato

        elif opcion == 3:
            nuevo_dato = input("Nuevo género: ").strip()

            if nuevo_dato == "":
                print("El género no puede estar vacío.")
                return

            juego["genero"] = nuevo_dato

        elif opcion == 4:
            nuevo_dato = input("Nuevo estado: ").strip().capitalize()

            if nuevo_dato not in ["Pendiente", "Jugando", "Completado"]:
                print("Estado no válido.")
                return

            juego["estado"] = nuevo_dato

        elif opcion == 5:
            nueva_valoracion = int(input("Nueva valoración (0-10): "))

            if nueva_valoracion < 0 or nueva_valoracion > 10:
                print("La valoración debe estar entre 0 y 10.")
                return

            juego["valoracion"] = nueva_valoracion

        else:
            print("Opción no válida.")
            return

        guardar_datos(datos)
        print("Videojuego modificado correctamente.")

    except ValueError:
        print("Error: debes introducir un número válido.")


# ELIMINAR VIDEOJUEGO
def eliminar_elemento(datos):
    """Elimina un videojuego de la colección mediante su ID."""

    print("\n--- ELIMINAR VIDEOJUEGO ---")

    try:
        identificador = int(input("Introduce el ID del videojuego: "))

        # Intentamos eliminar el videojuego
        juego = datos.pop(identificador)

        guardar_datos(datos)

        print("Se ha eliminado:", juego["nombre"])

    except ValueError:
        print("Error: el ID debe ser un número.")

    except KeyError:
        print("No existe ningún videojuego con ese ID.")


# MOSTRAR TODOS LOS VIDEOJUEGOS
def mostrar_todos(datos):
    """Muestra todos los videojuegos registrados."""

    print("\n========== MI COLECCIÓN ==========")

    if len(datos) == 0:
        print("Todavía no hay videojuegos registrados.")
        return

    for identificador, juego in datos.items():
        mostrar_elemento(identificador, juego)

    print("Total de videojuegos:", len(datos))


# MENÚ PRINCIPAL
def main():
    """Ejecuta el menú principal de GameTracker."""

    videojuegos = cargar_datos()

    print("====================================")
    print("       BIENVENIDO A GAMETRACKER")
    print("====================================")

    # Repetimos el menú hasta que el usuario decida salir
    while True:

        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Añadir videojuego")
        print("2. Buscar videojuego")
        print("3. Modificar videojuego")
        print("4. Eliminar videojuego")
        print("5. Mostrar todos los videojuegos")
        print("6. Salir")

        try:
            opcion = int(input("\nSelecciona una opción: "))

            if opcion == 1:
                insertar_elemento(videojuegos)

            elif opcion == 2:
                buscar_elemento(videojuegos)

            elif opcion == 3:
                modificar_elemento(videojuegos)

            elif opcion == 4:
                eliminar_elemento(videojuegos)

            elif opcion == 5:
                mostrar_todos(videojuegos)

            elif opcion == 6:
                guardar_datos(videojuegos)
                print("\nGracias por utilizar GameTracker.")
                print("¡Hasta pronto!")
                break

            else:
                print("Opción incorrecta. Selecciona del 1 al 6.")

        except ValueError:
            print("Error: debes introducir un número.")


# Inicio del programa
if __name__ == "__main__":
    main()
