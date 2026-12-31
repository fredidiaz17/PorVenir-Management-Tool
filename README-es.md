> 🌐 [Read this in English](README.md)

---
# 📘 Sistema de gestión para tienda de barrio (PorvenirMGT) 

## Estado del proyecto.

> 🟡 En progreso

**Versión**: 1.0

---

## 1. Descripción general del sistema

### ¿De qué trata?

Este proyecto es un software diseñado para gestionar las operaciones de una tienda de barrio. Permite llevar control sobre inventario, ventas, ofertas, pedidos, deudas y relaciones con proveedores. El backend está pensado como API REST, construida con **FastAPI** y **SQLAlchemy**. 

### ¿Qué problema resuelve?

*   Optimiza el control de inventario.
*   Centraliza el registro de ventas y el seguimiento de deudas.
*   Facilita la administración de pedidos a preventistas.
*   Ofrece herramientas para gestionar la información de marcas y compañías proveedoras.

### ¿Quién usaría este aplicativo?

Este producto fue creado a modo de proyecto personal, pero fue diseñado teniendo en mente que el potencial cliente sea un tendero de barrio, los cuales llevan la gestión de su tienda a mano, cuyo metodo seria funcional, pero lento, ineficaz y sujeto a potenciales errores humanos.


---

## 2. Caracteristicas principales.

* Gestión de productos.
* Gestión de ventas.
* Gestión de pedidos.
* Control de inventario.
* Administración de ofertas.
* Gestión de clientes y deudas.

---

## 3. Arquitectura.

### Arquitectura general.

#### Frontend.

**Por definir**.

#### Backend.

El backend del aplicativo está construido bajo una arquitectura de **API RESTful** utilizando **FastAPI** como framework principal web por su alto rendimiento. 

- **ORM y Base de datos**: Utiliza **SQLAlchemy** para interactuar con una base de datos PostgreSQL (con **Psycopg** como driver).

- **Validación de Datos**: Toda la validación de entrada y serialización de salida está manejada por **Pydantic**.

- **Servidor ASGI**: Utiliza **Uvicorn** para la ejecución asíncrona de la aplicación.

### Flujo de la aplicación.

**Reescribir pensando en el flujo de frontend**.

El flujo típico de una petición en el sistema es el siguiente:

1. **Petición del Cliente**: Un cliente hace una petición HTTP a uno de los endpoints de la API.

2. **Enrutamiento (Routers)**: La petición llega a `main.py` y es delegada al router correspondiente dentro de `src/v1/routers/`.

3. **Validación (Schemas)**: Los datos entrantes se validan automáticamente contra los esquemas de **Pydantic** (`src/v1/schemas/`). Si los datos son inválidos, se devuelve un error 422 automáticamente.

4. **Capa de Datos (Models / Database)**: El router se comunica con la base de datos utilizando la sesión definida en `src/database/` y realiza consultas a través de los modelos de **SQLAlchemy** (`src/models/`).

5. **Respuesta**: Se devuelve una respuesta en formato JSON al cliente, donde los datos de salida vuelven a ser validados por Pydantic antes de ser enviados.


### Organización del proyecto.

El proyecto se encuentra dividido en 2 carpetas principales: **frontend** y **backend**.

#### Frontend

**Por definir**.

#### Backend

El código fuente de la API está modularizado siguiendo principios de separación de responsabilidades:

- Todo el código se encuentra en la carpeta `src/`.

- La API está versionada (carpeta `v1/`) para facilitar la escalabilidad y futuras modificaciones sin romper clientes existentes.

- Existe una clara separación entre los modelos de la base de datos (ORM) y los esquemas de validación de datos (Pydantic), lo que permite mayor flexibilidad y seguridad al no exponer estructuras internas de la BD directamente.

### Estructura de carpetas.

```text
Backend-PorvenirMGT/
├── .env                # Variables de entorno (conexión BD, claves, etc.)
├── docs/               # Documentación adicional y archivos SQL
├── requirements.txt    # Listado de dependencias del proyecto
├──backend/             # Codigo del backend (API)
│   ├──src/                 # Código fuente principal de la API
│   │   ├── database/       # Archivos de conexión y configuración de BD
│   │   ├── models/         # Modelos de SQLAlchemy (Tablas de base de datos)
│   │   ├── v1/             # Versión 1 de la API
│   │   │   ├── routers/    # Endpoints de la API divididos por entidad
│   │   │   └── schemas/    # Esquemas Pydantic (Validación de entrada y salida)
│   │   ├── api_v1.py       # Agrupador de los routers de la v1
│   │   └── main.py         # Punto de entrada principal para ejecutar FastAPI
│   └── tests/              # Pruebas automatizadas del código (Pytest)
├──frontend/            #Codigo del frontend
├── src/                # Código fuente principal de la aplicación
│   ├── database/       # Archivos de conexión y configuración de BD
│   ├── models/         # Modelos de SQLAlchemy (Tablas de base de datos)
│   ├── v1/             # Versión 1 de la API
│   │   ├── routers/    # Endpoints de la API divididos por entidad
│   │   └── schemas/    # Esquemas Pydantic (Validación de entrada y salida)
│   ├── api_v1.py       # Agrupador de los routers de la v1
│   └── main.py         # Punto de entrada principal para ejecutar FastAPI
└── tests/              # Pruebas automatizadas del código (Pytest)
```
---

## 4. Tecnologías.

* **Lenguaje base**: Python
* **Framework principal**: FastAPI.
* **Base de datos**: PostgreSQL. (Anteriormente MySQL)
* **Herramientas de arquitectura**: SQLAlchemy (ORM), Pydantic (Validaciones).
* **Herramientas de testing**: Pytest.

---

## 5. Documentación y otros archivos.

Documentación del proyecto u otros archivos:

|Documento | Contenido |
|----------|-----------|
| [README.md](README.md) | Versión en inglés del presente documento |
| [Business_Rules-es.md](docs/es-Español/Business_Rules-es.md) | Reglas de negocio del aplicativo |
| [BD_INFO.md](docs/es-Español/BD_INFO.md) | Documentación referente a la base de datos.  |
| [Schema.sql](backend/src/database/schema.sql) | Archivo DDL para la creación de la base de datos |
| [PorvenirMGT diagrama](docs/class_diagram.png) | Diagrama de clases UML |
| [DBML de diagram.io](docs/DBML_diagram) | DBML (Lenguaje que maneja la herramienta "diagram.io" para crear diagramas) del diagrama de clases |


---

## Licencia.

Este proyecto está bajo la **Licencia MIT**; consulta el archivo [LICENSE](LICENSE) para más detalles.