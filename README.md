# Sistema de Gestión de Usuarios

Aplicación desarrollada en Python con conexión a MySQL para administrar usuarios mediante operaciones CRUD (Crear, Consultar, Actualizar y Eliminar), implementando arquitectura **Modelo-Vista-Controlador (MVC)**, interfaz de terminal (`--cli`), interfaz gráfica web con Flet y envío de correo electrónico de bienvenida.

## Funcionalidades

- **Registro de usuarios:** Valida nombre (solo letras y espacios), formato y unicidad de correo electrónico, y contraseña segura (mínimo 12 caracteres con letras, números y símbolos, sin espacios), almacenando únicamente su hash con **Argon2id** y sal individual.
- **Listado paginado:** Muestra los usuarios activos (`id`, `nombre`, `correo`) ordenados por ID con paginación calculada directamente en MySQL (`LIMIT` y `OFFSET`) y conteo total de registros activos.
- **Consulta por ID:** Busca y muestra los datos de un usuario activo específico.
- **Actualización de datos:** Permite modificar nombre, correo o contraseña de un usuario activo manteniendo los campos sin cambios y actualizando `updated_at`.
- **Eliminación lógica:** Marca al usuario como inactivo registrando la fecha y hora en `deleted_at` y `updated_at` sin borrar la fila de la base de datos ni liberar el correo único.
- **Mejoras opcionales incluidas:**
  - Interfaz gráfica oscura desarrollada con **Flet** (ejecutada en el navegador web)
  - Interfaz interactiva por consola mediante el argumento `--cli`.
  - Envío automático de correo de bienvenida mediante SMTP tras cada registro exitoso.
  - Empaquetado como ejecutable independiente (`.exe`) para Windows.

## Requisitos previos

- Python 3.10 o superior
- - Servidor MySQL 8.0 o superior / MariaDB 10.4 o superior (incluido en XAMPP)
- Cuenta SMTP (opcional, para el envío de correos de bienvenida)

## Instalación y ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/rachelaponte015/proyecto-python.git
   cd proyecto-python
   ```

2. **Crear y activar un entorno virtual:**
   ```bash
   python -m venv .venv
   # En Windows:
   .venv\Scripts\activate
   # En Linux/macOS:
   source .venv/bin/activate
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```
   *(En Windows, si utilizas el lanzador global, puedes anteponer `py -m`, por ejemplo: `py -m pip install -r requirements.txt`).*

4. **Iniciar la aplicación:**
   - **Interfaz gráfica web (se abre en el navegador):**
     ```bash
     python main.py
     ```
   - **Interfaz de terminal (CLI):**
     ```bash
     python main.py --cli
     ```

## Configuración de MySQL y variables de entorno (`.env`)

1. Crea una base de datos vacía en MySQL (por ejemplo, `gestion_usuarios`).
2. Importa o ejecuta el script SQL ubicado en la raíz del proyecto (`usuarios.sql`) para crear la tabla `` `tabla-de-usuarios` `` con sus restricciones e índices.
3. Crea un archivo `.env` en la raíz a partir de `.env.example`:
   ```bash
   cp .env.example .env
   ```
4. Completa las variables con tus credenciales locales:
   ```env
   HOST=localhost
   PORT=3306
   NAME=gestion_usuarios
   USER=root
   PASSWORD=tu_contrasena_mysql

   SMTP_HOST=smtp.gmail.com
   SMTP_PORT=587
   SMTP_USER=tu_correo@gmail.com
   SMTP_PASSWORD=tu_clave_de_aplicacion
   ```
   > Si alguna variable requerida falta al iniciar el programa, la aplicación indicará su nombre en pantalla antes de continuar.

## Arquitectura, borrado lógico y documentación

### Arquitectura MVC
- **Modelo (`models/user_models.py`):** Gestiona la conexión a MySQL, ejecuta consultas SQL parametrizadas para prevenir inyección SQL y aplica las condiciones de registros activos.
- **Vista (`views/`):** Presenta tanto la interfaz de terminal (`views/terminal_views.py`) como la interfaz gráfica web en Flet (`views/user_views.py`), captura las entradas del usuario y renderiza resultados, paginación y alertas.
- **Controlador (`controllers/user_controllers.py`):** Coordina las validaciones (`utils/validators.py`), el cifrado de contraseñas (`utils/security.py`), el envío de correos (`utils/correo.py`) y comunica la vista con el modelo.

### Borrado lógico (Soft Delete)
En lugar de ejecutar `DELETE` sobre la tabla, la eliminación asigna la marca de tiempo actual a `deleted_at` y `updated_at`. Todas las consultas de lectura filtran mediante `deleted_at IS NULL`, preservando la integridad histórica y manteniendo reservado el correo electrónico en la restricción `UNIQUE`.

### Convención de documentación
El código sigue los lineamientos de **PEP 257** utilizando **docstrings en formato Google** (`Args`, `Returns`, `Raises`) en módulos y funciones públicas, acompañados de comentarios en línea (`#`) conforme a **PEP 8** para explicar reglas de validación y cálculos de paginación.

## Ejecutable para Windows (`.exe`)

Para generar el ejecutable independiente desde Windows (PowerShell) incluyendo los activos web de Flet y las librerías nativas de Argon2:

```powershell
py -m pip install pyinstaller
$pyt = (Get-Command python3t.dll -ErrorAction SilentlyContinue).Source
if (-not $pyt) { $pyt = Get-ChildItem "$env:LOCALAPPDATA\Programs\Python", "C:\Windows\System32" -Filter "python3t.dll" -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty FullName }
py -m PyInstaller --onefile --clean --name GestionUsuarios --add-binary "$pyt;." --add-binary "$pyt;_argon2_cffi_bindings" --hidden-import=_cffi_backend --collect-all _argon2_cffi_bindings --collect-all cffi --collect-all mysql.connector --collect-all flet --collect-all flet_web main.py
```

El archivo resultante se genera en `dist/GestionUsuarios.exe`. Copia un archivo `.env` válido dentro de `dist/` antes de ejecutarlo con doble clic (modo navegador) o desde la terminal con `.\dist\GestionUsuarios.exe --cli`.