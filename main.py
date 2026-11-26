
import json

videojuegos = {}


def cargar_datos():
    try:
        with open("catalogo.json", "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

            # Convertimos las claves a números enteros
            videojuegos_cargados = {}

            for identificador, juego in datos.items():
                videojuegos_cargados[int(identificador)] = juego

            return videojuegos_cargados

    except FileNotFoundError:
        print("No existe un archivo de datos. Se creará uno nuevo.")
        return {}


def guardar_datos(datos):
    with open("catalogo.json", "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

    print("Datos guardados correctamente.")


def generar_id(datos):
    if len(datos) == 0:
        return 1

    return max(datos.keys()) + 1


def insertar_elemento(datos):

    print("\n--- AÑADIR VIDEOJUEGO ---")

    nombre = input("Nombre del videojuego: ").strip()

    if nombre == "":
        print("Error: el nombre no puede estar vacío.")
        return

    plataforma = input("Plataforma: ").strip()
    genero = input("Género: ").strip()
    estado = input("Estado (Pendiente/Jugando/Completado): ").strip()

    try:
        valoracion = int(input("Valoración (0-10): "))

        if valoracion < 0 or valoracion > 10:
            print("Error: la valoración debe estar entre 0 y 10.")
            return

    except ValueError:
        print("Error: debes introducir un número.")
        return

    identificador = generar_id(datos)

    datos[identificador] = {
        "nombre": nombre,
        "plataforma": plataforma,
        "genero": genero,
        "estado": estado,
        "valoracion": valoracion
    }

    print(f"\nVideojuego '{nombre}' añadido correctamente.")
    print(f"Identificador asignado: {identificador}")

    guardar_datos(datos)


def mostrar_todos(datos):
    """Muestra la colección completa de videojuegos."""

    print("\n========== MI COLECCIÓN ==========")

    if len(datos) == 0:
        print("La colección está vacía.")
        return

    for identificador, juego in datos.items():
        print(f"\nID: {identificador}")
        print(f"Nombre: {juego['nombre']}")
        print(f"Plataforma: {juego['plataforma']}")
        print(f"Género: {juego['genero']}")
        print(f"Estado: {juego['estado']}")
        print(f"Valoración: {juego['valoracion']}/10")

    print("\n==================================")


def main():
    """Ejecuta la aplicación GameTracker."""

    global videojuegos

    print("================================")
    print("       BIENVENIDO A GAMETRACKER")
    print("================================")

    videojuegos = cargar_datos()

    print(f"\nVideojuegos registrados: {len(videojuegos)}")

mostrar_todos(videojuegos)

insertar_elemento(videojuegos)

guardar_datos(videojuegos)

mostrar_todos(videojuegos)


if __name__ == "__main__":
    main()
