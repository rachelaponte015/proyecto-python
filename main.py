"""Punto de entrada principal de la aplicación CRUD de usuarios con Flet."""

import os
import sys

if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
    os.add_dll_directory(sys._MEIPASS)
    argon_dir = os.path.join(sys._MEIPASS, "_argon2_cffi_bindings")
    if os.path.isdir(argon_dir):
        os.add_dll_directory(argon_dir)

import flet as ft

from config.database import validar_variables_entorno
from views.terminal_views import iniciar_menu
from views.user_views import construir_interfaz


def main() -> None:
    """Valida el entorno e inicia la interfaz seleccionada."""
    try:
        validar_variables_entorno()
    except (EnvironmentError, ValueError) as exc:
        print(f"[ERROR DE CONFIGURACIÓN]: {exc}")
        sys.exit(1)

    if "--cli" in sys.argv:
        iniciar_menu()
    else:
        ft.run(construir_interfaz, view=ft.AppView.WEB_BROWSER)


if __name__ == "__main__":
    main()