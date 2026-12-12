"""Módulo de envío de correos electrónicos mediante SMTP."""

import os
import smtplib
from email.message import EmailMessage

from dotenv import load_dotenv


def enviar_correo_bienvenida(destinatario: str, nombre: str) -> None:
    """Envía un correo de bienvenida tras registrar un usuario.

    Args:
        destinatario (str): Correo electrónico del nuevo usuario.
        nombre (str): Nombre registrado del usuario.

    Raises:
        EnvironmentError: Si faltan credenciales SMTP en el archivo .env.
        smtplib.SMTPException: Si ocurre un fallo en el servidor de correo.
        OSError: Si no se logra establecer conexión de red con el servidor.
    """
    load_dotenv()

    smtp_host = os.getenv("SMTP_HOST", "").strip()
    smtp_port = os.getenv("SMTP_PORT", "").strip()
    smtp_user = os.getenv("SMTP_USER", "").strip()
    smtp_password = os.getenv("SMTP_PASSWORD", "").strip()

    if not all([smtp_host, smtp_port, smtp_user, smtp_password]):
        raise EnvironmentError(
            "Faltan variables de configuración SMTP en el archivo .env."
        )

    mensaje = EmailMessage()
    mensaje["Subject"] = "¡Bienvenido/a! Registro confirmado"
    mensaje["From"] = smtp_user
    mensaje["To"] = destinatario
    mensaje.set_content(
        f"Hola, {nombre}:\n\n"
        "¡Te damos la bienvenida! Tu registro en nuestro sistema se ha "
        "completado con éxito.\n\n"
        "Saludos cordiales."
    )

    with smtplib.SMTP(smtp_host, int(smtp_port), timeout=10) as servidor:
        servidor.starttls()
        servidor.login(smtp_user, smtp_password)
        servidor.send_message(mensaje)