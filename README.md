> 🌐 [Read this in Spanish](README-es.md)

---
# 📘 Neighborhood Store Management System (PorvenirMGT) - Backend

## Project status

> 🟡 In progress

**Version**: 1.0

---

## 1. System overview

### What is it?

This project is a REST API built with **FastAPI** and **SQLAlchemy**, designed to manage the operations of a neighborhood store. It provides control over inventory, sales, offers, orders, debts, and relationships with suppliers.

### What problem does it solve?

* Optimizes inventory management.
* Centralizes sales records and debt tracking.
* Facilitates the management of orders placed with sales representatives.
* Provides tools to manage information about brands and supplier companies.

### Who consumes this API?

For now, this API is intended to be consumed by the system's web application (To be created). However, it is designed to be scalable and capable of being consumed by other applications in the future.

---

## 2. Main features

* Product management.
* Sales management.
* Order management.
* Inventory control.
* Offer management.
* Customer and debt management.

---

## 3. Architecture

### General architecture

The project follows a **RESTful API** architecture using **FastAPI** as its main web framework.

- **ORM and Database**: Uses **SQLAlchemy** to interact with a MySQL database (with **PyMySQL** as the driver).

- **Data Validation**: Input validation and output serialization are handled by **Pydantic**.

- **ASGI Server**: Uses **Uvicorn** to run the application.

### Application flow

A typical request in the system follows these steps:

1. **Client Request**: A client sends an HTTP request to one of the API endpoints.

2. **Routing (Routers)**: The request reaches `main.py` and is delegated to the corresponding router inside `src/v1/routers/`.

3. **Validation (Schemas)**: Incoming data is automatically validated against the **Pydantic** schemas (`src/v1/schemas/`). If the data is invalid, a 422 error is returned automatically.

4. **Data Layer (Models / Database)**: The router communicates with the database using the session defined in `src/database/` and performs queries through the **SQLAlchemy** models (`src/models/`).

5. **Response**: A JSON response is returned to the client, with output data validated again by Pydantic before being sent.

### Project organization

The source code is modularized following separation-of-concerns principles:

- All application code is located in the `src/` directory.

- The API is versioned (`v1/`) to facilitate scalability and future changes without breaking existing clients.

- There is a clear separation between database models (ORM) and data validation schemas (Pydantic), providing greater flexibility and security by avoiding direct exposure of internal database structures.

### Folder structure

```text
Backend-PorvenirMGT/
├── .env                # Environment variables (DB connection, keys, etc.)
├── docs/               # Additional documentation and SQL files
├── pyproject.toml      # Project configuration and dependency management
├── poetry.lock         # Locked dependency versions
├── src/                # Main application source code
│   ├── database/       # Database connection and configuration files
│   ├── models/         # SQLAlchemy models (database tables)
│   ├── v1/             # API version 1
│   │   ├── routers/    # API endpoints divided by entity
│   │   └── schemas/    # Pydantic schemas (input and output validation)
│   ├── api_v1.py       # v1 router aggregator
│   └── main.py         # Main entry point for running FastAPI
└── tests/              # Automated tests (Pytest)
```
---

## 4. Database

Complete documentation of the data model can be found in:

* [Entity-Relationship Diagram]()
* [Logical Model](docs/Modelo_Logico.txt)
* [Database Information](docs/en-English/BD_INFO.md)

---

## 5. Technologies

* **Main language**: Python
* **Main framework**: FastAPI
* **Database**: MySQL. Migration to PostgreSQL is planned.
* **Architecture tools**: SQLAlchemy (ORM), Pydantic (validation).
* **Testing tools**: Pytest.
* **Dependency management**: Poetry.

---

## 6. Installation

### Requirements

- **Python 3.8+** (3.10 or higher recommended).
- **Poetry** installed for dependency management.
- **Git** for cloning the repository.

### Installing dependencies

From the project root, install all required dependencies with Poetry:

```bash
poetry install
```

### Environment variables

The project uses environment variables to manage sensitive information such as database credentials. Create a `.env` file in the project root with the following structure:

```env
DB_HOST= localhost
DB_USER= your_local_user
DB_PASSWORD= your_password
DB_PORT= 3306
DB_NAME= database_name
```

> **Note**: This is only an example of how the `.env` file should look when running the database locally.
> Replace `your_local_user`, `your_password`, and `database_name` with the credentials of your local MySQL server.

### Creating the database

If you want to test the application using a local database:

1. Log in to your MySQL server.

2. Create the database (for example, `tienda`).

3. You can use `docs/schema.sql` to create the initial database structure, although SQLAlchemy will create the tables automatically when the application starts if they are correctly mapped in the models.

### Running the server

To start the development server with automatic reload, run the following command with **Uvicorn** from the project root:

```bash
poetry run uvicorn src.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`, and its interactive documentation (Swagger UI) at `http://127.0.0.1:8000/docs`.

---

## 7. Documentation

The documentation available so far is listed below:

| Document | Content |
|----------|---------|
| [BD_INFO.md](docs/en-English/BD_INFO.md) | Data model |
| [Business_Rules-en.md](docs/en-English/Business_Rules-en.md) | Business rules |
| [Schema.sql](docs/schema.sql) | DDL file for creating the database |
| (To be created) | Entity-Relationship Diagram |
| [Modelo_Logico.txt](docs/Modelo_Logico.txt) | Logical model |
| [README-es.md](README-es.md) | Spanish version of this document |

---

## 8. Roadmap

Planned future features can be found [here](docs/ROADMAP-en.md).

---

## License

This project is licensed under the **MIT License**; see the [LICENSE](LICENSE) file for more details.
