# Proyecto 9 - Agenda Personal Inteligente (Evaluación 4)

Aplicación web y API REST desarrollada en **Django** para digitalizar y centralizar la gestión de **Categorías**, **Contactos** y **Eventos**, ofreciendo control de acceso mediante autenticación, roles/permisos, manejo seguro de variables de entorno y documentación automática de la API con **drf-yasg** (Swagger y ReDoc).

---

## Descripción del Proyecto

La **Agenda Personal Inteligente** busca centralizar información distribuida en distintos registros, facilitando el seguimiento de operaciones, la planificación diaria y la coordinación entre distintos actores. En esta **Evaluación 4 (Seguridad, Autenticación, Permisos y Documentación de APIs)** se incorporan mecanismos de protección de rutas, perfiles de acceso diferenciados (público/privado), gestión de sesiones y documentación OpenAPI.

---

## Tecnologías Utilizadas

- **Python** & **Django**
- **Django REST Framework (DRF)**
- **drf-yasg** (OpenAPI 2.0 / Swagger UI / ReDoc)
- **python-decouple** (Gestión de variables de entorno)
- **SQLite3** (Desarrollo local) / **MySQL** (Script SQL de producción)
- **HTML / CSS / Plantillas Django**

---

## Estructura Principal del Proyecto

```text
back-end-main/
├── Agenda/                 # Configuración principal (settings.py, urls.py, wsgi.py)
├── nombre_aplicacion/      # Aplicación principal (models, views, forms, serializers, urls)
│   ├── fixtures/
│   ├── migrations/
│   └── templates/          # Vistas HTML (bienvenida, 404, categorías, contactos, eventos)
├── .env.example            # Plantilla de variables de entorno
├── .gitignore              # Exclusión de archivos sensibles (.env, db.sqlite3, venv, etc.)
├── manage.py
├── README.md
├── requirements.txt        # Dependencias actualizadas del proyecto
└── script_db.sql           # Script SQL de base de datos, usuario y privilegios
```

---

## Instalación y Configuración

1. **Clonar el repositorio:**
   ```bash
   git clone <URL_DE_TU_REPOSITORIO>
   cd <NOMBRE_DE_LA_CARPETA>
   ```

2. **Crear y activar el entorno virtual:**
   - En Windows:
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   - En Linux / Mac:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar las variables de entorno:**
   Copia el archivo `.env.example` y renómbralo a `.env`. Luego completa tus valores reales:
   ```env
   SECRET_KEY=tu_clave_secreta_segura
   DEBUG=True
   ALLOWED_HOSTS=127.0.0.1,localhost
   DB_ENGINE=django.db.backends.sqlite3
   DB_NAME=db.sqlite3
   DB_USER=agenda_user
   DB_PASSWORD=tu_password_aqui
   DB_HOST=localhost
   DB_PORT=3306
   ```

5. **Ejecutar migraciones y levantar el servidor:**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser   # Opcional si no tienes usuario admin
   python manage.py runserver
   ```

---

## Seguridad, Autenticación y Roles

### Gestión de Sesiones y Autenticación
- **Inicio de sesión:** `POST /login/` (permite autenticar con nombre de usuario o correo electrónico).
- **Registro:** `POST /registro/` (crea un nuevo usuario; sin permisos hasta ser asignado a un grupo).
- **Cierre de sesión:** `GET /logout/` (finaliza la sesión y redirige a la vista de bienvenida).
- **Configuración de sesiones en `settings.py`:**
  - `SESSION_COOKIE_AGE = 3600` (1 hora de duración).
  - `SESSION_EXPIRE_AT_BROWSER_CLOSE = True`.
  - `SESSION_SAVE_EVERY_REQUEST = True`.

### Control de Acceso (Grupos y Permisos)
Todas las vistas del CRUD web (Categorías, Contactos y Eventos) están protegidas mediante un mixin reutilizable (`PermisoRequeridoBase`) que combina **`LoginRequiredMixin`** y **`PermissionRequiredMixin`**, denegando el acceso con un mensaje informativo si el usuario no posee el permiso requerido:

| Grupo | Permisos en `Categoría` | Permisos en `Contacto` | Permisos en `Evento` |
| :--- | :--- | :--- | :--- |
| **Administrador** | `view`, `add`, `change`, `delete` | `view`, `add`, `change`, `delete` | `view`, `add`, `change`, `delete` |
| **Planificador** | `view` | `view`, `add`, `change` | `view`, `add`, `change` |
| **Lector** | `view` | `view` | `view` |

> **Nota:** La administración de usuarios, grupos y permisos se realiza desde el panel administrativo de Django en `http://127.0.0.1:8000/admin/`.

---

## Rutas Principales

### Web (CRUD Protegido)
- **Bienvenida (Pública):** `/`
- **Categorías:** `/categorias/` (`/crear/`, `/<id>/`, `/<id>/editar/`, `/<id>/eliminar/`)
- **Contactos:** `/contactos/` (`/crear/`, `/<id>/`, `/<id>/editar/`, `/<id>/eliminar/`)
- **Eventos:** `/eventos/` (`/crear/`, `/<id>/`, `/<id>/editar/`, `/<id>/eliminar/`)
- **Panel Admin:** `/admin/`

### API REST y Documentación OpenAPI (`drf-yasg`)
- **Endpoints API:**
  - `/api/categorias/`
  - `/api/contactos/`
  - `/api/eventos/`
- **Swagger UI:** `http://127.0.0.1:8000/swagger/`
- **ReDoc:** `http://127.0.0.1:8000/redoc/`
- **Esquema OpenAPI (JSON/YAML):** `http://127.0.0.1:8000/swagger.json`

---

## Script SQL de Base de Datos

El archivo `script_db.sql` incluido en la raíz del proyecto permite crear la base de datos `agenda_db`, el usuario `agenda_user` y otorgarle privilegios para entornos **MySQL/MariaDB**.

---

## Entregables Incluidos
- Código fuente funcional en GitHub.
- `README.md` actualizado.
- `requirements.txt` actualizado.
- `.env.example` (sin credenciales expuestas).
- `.gitignore` configurado correctamente.
- `script_db.sql`.
- Documento PDF de evidencias con capturas de pantalla (login, logout, acceso protegido, acceso denegado, grupos/permisos, Swagger y ReDoc).