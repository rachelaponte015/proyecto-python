"""Módulo de acceso a datos (Modelo) para la gestión de usuarios en MySQL."""

from mysql.connector import Error, IntegrityError
from config.database import obtener_conexion


def crear_usuario(nombre: str, correo: str, password_hash: str) -> int:
    """Inserta un nuevo usuario en la base de datos.

    Args:
        nombre (str): Nombre validado del usuario.
        correo (str): Correo electrónico único y validado.
        password_hash (str): Hash de la contraseña generado con Argon2id.

    Returns:
        int: ID autogenerado del nuevo usuario registrado.

    Raises:
        ValueError: Si el correo electrónico ya está registrado.
        Error: Si ocurre un fallo inesperado en la base de datos.
    """
    consulta = """
        INSERT INTO `tabla-de-usuarios` (nombre, correo, password_hash)
        VALUES (%s, %s, %s)
    """
    conexion = None
    cursor = None

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute(consulta, (nombre.strip(), correo.strip(), password_hash))
        conexion.commit()
        return cursor.lastrowid
    except IntegrityError as exc:
        if conexion:
            conexion.rollback()
        raise ValueError("El correo electrónico ya está registrado.") from exc
    finally:
        if cursor:
            cursor.close()
        if conexion and conexion.is_connected():
            conexion.close()


def obtener_usuario_por_id(usuario_id: int) -> dict | None:
    """Busca un usuario activo por su identificador único.

    Args:
        usuario_id (int): ID del usuario a consultar.

    Returns:
        dict | None: Diccionario con id, nombre y correo si existe y está
            activo, o None si no se encuentra.
    """
    consulta = """
        SELECT id, nombre, correo
        FROM `tabla-de-usuarios`
        WHERE id = %s AND deleted_at IS NULL
    """
    conexion = None
    cursor = None

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor(dictionary=True)
        cursor.execute(consulta, (usuario_id,))
        return cursor.fetchone()
    except Error:
        raise
    finally:
        if cursor:
            cursor.close()
        if conexion and conexion.is_connected():
            conexion.close()


def listar_usuarios_paginados(
    pagina: int = 1, por_pagina: int = 5
) -> tuple[list[dict], int]:
    """Obtiene una página de usuarios activos y el total de registros.

    Args:
        pagina (int): Número de página a consultar (inicia en 1).
        por_pagina (int): Cantidad máxima de registros por página.

    Returns:
        tuple[list[dict], int]: Tupla con la lista de usuarios de la página
            (solo id, nombre y correo) y el total de usuarios activos.
    """
    offset = (pagina - 1) * por_pagina
    consulta_total = """
        SELECT COUNT(*) AS total
        FROM `tabla-de-usuarios`
        WHERE deleted_at IS NULL
    """
    consulta_datos = """
        SELECT id, nombre, correo
        FROM `tabla-de-usuarios`
        WHERE deleted_at IS NULL
        ORDER BY id ASC
        LIMIT %s OFFSET %s
    """
    conexion = None
    cursor = None

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor(dictionary=True)

        cursor.execute(consulta_total)
        total = cursor.fetchone()["total"]

        cursor.execute(consulta_datos, (por_pagina, offset))
        usuarios = cursor.fetchall()

        return usuarios, total
    except Error:
        raise
    finally:
        if cursor:
            cursor.close()
        if conexion and conexion.is_connected():
            conexion.close()


def actualizar_usuario(
    usuario_id: int,
    nombre: str,
    correo: str,
    password_hash: str | None = None,
) -> bool:
    """Actualiza los datos de un usuario activo en la base de datos.

    Args:
        usuario_id (int): ID del usuario a modificar.
        nombre (str): Nombre actualizado.
        correo (str): Correo electrónico actualizado.
        password_hash (str | None): Nuevo hash Argon2id si se cambió la
            contraseña, o None para conservar la actual.

    Returns:
        bool: True si el registro fue actualizado, False si no existía.

    Raises:
        ValueError: Si el nuevo correo ya pertenece a otro usuario.
        Error: Si ocurre un fallo inesperado en la base de datos.
    """
    if password_hash:
        consulta = """
            UPDATE `tabla-de-usuarios`
            SET nombre = %s, correo = %s, password_hash = %s
            WHERE id = %s AND deleted_at IS NULL
        """
        parametros = (
            nombre.strip(),
            correo.strip(),
            password_hash,
            usuario_id,
        )
    else:
        consulta = """
            UPDATE `tabla-de-usuarios`
            SET nombre = %s, correo = %s
            WHERE id = %s AND deleted_at IS NULL
        """
        parametros = (nombre.strip(), correo.strip(), usuario_id)

    conexion = None
    cursor = None

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute(consulta, parametros)
        conexion.commit()
        return cursor.rowcount > 0
    except IntegrityError as exc:
        if conexion:
            conexion.rollback()
        raise ValueError("El correo electrónico ya está registrado.") from exc
    finally:
        if cursor:
            cursor.close()
        if conexion and conexion.is_connected():
            conexion.close()


def eliminar_usuario(usuario_id: int) -> bool:
    """Realiza un borrado lógico marcando la fecha de eliminación.

    Args:
        usuario_id (int): ID del usuario activo a eliminar.

    Returns:
        bool: True si el usuario fue marcado como eliminado, False si no
            existía o ya estaba eliminado.
    """
    consulta = """
        UPDATE `tabla-de-usuarios`
        SET deleted_at = CURRENT_TIMESTAMP
        WHERE id = %s AND deleted_at IS NULL
    """
    conexion = None
    cursor = None

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute(consulta, (usuario_id,))
        conexion.commit()
        return cursor.rowcount > 0
    except Error:
        if conexion:
            conexion.rollback()
        raise
    finally:
        if cursor:
            cursor.close()
        if conexion and conexion.is_connected():
            conexion.close()
