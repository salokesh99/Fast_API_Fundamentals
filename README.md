## Shop API – FastAPI Fundamentals

This repository contains a small **FastAPI** project used to demonstrate core FastAPI fundamentals. It exposes a simple e‑commerce style API with **users**, **products**, and **orders** backed by **SQLite** and **SQLAlchemy** models.

### Project Structure

- **`ecom/main.py`**: FastAPI application entrypoint, router registration, root health endpoint.
- **`ecom/database.py`**: Database engine and session configuration (SQLite, SQLAlchemy / async engine).
- **`ecom/models.py`**: SQLAlchemy ORM models for `User`, `Product`, and `Order`.
- **`ecom/schemas.py`**: Pydantic models (request bodies) for creating users, products, and orders.
- **`ecom/crud.py`**: Helper functions for creating entities in the database.
- **`ecom/routers/users.py`**: User‑related API routes.
- **`ecom/routers/products.py`**: Product‑related API routes.
- **`ecom/routers/orders.py`**: Order‑related API routes.

### Tech Stack

- **Language**: Python 3.10+ (recommended)
- **Web framework**: FastAPI
- **ASGI server**: Uvicorn
- **ORM**: SQLAlchemy
- **Database**: SQLite (file: `shop.db`)

### Installation

1. **Clone the repository**

   ```bash
   git clone <your-repo-url> Fast_API_Fundamentals
   cd Fast_API_Fundamentals
   ```

2. **Create and activate a virtual environment (recommended)**

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**

   If you already have a `requirements.txt`, use:

   ```bash
   pip install -r requirements.txt
   ```

   Otherwise, you can install the essentials directly:

   ```bash
   pip install "fastapi[all]" "uvicorn[standard]" sqlalchemy aiosqlite
   ```

### Running the Application

From the repository root, run:

```bash
uvicorn ecom.main:app --reload
```

The API will be available at:

- **Base URL**: `http://127.0.0.1:8000/`
- **Interactive docs (Swagger UI)**: `http://127.0.0.1:8000/docs`
- **Alternative docs (ReDoc)**: `http://127.0.0.1:8000/redoc`

The root endpoint (`/`) returns a simple JSON message confirming that the API is running.

### API Overview

#### Users

- **Create user**
  - **`POST /users/`**
  - Body (`UserCreate`):
    - `name`: `string`
    - `email`: `string` (must be unique)

#### Products

- **List products**
  - **`GET /products/`**
  - Returns a list of `Product` records with:
    - `id`: `int`
    - `name`: `string`
    - `price`: `float`

#### Orders

- **Create order**
  - **`POST /orders/`**
  - Body (`OrderCreate`):
    - `user_id`: `int`
    - `product_id`: `int`

### Database Notes

- The models are defined in `ecom/models.py` using SQLAlchemy.
- The database URL is configured in `ecom/database.py` and points to a local SQLite database file (`shop.db`).
- Tables are created via SQLAlchemy’s metadata when the app starts (see `ecom/main.py`).

### Development Notes

- You can extend this project by:
  - Adding more CRUD operations (update/delete) for users, products, and orders.
  - Adding response models and validation rules in `schemas.py`.
  - Implementing pagination and filtering in the product list endpoint.
  - Securing endpoints with authentication/authorization.

This repository is best used as a **learning reference** for FastAPI basics: routing, dependency injection, Pydantic schemas, SQLAlchemy models, and simple CRUD patterns.

