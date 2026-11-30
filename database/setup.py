import sqlite3
from pathlib import Path


DEFAULT_DATABASE_PATH = (
    Path(__file__).resolve().parents[1] / "data" / "query_data.sqlite"
)


# The customers/orders relationship and column naming were inspired by the
# downloaded Northwind sample database. The rows below are a small,
# self-contained dataset created specifically for this application.
CUSTOMERS = [
    (1, "Alfreds Futterkiste", "Maria Anders", "Berlin", "Germany"),
    (2, "Ana Trujillo Emparedados", "Ana Trujillo", "Mexico D.F.", "Mexico"),
    (3, "Antonio Moreno Taqueria", "Antonio Moreno", "Mexico D.F.", "Mexico"),
    (4, "Around the Horn", "Thomas Hardy", "London", "United Kingdom"),
    (5, "Berglunds snabbkop", "Christina Berglund", "Lulea", "Sweden"),
]

ORDERS = [
    (1, 1, "2026-10-01", "SHIPPED", 450.00),
    (2, 1, "2026-10-12", "SHIPPED", 125.50),
    (3, 2, "2026-10-03", "PENDING", 89.90),
    (4, 2, "2026-10-18", "SHIPPED", 675.00),
    (5, 3, "2026-10-08", "CANCELLED", 210.00),
    (6, 4, "2026-10-21", "SHIPPED", 999.99),
    (7, 4, "2026-10-23", "PENDING", 325.00),
    (8, 5, "2026-10-27", "SHIPPED", 150.00),
]


def setup_database(db_path: str | Path = DEFAULT_DATABASE_PATH) -> Path:
    # Create and seed the application database. Safe to run multiple times.

    database_path = Path(db_path).expanduser().resolve()
    database_path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(database_path) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER PRIMARY KEY,
                company_name TEXT NOT NULL,
                contact_name TEXT NOT NULL,
                city TEXT NOT NULL,
                country TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS orders (
                order_id INTEGER PRIMARY KEY,
                customer_id INTEGER NOT NULL,
                order_date TEXT NOT NULL,
                status TEXT NOT NULL,
                order_total REAL NOT NULL CHECK (order_total >= 0),
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            );
        """)
        connection.executemany(
            """
            INSERT OR IGNORE INTO customers
                (customer_id, company_name, contact_name, city, country)
            VALUES (?, ?, ?, ?, ?)
            """,
            CUSTOMERS,
        )
        connection.executemany(
            """
            INSERT OR IGNORE INTO orders
                (order_id, customer_id, order_date, status, order_total)
            VALUES (?, ?, ?, ?, ?)
            """,
            ORDERS,
        )

    return database_path
