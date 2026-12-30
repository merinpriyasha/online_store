# Online Store Management System

A RESTful API developed using Python, FastAPI and PostgreSQL to manage an online store. The system supports category management, product management, customer registration and order processing.

## 1. Technologies Used

- Python 3.14
- FastAPI – REST API development
- PostgreSQL – Relational database
- Psycopg 3 – PostgreSQL database connection and raw SQL queries
- Pydantic – Request validation and response schemas
- Uvicorn – ASGI server
- Python-dotenv – Environment variable management
- Email-validator – Email address validation

## 2. Project Features

### Category Management
- Create a category.
- Retrieve all categories.
- Retrieve a category by ID.
- Update category information.
- Delete a category.

### Product Management
- Create a product.
- Retrieve all products.
- Retrieve a product by ID.
- Update product information.
- Delete a product.
- Retrieve products by category.

### Customer Management
- Register a customer.
- Retrieve all customers.
- Retrieve a customer by ID.
- Update customer information.
- Delete a customer.
- Validate customer email addresses.

### Order Management
- Create an order for a customer.
- Retrieve all orders.
- Retrieve an order by ID.
- Retrieve orders belonging to a specific customer.
- Update order status.
- Cancel an order.
- Calculate order totals automatically.
- Reduce product stock when an order is created.
- Restore product stock when an eligible order is cancelled.

## 3. Clone the Project

Clone the repository:

```bash
git clone https://github.com/merinpriyasha/online_store.git
```

Navigate to the project directory:

```bash
cd online_store
```

## 4. Create and Activate a Virtual Environment

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment using PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

## 5. Install Dependencies

Install all required dependencies listed in `requirements.txt`:

```bash
pip install -r requirements.txt
```

## 6. Create the PostgreSQL Database

Before running the application, create the PostgreSQL database manually using pgAdmin.

1. Open pgAdmin.
2. Connect to your PostgreSQL server.
3. Expand the Servers section.
4. Right-click **Databases**.
5. Select **Create → Database**.
6. Enter the database name:

```text
OnlineStoreDB
```

7. Select `postgres` as the owner.
8. Click **Save**.

## 7. Configure Environment Variables

Create a file named `.env` in the project root directory.

Add the following database configuration:

```env
DB_NAME=OnlineStoreDB
DB_HOST=localhost
DB_PORT=5433
DB_USERNAME=postgres
DB_PASSWORD=your_postgresql_password
```

Replace the database port and password with your actual PostgreSQL configuration.


## 8. Database Table Initialization

The database tables are created automatically when the FastAPI application starts.

The application executes the `sql/schema.sql` script through the `create_tables()` function, which is called from the FastAPI lifespan.

Therefore, do not need to execute the SQL schema script manually.


## 9. Start the FastAPI Application

Run the following command from the project root directory:

```bash
uvicorn app.main:app --reload
```

If the application starts successfully, you should see a message similar to:

```text
Uvicorn running on http://127.0.0.1:8000
```

## 10. Access Swagger UI

Once the application is running, open your browser and visit:

**Swagger UI:**

http://127.0.0.1:8000/docs


## 11. API Testing

The API endpoints can be tested using Swagger UI.

Recommended testing order:

1. Create categories.
2. Create products.
3. Register customers.
4. Create customer orders.
5. Retrieve and update orders.
6. Test order cancellation and verify product stock updates.

