"""Módulo de interfaz gráfica (Vista) construida con Flet para el CRUD."""

import flet as ft

from controllers.user_controllers import (
    procesar_actualizacion,
    procesar_busqueda_id,
    procesar_creacion,
    procesar_eliminacion,
    procesar_listado,
)


def construir_interfaz(page: ft.Page) -> None:
    """Construye y renderiza la aplicación gráfica de gestión de usuarios.

    Args:
        page (ft.Page): Lienzo principal proporcionado por Flet.
    """
    page.title = "Gestión de Usuarios"
    page.theme_mode = ft.ThemeMode.DARK
    page.theme = ft.Theme(color_scheme_seed="#3772FF")
    page.bgcolor = "#080708"
    page.padding = 0
    page.spacing = 0
    page.scroll = ft.ScrollMode.AUTO

    estado = {
        "pagina": 1,
        "por_pagina": 5,
        "total_paginas": 1,
        "editando_id": None,
    }

    estilo_boton_redondeado = ft.ButtonStyle(
        shape=ft.RoundedRectangleBorder(radius=10)
    )


    def notificar(mensaje: str, es_error: bool = False) -> None:
        """Muestra una barra flotante con el resultado de la operación."""
        color_fondo = "#DF2935" if es_error else "#15803D"
        aviso = ft.SnackBar(
            content=ft.Text(
                mensaje, color="#FFFFFF", weight=ft.FontWeight.W_500
            ),
            bgcolor=color_fondo,
        )
        page.show_dialog(aviso)

    # --- Controles del formulario (Crear / Actualizar) ---
    titulo_formulario = ft.Text(
        "Registrar nuevo usuario",
        size=18,
        weight=ft.FontWeight.BOLD,
        color="#E6E8E6",
        text_align=ft.TextAlign.CENTER,
    )
    campo_nombre = ft.TextField(
        label="Nombre completo",
        bgcolor="#080708",
        border_color="#262528",
        focused_border_color="#3772FF",
        color="#E6E8E6",
        border_radius=10,
    )
    campo_correo = ft.TextField(
        label="Correo electrónico",
        bgcolor="#080708",
        border_color="#262528",
        focused_border_color="#3772FF",
        color="#E6E8E6",
        border_radius=10,
    )
    campo_contrasena = ft.TextField(
        label="Contraseña",
        password=True,
        can_reveal_password=True,
        bgcolor="#080708",
        border_color="#262528",
        focused_border_color="#3772FF",
        color="#E6E8E6",
        border_radius=10,
    )


    def limpiar_formulario(_=None) -> None:
        """Restaura el formulario al modo de creación de usuario."""
        estado["editando_id"] = None
        titulo_formulario.value = "Registrar nuevo usuario"
        campo_nombre.value = ""
        campo_correo.value = ""
        campo_contrasena.value = ""
        campo_contrasena.label = "Contraseña (mínimo 12 caracteres)"
        boton_guardar.content = "Registrar usuario"
        boton_cancelar_edicion.visible = False
        page.update()


    def preparar_edicion(usuario: dict) -> None:
        """Carga los datos de un usuario en el formulario para editarlo."""
        estado["editando_id"] = usuario["id"]
        titulo_formulario.value = f"Editando usuario (ID: {usuario['id']})"
        campo_nombre.value = usuario["nombre"]
        campo_correo.value = usuario["correo"]
        campo_contrasena.value = ""
        campo_contrasena.label = "Nueva contraseña (dejar vacío para mantener)"
        boton_guardar.content = "Guardar cambios"
        boton_cancelar_edicion.visible = True
        page.update()


    def guardar_usuario(_=None) -> None:
        """Envía los datos del formulario al controlador según el modo."""
        nombre = campo_nombre.value or ""
        correo = campo_correo.value or ""
        contrasena = campo_contrasena.value or ""

        if estado["editando_id"] is None:
            exito, mensaje = procesar_creacion(nombre, correo, contrasena)
        else:
            exito, mensaje = procesar_actualizacion(
                estado["editando_id"], nombre, correo, contrasena
            )

        notificar(mensaje, es_error=not exito)
        if exito:
            limpiar_formulario()
            cargar_tabla()

    boton_guardar = ft.Button(
        "Registrar usuario",
        bgcolor="#3772FF",
        color="#FFFFFF",
        height=44,
        style=estilo_boton_redondeado,
        on_click=guardar_usuario,
    )
    boton_cancelar_edicion = ft.OutlinedButton(
        "Cancelar edición",
        height=42,
        style=estilo_boton_redondeado,
        on_click=limpiar_formulario,
        visible=False,
    )

    # --- Controles de búsqueda y tabla paginada ---
    campo_buscar_id = ft.TextField(
        label="Buscar por ID",
        width=180,
        dense=True,
        bgcolor="#080708",
        border_color="#262528",
        focused_border_color="#3772FF",
        color="#E6E8E6",
        border_radius=10,
        content_padding=ft.Padding.symmetric(horizontal=14, vertical=10),
    )
    texto_paginacion = ft.Text(
        "Página 1 de 1 (Total activos: 0)", size=14, color="#E6E8E6"
    )
    boton_anterior = ft.OutlinedButton(
        "Anterior", style=estilo_boton_redondeado
    )
    boton_siguiente = ft.OutlinedButton(
        "Siguiente", style=estilo_boton_redondeado
    )

    tabla_usuarios = ft.DataTable(
        expand=True,
        heading_row_color="#080708",
        columns=[
            ft.DataColumn(
                ft.Text("ID", weight=ft.FontWeight.BOLD, color="#E6E8E6")
            ),
            ft.DataColumn(
                ft.Text("Nombre", weight=ft.FontWeight.BOLD, color="#E6E8E6")
            ),
            ft.DataColumn(
                ft.Text("Correo", weight=ft.FontWeight.BOLD, color="#E6E8E6")
            ),
            ft.DataColumn(
                ft.Text("Acciones", weight=ft.FontWeight.BOLD, color="#E6E8E6")
            ),
        ],
        rows=[],
    )


    def abrir_confirmacion_borrado(usuario: dict) -> None:
        """Abre un diálogo modal para confirmar el borrado lógico."""

        def cerrar_dialogo(_=None) -> None:
            page.pop_dialog()

        def confirmar_borrado(_=None) -> None:
            page.pop_dialog()
            exito, mensaje = procesar_eliminacion(usuario["id"])
            notificar(mensaje, es_error=not exito)
            if exito:
                if estado["editando_id"] == usuario["id"]:
                    limpiar_formulario()
                cargar_tabla()

        dialogo = ft.AlertDialog(
            modal=True,
            bgcolor="#121113",
            title=ft.Text("Confirmar eliminación", color="#E6E8E6"),
            content=ft.Text(
                f"¿Deseas eliminar a {usuario['nombre']} "
                f"(ID: {usuario['id']})?",
                color="#E6E8E6",
            ),
            actions=[
                ft.TextButton("Cancelar", on_click=cerrar_dialogo),
                ft.Button(
                    "Eliminar",
                    bgcolor="#DF2935",
                    color="#FFFFFF",
                    style=estilo_boton_redondeado,
                    on_click=confirmar_borrado,
                ),
            ],
        )
        page.show_dialog(dialogo)


    def renderizar_filas(usuarios: list[dict]) -> None:
        """Construye las filas visuales de la tabla a partir de los datos."""
        tabla_usuarios.rows.clear()
        for usuario in usuarios:
            tabla_usuarios.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(
                            ft.Container(
                                content=ft.Text(
                                    f"{usuario['id']}",
                                    size=12,
                                    weight=ft.FontWeight.BOLD,
                                    color="#FFFFFF",
                                ),
                                bgcolor="#3772FF",
                                padding=ft.Padding.symmetric(
                                    horizontal=10, vertical=4
                                ),
                                border_radius=8,
                            )
                        ),
                        ft.DataCell(
                            ft.Text(usuario["nombre"], color="#E6E8E6")
                        ),
                        ft.DataCell(
                            ft.Text(usuario["correo"], color="#E6E8E6")
                        ),
                        ft.DataCell(
                            ft.Row(
                                [
                                    ft.Button(
                                        "Editar",
                                        bgcolor="#FDCA40",
                                        color="#080708",
                                        style=estilo_boton_redondeado,
                                        on_click=lambda _, u=usuario: (
                                            preparar_edicion(u)
                                        ),
                                    ),
                                    ft.Button(
                                        "Eliminar",
                                        bgcolor="#DF2935",
                                        color="#FFFFFF",
                                        style=estilo_boton_redondeado,
                                        on_click=lambda _, u=usuario: (
                                            abrir_confirmacion_borrado(u)
                                        ),
                                    ),
                                ],
                                spacing=8,
                            )
                        ),
                    ]
                )
            )


    def cargar_tabla(_=None) -> None:
        """Consulta la página actual al controlador y actualiza la tabla."""
        campo_buscar_id.value = ""
        exito, mensaje, datos = procesar_listado(
            estado["pagina"], estado["por_pagina"]
        )
        if not exito:
            notificar(mensaje, es_error=True)
            return

        estado["pagina"] = datos["pagina"]
        estado["total_paginas"] = datos["total_paginas"]

        renderizar_filas(datos["usuarios"])
        texto_paginacion.value = (
            f"Página {datos['pagina']} de {datos['total_paginas']} "
            f"(Total activos: {datos['total_registros']})"
        )
        boton_anterior.disabled = datos["pagina"] <= 1
        boton_siguiente.disabled = datos["pagina"] >= datos["total_paginas"]
        page.update()


    def buscar_por_id(_=None) -> None:
        """Filtra la tabla mostrando un único usuario por su ID."""
        exito, mensaje, usuario = procesar_busqueda_id(
            campo_buscar_id.value or ""
        )
        if not exito or not usuario:
            notificar(mensaje, es_error=True)
            return

        renderizar_filas([usuario])
        texto_paginacion.value = f"Resultado único para ID: {usuario['id']}"
        boton_anterior.disabled = True
        boton_siguiente.disabled = True
        page.update()


    def pagina_anterior(_=None) -> None:
        """Retrocede una página en el listado."""
        if estado["pagina"] > 1:
            estado["pagina"] -= 1
            cargar_tabla()


    def pagina_siguiente(_=None) -> None:
        """Avanza una página en el listado."""
        if estado["pagina"] < estado["total_paginas"]:
            estado["pagina"] += 1
            cargar_tabla()

    boton_anterior.on_click = pagina_anterior
    boton_siguiente.on_click = pagina_siguiente

