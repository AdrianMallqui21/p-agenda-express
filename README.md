# AgendaExpress

Agenda de contactos para la terminal, desarrollada en Python. Permite agregar, listar, buscar, editar y eliminar contactos. Los datos se guardan en un archivo CSV y se recuperan al volver a abrir el programa.

## Requisitos

- Python 3.10 o posterior. El menú utiliza `match` y `case`.
- El módulo `csv` viene incluido en Python. Puedes ejecutar el programa sin instalar dependencias.

## Cómo ejecutar el programa

Clona el repositorio y abre su carpeta. Sustituye la URL del ejemplo por la de tu repositorio de GitHub.

```powershell
git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git AgendaExpress
cd AgendaExpress
python main.py
```

Si en Windows usas el lanzador `py`, ejecuta `py main.py`.

Si ya creaste un entorno virtual `.venv`, puedes usar su intérprete directamente desde PowerShell:

```powershell
.\.venv\Scripts\python.exe main.py
```

## Uso

| Opción | Acción |
| --- | --- |
| 1 | Agregar un contacto con nombre, teléfono y correo. |
| 2 | Mostrar todos los contactos guardados. |
| 3 | Buscar contactos por una parte del nombre. |
| 4 | Eliminar un contacto por su nombre completo. |
| 5 | Editar un contacto identificado por su nombre completo. |
| 6 | Salir del programa. |

La búsqueda parcial ignora las mayúsculas y minúsculas. Por ejemplo, `ana` encuentra tanto a `Ana Casa` como a `Mariana Trabajo`. Al editar o eliminar, ingresa el nombre completo tal como está guardado. Cada teléfono debe tener nueve dígitos y ser único.

## Almacenamiento

En la primera ejecución se crea `contactos.csv` junto al archivo principal, con las columnas `nombre`, `telefono` y `correo`. Cada alta, edición o eliminación se guarda en ese archivo.

Para compartir el proyecto en GitHub, agrega `.venv/` y `contactos.csv` a `.gitignore`. Si quieres incluir datos de demostración, usa un archivo de ejemplo con contactos ficticios.

## Prueba rápida

1. Agrega a `Ana Casa` con el teléfono `012345678` y el correo `ana@example.com`.
2. Busca `ANA` y comprueba que aparezca el contacto.
3. Intenta registrar otro contacto con el mismo teléfono y comprueba que se rechace.
4. Edita el contacto, cierra el programa y vuelve a abrirlo. Usa la opción 2 para verificar que se guardaron los cambios.
5. Elimina el contacto usando el nombre con el que quedó registrado y comprueba que ya no aparezca en la lista.

## Autor

Desarrollado por **Adrian Raul Mallqui Huarcaya** para la actividad de Adviento 2026 de **@DampestLabs**.
