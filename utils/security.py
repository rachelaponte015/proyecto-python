"""Módulo de seguridad para generar hashes de contraseñas con Argon2."""

from argon2 import PasswordHasher

# Instancia global de Argon2id, genera una sal aleatoria distinta en cada llamada
hasher = PasswordHasher()


def hash_contrasena(contrasena: str) -> str:
    """Genera un hash seguro con sal individual a partir de una contraseña.

    Cada ejecución genera una sal criptográfica aleatoria diferente, por lo
    que dos contraseñas iguales producirán hashes distintos.

    Args:
        contrasena (str): Contraseña en texto plano.

    Returns:
        str: Hash codificado con el algoritmo, parámetros, sal y resultado.
    """
    return hasher.hash(contrasena)
    