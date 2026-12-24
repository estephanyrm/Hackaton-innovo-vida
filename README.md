# Hackaton — Sistema de Inventario / Ventas (Flask + PostgreSQL)

🏆 **Proyecto ganador de la Hackaton "Innova para la Vida 2025"**, inspirado en Bershka.

Aplicación web hecha con **Flask** para gestionar productos, ventas, compras, clientes, proveedores y usuarios, usando **PostgreSQL** como base de datos y **Flask-Migrate** para el manejo de migraciones.

## Tech stack

- Python 3
- Flask
- Flask-SQLAlchemy / Flask-Migrate (Alembic)
- Flask-Login
- PostgreSQL (via `psycopg2`)
- xlwt (exportar reportes a Excel)

## Requisitos previos

Antes de instalar el proyecto necesitas tener instalado:

- **Python 3.10+** → [python.org](https://www.python.org/downloads/)
- **PostgreSQL** → [postgresql.org](https://www.postgresql.org/download/)
- **Git**

## Instalación paso a paso

### 1. Clonar el repositorio

```bash
git clone https://github.com/<tu-usuario>/<tu-repo>.git
cd <tu-repo>
```

### 2. Crear y activar un entorno virtual

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```


### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```


### 4. Crear la base de datos en PostgreSQL

Con PostgreSQL corriendo, abre `psql` (o pgAdmin) y crea la base de datos:

```sql
CREATE DATABASE mvp;
```

### 5. Configurar las variables de entorno

Las credenciales de la base de datos y el `SECRET_KEY` de Flask se leen desde un archivo `.env` (este archivo **no se sube al repositorio**, cada persona crea el suyo con sus propios datos).

Copia la plantilla incluida y renómbrala:

```bash
cp .env.example .env
```

Abre `.env` y completa tus propios valores:

```env
DB_USER=tu_usuario_postgres
DB_PASSWORD=tu_contraseña
DB_HOST=localhost
DB_NAME=mvp
SECRET_KEY=cambia_esto_por_una_clave_secreta_larga_y_aleatoria
```

`DB_NAME` debe coincidir con el nombre de la base de datos que creaste en el paso anterior.

### 6. Indicarle a Flask cuál es la app

**PowerShell:**
```powershell
$env:FLASK_APP = "app.py"
```

**CMD:**
```cmd
set FLASK_APP=app.py
```

**macOS / Linux:**
```bash
export FLASK_APP=app.py
```

### 7. Aplicar las migraciones (crear las tablas)

```bash
flask db upgrade
```

Esto crea las tablas `user`, `product`, `sale`, `purchase`, `customer` y `supplier` dentro de la base de datos `mvp`.

### 8. Crear un usuario para poder iniciar sesión

El login busca un usuario existente por email, así que se necesita al menos uno registrado. Puedes crearlo desde el shell interactivo de Flask:

```bash
flask shell
```

Dentro del shell:

```python
from databases.databases import db
from models.user import User

u = User(name='Admin', role='admin', access='full', email='admin@test.com', phone='0000000000')
u.set_password('1234')
db.session.add(u)
db.session.commit()
exit()
```

> La contraseña se guarda cifrada con `set_password` y el login la valida con `check_password`. Con este ejemplo inicias sesión con `admin@test.com` y `1234`; cámbiala si vas a usar la app fuera de tu equipo.

### 9. Correr la aplicación

```bash
python app.py
```

Abre tu navegador en:

```
http://127.0.0.1:5000
```

## Estructura del proyecto

```
Hackaton/
├── app.py                 # Rutas principales y configuración de la app
├── requirements.txt       # Dependencias del proyecto
├── .env.example            # Plantilla de variables de entorno (copiar a .env)
├── databases/
│   └── databases.py       # Instancia de SQLAlchemy
├── models/                # Modelos: User, Product, Sale, Purchase, Customer, Supplier
├── migrations/            # Migraciones de Alembic (Flask-Migrate)
├── templates/             # Vistas HTML (Jinja2)
└── static/                # CSS, JS e imágenes
```

## Licencia

Este proyecto fue creado como parte de un Hackaton.