# --- Estructura visual de la ventana ---
    header = ft.Container(
        bgcolor="#121113",
        height=72,
        padding=ft.Padding.symmetric(horizontal=24),
        expand=True,
        content=ft.Row(
            [
                ft.Text(
                    "Sistema de Gestión de Usuarios",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color="#E6E8E6",
                ),
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )

    tarjeta_formulario = ft.Container(
        bgcolor="#121113",
        border=ft.Border.all(1, "#262528"),
        padding=20,
        border_radius=12,
        height=480,
        width=400,
        content=ft.Column(
            [
                ft.Container(
                    content=titulo_formulario,
                    padding=ft.Padding.only(top=4, bottom=12),
                ),
                campo_nombre,
                campo_correo,
                campo_contrasena,
                ft.Container(height=8),
                boton_guardar,
                boton_cancelar_edicion,
            ],
            spacing=12,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
    )

    tarjeta_listado = ft.Container(
        bgcolor="#121113",
        border=ft.Border.all(1, "#262528"),
        padding=20,
        border_radius=12,
        height=480,
        expand=True,
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Text(
                            "Usuarios activos",
                            size=18,
                            weight=ft.FontWeight.BOLD,
                            color="#E6E8E6",
                            expand=True,
                        ),
                        campo_buscar_id,
                        ft.Button(
                            "Buscar",
                            bgcolor="#3772FF",
                            color="#FFFFFF",
                            style=estilo_boton_redondeado,
                            on_click=buscar_por_id,
                        ),
                        ft.OutlinedButton(
                            "Ver todos",
                            style=estilo_boton_redondeado,
                            on_click=cargar_tabla,
                        ),
                    ],
                    spacing=10,
                ),
                ft.Column(
                    [
                        ft.Container(
                            border_radius=ft.BorderRadius.only(
                                top_left=10, top_right=10
                            ),
                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                            content=ft.Row([tabla_usuarios]),
                        )
                    ],
                    expand=True,
                ),
                ft.Row(
                    [
                        texto_paginacion,
                        ft.Row([boton_anterior, boton_siguiente], spacing=8),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
            ],
            spacing=14,
        ),
    )

    page.add(
        ft.Row([header]),
        ft.Divider(height=1, thickness=1, color="#262528"),
        ft.Container(
            padding=24,
            content=ft.Row(
                [tarjeta_formulario, tarjeta_listado],
                spacing=20,
                vertical_alignment=ft.CrossAxisAlignment.START,
            ),
        ),
    )
    cargar_tabla()