# Sistema Web de Inventario para Tienda

Aplicacion web cliente-servidor para controlar productos, stock, entradas, salidas y reportes basicos de una tienda de barrio. El proyecto esta pensado para una demostracion universitaria y para que un cliente real pueda probarlo de forma sencilla.

## Tecnologias

- Python 3
- Flask
- Flask-SQLAlchemy / SQLAlchemy
- Flask-Login
- Flask-WTF
- MySQL
- HTML5, CSS3, Bootstrap 5, JavaScript basico y Jinja2

## Arquitectura

El sistema usa una arquitectura por capas:

- Presentacion: plantillas Jinja2, Bootstrap 5, CSS y JavaScript en `app/templates` y `app/static`.
- Logica de negocio: servicios en `app/services`, donde se validan operaciones como entradas y salidas de inventario.
- Persistencia: modelos SQLAlchemy en `app/models` conectados a MySQL.

## Funcionalidades

- Login con sesiones protegidas.
- Roles RBAC `admin` y `empleado`.
- Dashboard con resumen de productos, agotados, stock bajo, unidades totales y movimientos recientes.
- CRUD de productos con eliminacion logica.
- Registro de movimientos de entrada y salida.
- Regla de negocio para evitar stock negativo.
- Alertas visuales para productos agotados o con stock menor a 5.
- Reportes basicos de menor stock, productos mas movidos e historial reciente.
- Proteccion CSRF y validaciones backend con Flask-WTF.

## Estructura

```plaintext
inventario_tienda/
├── app/
│   ├── static/
│   ├── templates/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── forms/
│   ├── utils/
│   └── __init__.py
├── config.py
├── run.py
├── requirements.txt
├── README.md
├── DOCUMENTACION.md
├── .env
├── .env.example
└── database.sql
```

## Instalacion en Ubuntu Server

1. Instalar dependencias del sistema:

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv mysql-server
```

2. Crear y entrar al proyecto:

```bash
cd inventario_tienda
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. Configurar MySQL:

```bash
sudo mysql < database.sql
```

4. Revisar variables de entorno en `.env`:

```bash
SECRET_KEY=cambiar-esta-clave-en-produccion
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DATABASE=inventario_tienda
MYSQL_USER=inventario_user
MYSQL_PASSWORD=inventario_pass
LOW_STOCK_LIMIT=5
ITEMS_PER_PAGE=8
```

5. Inicializar tablas y usuario de prueba:

```bash
flask --app run.py init-db
```

6. Ejecutar el servidor:

```bash
flask --app run.py run --host=0.0.0.0 --port=5000
```

Abrir en el navegador:

```plaintext
http://IP_DEL_SERVIDOR:5000
```

## Credenciales de prueba

```plaintext
Usuario: admin
Contrasena: admin123

Usuario: empleado_demo
Contrasena: empleado123
```

El usuario `admin` es creado por el comando `flask --app run.py init-db`. El usuario `empleado_demo` puede crearse desde la seccion `Usuarios` o conservarse si ya fue creado durante pruebas locales.

## Ejecucion local en Windows

```powershell
cd inventario_tienda
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
flask --app run.py init-db
flask --app run.py run
```

## Notas de seguridad

- Cambiar `SECRET_KEY` antes de usar en produccion.
- Cambiar la contrasena de MySQL en `.env` y `database.sql`.
- Crear usuarios reales desde base de datos o mediante una funcion administrativa futura.
- No publicar `.env` en repositorios publicos.
