import csv
from pathlib import Path

RUTA_CSV = Path(__file__).resolve().parent / "contactos.csv"
CAMPOS = ["nombre", "telefono", "correo"]


def listar_contactos():
    with RUTA_CSV.open("r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        return list(lector)


def agregar_contacto(nombre, telefono, correo):
    with RUTA_CSV.open("a", encoding="utf-8", newline="") as archivo:
        writer = csv.DictWriter(archivo, fieldnames=CAMPOS)
        writer.writerow({"nombre": nombre, "telefono": telefono, "correo": correo})


def cargar_contactos():
    if not RUTA_CSV.exists():
        with RUTA_CSV.open("w", encoding="utf-8", newline="") as archivo:
            writer = csv.DictWriter(archivo, fieldnames=CAMPOS)
            writer.writeheader()
        return []


def ingresar_opcion(texto):
    while True:
        try:
            opcion = int(input(texto))
            if 1 <= opcion <= 5:
                return opcion
            else:
                print("Por favor, ingrese una opción válida.")
        except ValueError:
            print("Por favor, ingrese un número válido.")


def menu_opciones():
    print("Seleccione una opción:")
    print("1. Agregar contacto")
    print("2. Mostrar contactos")
    print("3. Buscar contacto")
    print("4. Eliminar contacto")
    print("5. Salir")


def validar_nombre(nombre):
    if not nombre.strip():
        print("El nombre no puede estar vacío.")
        return False
    if not nombre.replace(" ", "").isalpha():
        print("El nombre solo puede contener letras y espacios.")
        return False
    return True


def validar_telefono(telefono):
    if not telefono.isdigit():
        print("El teléfono solo puede contener números.")
        return False
    if len(telefono) == 9:
        print("El teléfono debe tener entre 9 dígitos.")
        return False
    return True


def agregar_contacto_logica():
    nombre = input("Ingrese el nombre del contacto: ")
    telefono = input("Ingrese el teléfono del contacto: ")
    correo = input("Ingrese el correo del contacto: ")
    agregar_contacto(nombre, telefono, correo)


def opciones(opcion):
    match opcion:
        case 1:
            # Agregar contacto
            print("Agregar contacto")
        case 2:
            # Mostrar contactos
            print("Mostrar contactos")
        case 3:
            # Buscar contacto
            print("Buscar contacto")
        case 4:
            # Eliminar contacto
            print("Eliminar contacto")
        case 5:
            # Salir
            print("Saliendo del programa...")


if __name__ == "__main__":
    # Incializa el archivo CSV si no existe y carga los contactos
    cargar_contactos()

    # Bucle principal del programa
    while True:
        menu_opciones()
        opcion = ingresar_opcion("Ingrese una opción (1-5): ")
        opciones(opcion)
        if opcion == 5:
            break
