"""Módulo de configuración y conexión a la base de datos MySQL"""

import os
import mysql.connector
from mysql.connector import Error
from mysql.connector.connection import MySQLConnection
from dotenv import load_dotenv

# Variables obligatorias definidas en el archivo .env
VARIABLES_REQUERIDAS = (
    "HOST",
    "PORT",
    "DATABASE",
    "USER",
    "PASSWORD",
)


def validar_variables_entorno() -> None:
    """Carga el archivo .env y verifica que existan las variables requeridas.

    Raises:
        EnvironmentError: Si falta alguna variable obligatoria en el entorno.
        ValueError: Si el puerto configurado en PORT no es un número entero.
    """
    load_dotenv()

    for variable in VARIABLES_REQUERIDAS:
        valor = os.getenv(variable)
        # Se permite PASSWORD vacío para entornos locales sin clave
        if valor is None or (variable != "PASSWORD" and not valor.strip()):
            raise EnvironmentError(
                f"Falta la variable de entorno requerida: {variable}"
            )

    # Validar que el puerto sea numérico antes de intentar la conexión
    if not os.getenv("PORT").strip().isdigit():
        raise ValueError("La variable PORT debe contener un número válido.")


def obtener_conexion() -> MySQLConnection:
    """Establece y devuelve una conexión activa con la base de datos MySQL.

    Returns:
        MySQLConnection: Objeto de conexión listo para ejecutar consultas.

    Raises:
        EnvironmentError: Si falta una variable en el archivo .env.
        ValueError: Si PORT no tiene un formato numérico válido.
        mysql.connector.Error: Si falla la conexión con el servidor MySQL.
    """
    validar_variables_entorno()

    try:
        conexion = mysql.connector.connect(
            host=os.getenv("HOST"),
            port=int(os.getenv("PORT")),
            database=os.getenv("DATABASE"),
            user=os.getenv("USER"),
            password=os.getenv("PASSWORD"),
        )
        return conexion
    except Error as error:
        raise Error(f"No se pudo conectar a MySQL: {error}") from error