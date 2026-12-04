# Gestión Dietética – Trabajo Final Python Intermedio (Tecno 3F)

Sistema de gestión para una dietética: clientes, productos y ventas con control de stock.

- **Backend:** API REST con FastAPI + SQLite, organizada en arquitectura MVC.
- **Frontend:** interfaz gráfica de escritorio con CustomTkinter.

**Autora:** Paula Caviglia

## Funcionalidades

- Alta, baja y activación/desactivación de clientes (con DNI único).
- Alta, edición y baja de productos (nombre, precio y stock).
- Ventas con carrito: se generan la cabecera y el detalle, y se descuenta el stock en una única transacción (con `rollback` si falla).
- Regla de negocio propia: un cliente inactivo no puede comprar.

### Pauta Desafío

- **Requerimiento A:** búsqueda de cliente por **DNI** (Entry + botón "Buscar" o tecla Enter). Si existe, se fija y muestra nombre, ID y estado; si no, se advierte en pantalla.
  - Endpoint: `GET /customers/search?dni=30111222`
- **Requerimiento B:** búsqueda de producto por **coincidencia parcial de nombre** (`LIKE %nombre%`). Con un solo resultado se fija automáticamente; con varios se muestra un listado para elegir. Se muestran ID, precio y stock antes de ingresar la cantidad.
  - Endpoint: `GET /products/search?name=almen`

## Estructura del proyecto

```
├── app/                    # Backend (MVC)
│   ├── controllers/        # Lógica e intermediación (HTTPException)
│   ├── models/             # Consultas SQL
│   ├── routes/             # Endpoints de la API
│   ├── views/              # Schemas de Pydantic
│   └── database.py         # Conexión SQLite y creación de tablas
├── frontend/               # Interfaz gráfica
│   ├── components/         # Widgets reutilizables y sidebar
│   ├── services/           # Llamadas a la API con requests
│   ├── views/              # Pantallas (Productos, Clientes, Ventas)
│   ├── app.py              # Ventana principal (MainWindow)
│   └── config.py           # Configuración y colores
├── main.py                 # Arranque de la API
├── run_gui.py              # Arranque de la interfaz
└── requirements.txt
```

### Base de datos

Cuatro tablas relacionadas, con claves foráneas activadas (`PRAGMA foreign_keys = ON`):

- `customers`: entidad primaria A.
- `products`: entidad primaria B.
- `sales`: cabecera transaccional.
- `sale_details`: detalle transaccional (relación N a M descompuesta).

## Instalación

Requisitos: Python 3.11 o superior (con Tcl/Tk instalado).

```bash
git clone https://github.com/PaulaXimena/proyecto_final-dietetica-Caviglia_Paula.git
cd proyecto_final-dietetica-Caviglia_Paula

python -m venv .venv
.\.venv\Scripts\Activate.ps1      # Windows (PowerShell)
# source .venv/bin/activate       # Linux / macOS

pip install -r requirements.txt
```

## Cómo ejecutarlo

Se necesitan **dos terminales**, ambas con el entorno virtual activado.

**Terminal 1: levantar la API**

```bash
python main.py
```

La API queda en `http://127.0.0.1:8000`. La documentación interactiva (Swagger) está en `http://127.0.0.1:8000/docs`. La base `dietetica.db` se crea automáticamente al iniciar.

**Terminal 2: abrir la interfaz gráfica**

```bash
python run_gui.py
```

## Problemas frecuentes

- **"La ejecución de scripts está deshabilitada"** al activar el entorno en Windows:
  `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`
- **"Can't find a usable init.tcl"** al abrir la interfaz: reinstalar Python con la opción *tcl/tk and IDLE*, o definir las variables `TCL_LIBRARY` y `TK_LIBRARY` apuntando a la carpeta `tcl` de la instalación de Python.
- **La ventana dice que no hay conexión:** verificar que la API esté corriendo en la Terminal 1.
