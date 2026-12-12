"""Vista por terminal (CLI) para la gestión de usuarios."""

import getpass
import textwrap

from controllers.user_controllers import (
    procesar_actualizacion,
    procesar_busqueda_id,
    procesar_creacion,
    procesar_eliminacion,
    procesar_listado,
)


def iniciar_menu() -> None:
    """Inicia el bucle principal del menú en la terminal."""
    while True:
        opcion = menu()
        if opcion == "6":
            print("Saliendo del gestor...")
            break
        selector_vistas(opcion)


def menu() -> str:
    """Muestra las opciones disponibles y captura la elección del usuario."""
    mensaje = textwrap.dedent("""\
        =====================================
          Bienvenido al gestor de usuarios
        =====================================
        1. Crear usuario
        2. Listar usuarios activos
        3. Consultar usuario por ID
        4. Actualizar usuario
        5. Eliminar usuario
        6. Salir

        Elige una opción: """)
    return input(mensaje).strip()


def selector_vistas(opcion: str) -> None:
    """Redirige a la vista correspondiente según la opción elegida."""
    match opcion:
        case "1":
            vista_crear()
        case "2":
            vista_listar()
        case "3":
            vista_buscar()
        case "4":
            vista_actualizar()
        case "5":
            vista_eliminar()
        case _:
            print("\n> Opción no válida. Intenta de nuevo.")


def vista_crear() -> None:
    """Solicita los datos para registrar un nuevo usuario."""
    nombre = input("Nombre completo: ")
    correo = input("Correo electrónico: ")
    contrasena = getpass.getpass("Contraseña (mínimo 12 caracteres): ")

    _, mensaje = procesar_creacion(nombre, correo, contrasena)
    print(f"\n> {mensaje}")


def vista_listar() -> None:
    """Muestra los usuarios activos paginados de 10 en 10."""
    pagina = 1
    while True:
        exito, mensaje, datos = procesar_listado(pagina, por_pagina=10)
        if not exito:
            print(f"\n> {mensaje}")
            return
        if datos["total_registros"] == 0:
            print("\n> No hay usuarios activos registrados.")
            return

        print(
            f"\n--- Página {datos['pagina']} de {datos['total_paginas']} "
            f"(Total: {datos['total_registros']}) ---"
        )
        for usuario in datos["usuarios"]:
            print(
                f"ID: {usuario['id']} | Nombre: {usuario['nombre']} "
                f"| Correo: {usuario['correo']}"
            )

        nav = input("\n[S]iguiente, [A]nterior o [V]olver: ").strip().lower()
        if nav == "s" and pagina < datos["total_paginas"]:
            pagina += 1
        elif nav == "a" and pagina > 1:
            pagina -= 1
        else:
            break


def vista_buscar() -> None:
    """Consulta y muestra un usuario activo por su ID."""
    id_texto = input("ID del usuario a consultar: ")
    exito, mensaje, usuario = procesar_busqueda_id(id_texto)

    if exito and usuario:
        print(
            f"\n> ID: {usuario['id']} | Nombre: {usuario['nombre']} "
            f"| Correo: {usuario['correo']}"
        )
    else:
        print(f"\n> {mensaje}")


def vista_actualizar() -> None:
    """Solicita el ID y los nuevos datos para editar un usuario activo."""
    id_texto = input("ID del usuario a actualizar: ")
    exito, mensaje, usuario = procesar_busqueda_id(id_texto)
    if not exito or not usuario:
        print(f"\n> {mensaje}")
        return

    print("Deja el campo vacío para conservar el valor actual.")
    nombre = input(f"Nombre [{usuario['nombre']}]: ").strip() or usuario["nombre"]
    correo = input(f"Correo [{usuario['correo']}]: ").strip() or usuario["correo"]
    contrasena = getpass.getpass("Nueva contraseña (opcional): ")

    _, mensaje = procesar_actualizacion(usuario["id"], nombre, correo, contrasena)
    print(f"\n> {mensaje}")


def vista_eliminar() -> None:
    """Solicita el ID y realiza el borrado lógico del usuario."""
    id_texto = input("ID del usuario a eliminar: ")
    exito, mensaje, usuario = procesar_busqueda_id(id_texto)
    if not exito or not usuario:
        print(f"\n> {mensaje}")
        return

    _, mensaje = procesar_eliminacion(usuario["id"])
    print(f"\n> {mensaje}")