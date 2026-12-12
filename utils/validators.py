"""Módulo de validación de datos de entrada para la entidad Usuario."""

import re

# Expresión regular para nombres, solo letras y espacios.
NOMBRE_REGEX = re.compile(
    r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+(?:\s+[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+)*$"
)

# Expresión regular para validar formato estándar de correo.
CORREO_REGEX = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

# Expresión regular para contraseña: mínimo 12 caracteres sin espacios, con al menos una letra, un número y un símbolo.
CONTRASENA_REGEX = re.compile(
    r"^(?=.*[A-Za-z])(?=.*\d)(?=.*[^A-Za-z\d\s])\S{12,}$"
)


def validar_nombre(nombre: str) -> bool:
    """Verifica que el nombre contenga solo letras y espacios.

    Args:
        nombre (str): Nombre ingresado por el usuario.

    Returns:
        bool: True si es válido y contiene solo letras y espacios,
            False en caso contrario.
    """
    if not nombre or not nombre.strip():
        return False

    return bool(NOMBRE_REGEX.match(nombre.strip()))


def validar_correo(correo: str) -> bool:
    """Comprueba que el correo electrónico cumpla con un formato válido.

    Args:
        correo (str): Dirección de correo electrónico a evaluar.

    Returns:
        bool: True si el formato es válido, False en caso contrario.
    """
    if not correo or not correo.strip():
        return False

    return bool(CORREO_REGEX.match(correo.strip()))


def validar_contrasena(contrasena: str) -> bool:
    """Verifica que la contraseña cumpla con longitud y complejidad mínimas.

    Args:
        contrasena (str): Contraseña en texto plano ingresada.

    Returns:
        bool: True si tiene 12 o más caracteres e incluye letras, números y
            símbolos, False en caso contrario.
    """
    if not contrasena:
        return False

    return bool(CONTRASENA_REGEX.match(contrasena))