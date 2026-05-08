# Documentacion Tecnica y Sustentacion

## Descripcion general

El sistema es una aplicacion web de inventario para una tienda de barrio. Permite administrar productos, consultar stock disponible, registrar entradas y salidas, visualizar alertas de bajo stock y revisar reportes basicos para la toma de decisiones.

## Explicacion cliente-servidor

La aplicacion sigue el modelo cliente-servidor:

- Cliente: navegador web del usuario. Renderiza HTML, CSS y JavaScript, y envia solicitudes HTTP.
- Servidor: aplicacion Flask en Python. Procesa rutas, valida datos, aplica reglas de negocio y responde con paginas HTML.
- Base de datos: MySQL. Persiste usuarios, categorias, productos y movimientos.

El cliente no accede directamente a la base de datos. Toda operacion pasa por el backend, lo que permite aplicar seguridad, validaciones y control de sesiones.

## Arquitectura por capas

### Capa de presentacion

Ubicada en `app/templates` y `app/static`.

Responsabilidades:

- Mostrar pantallas al usuario.
- Presentar formularios y tablas.
- Mostrar alertas visuales y mensajes flash.
- Adaptarse a computador, tablet y celular.

### Capa de logica de negocio

Ubicada en `app/services`.

Responsabilidades:

- Crear y actualizar productos.
- Registrar movimientos de inventario.
- Evitar que una salida deje stock negativo.
- Preparar datos para dashboard y reportes.

### Capa de persistencia

Ubicada en `app/models`.

Responsabilidades:

- Definir entidades y relaciones de la base de datos.
- Mapear tablas MySQL con SQLAlchemy.
- Centralizar campos como usuarios, productos, categorias y movimientos.

## Modulos del sistema

### Autenticacion

Usa Flask-Login para manejar sesiones. El usuario inicia sesion con nombre de usuario y contrasena. Las contrasenas se almacenan con hash, no en texto plano.

### Roles y permisos

El sistema usa RBAC con dos roles:

- `admin`: tiene acceso total, incluyendo productos, movimientos, reportes y gestion de usuarios.
- `empleado`: puede ver dashboard, consultar productos y registrar movimientos, pero no puede crear, editar o eliminar productos, gestionar usuarios ni acceder a reportes administrativos.

Los permisos se validan en backend con decoradores, no solo ocultando botones en la interfaz. Esto evita que un empleado acceda a rutas restringidas escribiendo la URL manualmente.

### Dashboard

Muestra indicadores principales:

- Total de productos.
- Productos agotados.
- Productos con stock bajo.
- Cantidad total en inventario.
- Movimientos recientes.

### Productos

Permite crear, listar, editar y eliminar productos. La eliminacion es logica mediante el campo `activo`, para conservar historial y evitar perdida accidental de datos.

### Movimientos

Registra entradas y salidas de inventario. Cada movimiento actualiza el stock del producto automaticamente. Si una salida supera el stock disponible, el sistema bloquea la operacion.

### Reportes

Incluye reportes basicos:

- Productos con menor stock.
- Productos mas movidos.
- Historial reciente de movimientos.

## Modelo relacional

Tablas principales:

- `usuarios`: usuarios autorizados para ingresar al sistema.
- `categorias`: clasificacion de productos.
- `productos`: informacion comercial y stock.
- `movimientos`: entradas y salidas asociadas a productos.

Relaciones:

- Una categoria tiene muchos productos.
- Un producto tiene muchos movimientos.
- Un movimiento pertenece a un producto.

## Seguridad aplicada

- Hash de contrasenas con Werkzeug.
- Rutas protegidas con `login_required`.
- Control de acceso por rol para rutas administrativas.
- CSRF habilitado con Flask-WTF.
- Validaciones backend en formularios.
- Manejo de errores 404 y 500.
- Configuracion por variables de entorno.

## Despliegue Linux

El despliegue en Ubuntu Server consiste en:

1. Instalar Python, pip, venv y MySQL.
2. Crear entorno virtual.
3. Instalar dependencias desde `requirements.txt`.
4. Crear la base de datos con `database.sql`.
5. Configurar `.env`.
6. Inicializar datos con `flask --app run.py init-db`.
7. Ejecutar Flask escuchando en `0.0.0.0`.

Para una instalacion productiva, puede agregarse Gunicorn y Nginx, pero para la sustentacion academica el servidor Flask es suficiente y mas simple de explicar.

## Alcance realista

El proyecto prioriza estabilidad, organizacion y funcionalidad. No incluye caracteristicas complejas como facturacion, multiples roles, exportacion PDF o analitica avanzada, porque el objetivo principal es entregar una solucion usable en aproximadamente seis dias.
