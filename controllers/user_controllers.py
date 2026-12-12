"""Módulo controlador (MVC) que coordina la lógica y validaciones del CRUD."""

import math
import smtplib

from mysql.connector import Error

from models.user_models import (
    actualizar_usuario,
    crear_usuario,
    eliminar_usuario,
    listar_usuarios_paginados,
    obtener_usuario_por_id,
)
from utils.correo import enviar_correo_bienvenida
from utils.security import hash_contrasena
from utils.validators import (
    validar_contrasena,
    validar_correo,
    validar_nombre,
)


def procesar_creacion(
    nombre: str, correo: str, contrasena: str
) -> tuple[bool, str]:
    """Valida, cifra, registra un usuario y envía su correo de bienvenida.

    Args:
        nombre (str): Nombre ingresado.
        correo (str): Correo electrónico ingresado.
        contrasena (str): Contraseña en texto plano.

    Returns:
        tuple[bool, str]: Estado de la operación y mensaje descriptivo.
    """
    if not validar_nombre(nombre):
        return False, "El nombre solo puede contener letras y espacios."

    if not validar_correo(correo):
        return False, "El formato del correo electrónico no es válido."

    if not validar_contrasena(contrasena):
        return (
            False,
            "La contraseña debe tener mínimo 12 caracteres, incluir letras, "
            "números y símbolos (sin espacios).",
        )

    try:
        password_hash = hash_contrasena(contrasena)
        nuevo_id = crear_usuario(nombre, correo, password_hash)
    except ValueError as exc:
        return False, str(exc)
    except Error as exc:
        print(f"[ERROR BD]: {exc}")
        return False, "Error de base de datos."

    try:
        enviar_correo_bienvenida(correo.strip(), nombre.strip())
        return True, f"Usuario registrado con éxito (ID: {nuevo_id})."
    except (EnvironmentError, smtplib.SMTPException, OSError) as exc:
        print(f"[ERROR CORREO]: {exc}")
        return True, (
            f"Usuario registrado (ID: {nuevo_id}), pero no se pudo "
            "enviar el correo."
        )


def procesar_listado(
    pagina: int = 1, por_pagina: int = 5
) -> tuple[bool, str, dict]:
    """Obtiene los usuarios activos de una página y calcula la paginación.

    Args:
        pagina (int): Número de página solicitada.
        por_pagina (int): Cantidad máxima de registros por página.

    Returns:
        tuple[bool, str, dict]: Estado, mensaje y diccionario con usuarios,
            página actual, total de páginas y total de registros.
    """
    try:
        usuarios, total_registros = listar_usuarios_paginados(
            pagina, por_pagina
        )
        total_paginas = max(1, math.ceil(total_registros / por_pagina))

        if pagina > total_paginas:
            pagina = total_paginas
            usuarios, total_registros = listar_usuarios_paginados(
                pagina, por_pagina
            )

        datos = {
            "usuarios": usuarios,
            "pagina": pagina,
            "total_paginas": total_paginas,
            "total_registros": total_registros,
        }
        return True, "", datos
    except Error as exc:
        print(f"[ERROR BD]: {exc}")
        return False, "No se pudo cargar la lista de usuarios.", {}


def procesar_busqueda_id(id_texto: str) -> tuple[bool, str, dict | None]:
    """Valida el ID ingresado y consulta un usuario activo.

    Args:
        id_texto (str): Texto ingresado en el campo de búsqueda.

    Returns:
        tuple[bool, str, dict | None]: Estado, mensaje y datos del usuario.
    """
    id_limpio = id_texto.strip()
    if not id_limpio.isdigit() or int(id_limpio) <= 0:
        return False, "El ID debe ser un número entero positivo.", None

    try:
        usuario = obtener_usuario_por_id(int(id_limpio))
    except Error as exc:
        print(f"[ERROR BD]: {exc}")
        return False, "Error al buscar el usuario.", None

    if not usuario:
        return False, "No se encontró un usuario activo con ese ID.", None

    return True, "Usuario encontrado.", usuario


def procesar_actualizacion(
    usuario_id: int,
    nombre: str,
    correo: str,
    nueva_contrasena: str,
) -> tuple[bool, str]:
    """Valida y actualiza los datos de un usuario activo.

    Args:
        usuario_id (int): ID del usuario que se está editando.
        nombre (str): Nuevo nombre del usuario.
        correo (str): Nuevo correo electrónico.
        nueva_contrasena (str): Nueva contraseña o cadena vacía para mantener.

    Returns:
        tuple[bool, str]: Estado de la operación y mensaje descriptivo.
    """
    if not validar_nombre(nombre):
        return False, "El nombre solo puede contener letras y espacios."

    if not validar_correo(correo):
        return False, "El formato del correo electrónico no es válido."

    password_hash = None
    if nueva_contrasena:
        if not validar_contrasena(nueva_contrasena):
            return (
                False,
                "La nueva contraseña debe tener mínimo 12 caracteres, "
                "incluir letras, números y símbolos (sin espacios).",
            )
        password_hash = hash_contrasena(nueva_contrasena)

    try:
        actualizado = actualizar_usuario(
            usuario_id, nombre, correo, password_hash
        )
        if actualizado:
            return True, "Usuario actualizado correctamente."
        return False, "No se encontró el usuario activo para actualizar."
    except ValueError as exc:
        return False, str(exc)
    except Error as exc:
        print(f"[ERROR BD]: {exc}")
        return False, "No se pudo actualizar el usuario en la base de datos."


def procesar_eliminacion(usuario_id: int) -> tuple[bool, str]:
    """Ejecuta el borrado lógico de un usuario activo.

    Args:
        usuario_id (int): ID del usuario a eliminar.

    Returns:
        tuple[bool, str]: Estado de la operación y mensaje descriptivo.
    """
    try:
        if eliminar_usuario(usuario_id):
            return True, "Usuario eliminado con éxito."
        return False, "No se pudo eliminar el usuario."
    except Error as exc:
        print(f"[ERROR BD]: {exc}")
        return False, "No se pudo eliminar el usuario en la base de datos."