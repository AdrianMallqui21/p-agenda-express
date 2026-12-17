import csv
from pathlib import Path

RUTA_CSV = Path(__file__).resolve().parent / "contactos.csv"
CAMPOS = ["nombre", "telefono", "correo"]


# Funciones para manejar contactos
def cargar_contactos():
    if not RUTA_CSV.exists():
        with RUTA_CSV.open("w", encoding="utf-8", newline="") as archivo:
            writer = csv.DictWriter(archivo, fieldnames=CAMPOS)
            writer.writeheader()
        return []


def listar_contactos():
    with RUTA_CSV.open("r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        return list(lector)


def agregar_contacto(nombre, telefono, correo):
    with RUTA_CSV.open("a", encoding="utf-8", newline="") as archivo:
        writer = csv.DictWriter(archivo, fieldnames=CAMPOS)
        writer.writerow({"nombre": nombre, "telefono": telefono, "correo": correo})


def buscar_contacto(buscado):
    buscado = buscado.strip().casefold()
    resultados = []
    for contacto in listar_contactos():
        if buscado in contacto["nombre"].casefold():
            resultados.append(contacto)

    return resultados


def imprimir_contactos(contactos, titulo):
    print(f"\n{titulo}")
    for contacto in contactos:
        print(
            f"Nombre: {contacto['nombre']}, "
            f"Teléfono: {contacto['telefono']}, "
            f"Correo: {contacto['correo']}"
        )


def encontrar_posicion(nombre, contactos):
    for i, contacto in enumerate(contactos):
        if contacto["nombre"].casefold() == nombre.casefold():
            return i
    return -1


def eliminar_contacto(nombre):
    contactos = listar_contactos()
    posicion = encontrar_posicion(nombre, contactos)
    if posicion == -1:
        print("No se encontró el contacto.")
        return False
    contactos.pop(posicion)
    with RUTA_CSV.open("w", encoding="utf-8", newline="") as archivo:
        writer = csv.DictWriter(archivo, fieldnames=CAMPOS)
        writer.writeheader()
        writer.writerows(contactos)
    return True


def editar_contacto(nombre, nuevo_nombre, nuevo_telefono, nuevo_correo):
    contactos = listar_contactos()
    posicion = encontrar_posicion(nombre, contactos)
    if posicion == -1:
        print("No se encontró el contacto.")
        return False
    contactos[posicion] = {
        "nombre": nuevo_nombre,
        "telefono": nuevo_telefono,
        "correo": nuevo_correo,
    }
    with RUTA_CSV.open("w", encoding="utf-8", newline="") as archivo:
        writer = csv.DictWriter(archivo, fieldnames=CAMPOS)
        writer.writeheader()
        writer.writerows(contactos)
    return True


# Funciones para validar los datos de entrada
def validar_busqueda(buscado):
    if not buscado.strip():
        print("El nombre a buscar no puede estar vacío.")
        return False
    if not buscado.replace(" ", "").isalpha():
        print("El nombre a buscar solo puede contener letras y espacios.")
        return False
    return True


def validar_nombre(nombre):
    contactos = listar_contactos()
    nombres_existentes = [contacto["nombre"].casefold() for contacto in contactos]
    if not validar_busqueda(nombre):
        return False

    if nombre.casefold() in nombres_existentes:
        print("El nombre ya existe en la lista de contactos.")
        return False
    return True


def validar_telefono(telefono):
    contactos = listar_contactos()
    telefonos_existentes = [contacto["telefono"] for contacto in contactos]

    if not telefono.isdigit():
        print("El teléfono solo puede contener números.")
        return False
    if len(telefono) != 9:
        print("El teléfono debe tener entre 9 dígitos.")
        return False
    if telefono in telefonos_existentes:
        print("El teléfono ya existe en la lista de contactos.")
        return False
    return True


def validar_correo(correo):
    if "@" not in correo or "." not in correo:
        print("El correo debe contener '@' y '.'")
        return False
    return True


def validar_ingresos():
    nombre = input("Ingrese el nombre del contacto: ")
    if not validar_nombre(nombre):
        return
    telefono = input("Ingrese el teléfono del contacto: ")
    if not validar_telefono(telefono):
        return
    correo = input("Ingrese el correo del contacto: ")
    if not validar_correo(correo):
        return

    return nombre, telefono, correo


def agregar_contacto_logica():
    nombre, telefono, correo = validar_ingresos()
    if not (nombre and telefono and correo):
        return
    agregar_contacto(nombre, telefono, correo)


# Funciones para manejar el menú y las opciones
def ingresar_opcion(texto):
    while True:
        try:
            opcion = int(input(texto))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Por favor, ingrese una opción válida.")
        except ValueError:
            print("Por favor, ingrese un número válido.")


def menu_opciones():
    print("\nSeleccione una opción:")
    print("1. Agregar contacto")
    print("2. Mostrar contactos")
    print("3. Buscar contacto")
    print("4. Eliminar contacto")
    print("5. Editar contacto")
    print("6. Salir")


def opciones(opcion):
    match opcion:
        case 1:
            # Agregar contacto
            agregar_contacto_logica()
        case 2:
            # Mostrar contactos
            listar = listar_contactos()
            if not listar:
                print("No hay contactos para mostrar.")
            else:
                imprimir_contactos(listar, "Lista de contactos:")
        case 3:
            # Buscar contacto
            buscado = input("Ingrese el nombre del contacto a buscar: ")
            if not validar_busqueda(buscado):
                return
            else:
                resultados = buscar_contacto(buscado)
                if not resultados:
                    print("No se encontraron contactos con ese nombre.")
                else:
                    imprimir_contactos(resultados, "Resultados de la búsqueda:")
        case 4:
            # Eliminar contacto
            nombre = input("Ingrese el nombre del contacto a eliminar: ")
            if not validar_busqueda(nombre):
                return
            else:
                if eliminar_contacto(nombre):
                    print("Contacto eliminado exitosamente.")
                else:
                    print("No se pudo eliminar el contacto.")
        case 5:
            # Editar contacto
            buscado = input("Ingrese el nombre del contacto a buscar: ")
            if not validar_busqueda(buscado):
                return
            nuevo_nombre, nuevo_telefono, nuevo_correo = validar_ingresos()
            if not (nuevo_nombre and nuevo_telefono and nuevo_correo):
                return
            else:
                if editar_contacto(buscado, nuevo_nombre, nuevo_telefono, nuevo_correo):
                    print("Contacto editado exitosamente.")
                else:
                    print("No se pudo editar el contacto.")
        case 6:
            # Salir
            print("Saliendo del programa...")
            creditos()


# Crédito del programa
def creditos():
    print("\nAgendaExpress")
    print("Desarrollado por Adrian Raul Mallqui Huarcaya")
    print("Actividad de Adviento 2026 · @DampestLabs")


# Punto de entrada del programa
if __name__ == "__main__":
    # Incializa el archivo CSV si no existe y carga los contactos
    cargar_contactos()

    # Bucle principal del programa
    while True:
        menu_opciones()
        opcion = ingresar_opcion("Ingrese una opción (1-6): ")
        opciones(opcion)
        if opcion == 6:
            break
