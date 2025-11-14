import csv
import sqlite3
from pathlib import Path
from typing import Callable, Dict

DB_PATH = Path(__file__).parent / "ecom.db"
DATA_DIR = Path(__file__).parent / "data"

TABLE_DEFINITIONS = {
    "customers": """
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY,
            customer_name TEXT NOT NULL,
            customer_email TEXT NOT NULL UNIQUE,
            city TEXT NOT NULL,
            signup_date TEXT NOT NULL
        );
    """,
    "products": """
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT NOT NULL,
            unit_price REAL NOT NULL
        );
    """,
    "orders": """
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            order_date TEXT NOT NULL,
            customer_id INTEGER NOT NULL,
            recorded_total REAL NOT NULL,
            order_status TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
                ON UPDATE CASCADE ON DELETE CASCADE
        );
    """,
    "order_items": """
        CREATE TABLE IF NOT EXISTS order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
                ON UPDATE CASCADE ON DELETE CASCADE,
            FOREIGN KEY (product_id) REFERENCES products(product_id)
                ON UPDATE CASCADE ON DELETE CASCADE
        );
    """,
    "payments": """
        CREATE TABLE IF NOT EXISTS payments (
            payment_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            payment_date TEXT NOT NULL,
            payment_method TEXT NOT NULL,
            payment_status TEXT NOT NULL,
            amount REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
                ON UPDATE CASCADE ON DELETE CASCADE
        );
    """
}

CSV_LOAD_SEQUENCE = [
    {
        "table": "customers",
        "filename": "customers.csv",
        "conversions": {"customer_id": int},
    },
    {
        "table": "products",
        "filename": "products.csv",
        "conversions": {"product_id": int, "unit_price": float},
    },
    {
        "table": "orders",
        "filename": "orders.csv",
        "conversions": {
            "order_id": int,
            "customer_id": int,
            "recorded_total": float,
        },
    },
    {
        "table": "order_items",
        "filename": "order_items.csv",
        "conversions": {
            "order_item_id": int,
            "order_id": int,
            "product_id": int,
            "quantity": int,
            "unit_price": float,
        },
    },
    {
        "table": "payments",
        "filename": "payments.csv",
        "conversions": {
            "payment_id": int,
            "order_id": int,
            "amount": float,
        },
    },
]


def create_tables(connection: sqlite3.Connection) -> None:
    cursor = connection.cursor()
    for ddl in TABLE_DEFINITIONS.values():
        cursor.execute(ddl)
    connection.commit()


def convert_row(
    row: Dict[str, str], conversions: Dict[str, Callable[[str], object]]
) -> Dict[str, object]:
    converted = {}
    for key, value in row.items():
        value = value.strip()
        if key in conversions and value != "":
            converted[key] = conversions[key](value)
        else:
            converted[key] = value if value != "" else None
    return converted


def load_csv(
    connection: sqlite3.Connection, table: str, filename: str, conversions: Dict[str, Callable[[str], object]]
) -> int:
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Expected CSV file not found: {path}")

    with path.open(newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        if reader.fieldnames is None:
            raise ValueError(f"No headers found in {filename}")

        rows = [convert_row(row, conversions) for row in reader]
        if not rows:
            return 0

        placeholders = ", ".join(f":{column}" for column in reader.fieldnames)
        column_list = ", ".join(reader.fieldnames)
        sql = f"INSERT OR REPLACE INTO {table} ({column_list}) VALUES ({placeholders})"
        connection.executemany(sql, rows)
    return len(rows)


def main() -> None:
    if not DATA_DIR.exists():
        raise FileNotFoundError(f"Data directory not found: {DATA_DIR}")

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("PRAGMA foreign_keys = ON;")
        create_tables(connection)

        for block in CSV_LOAD_SEQUENCE:
            count = load_csv(
                connection=connection,
                table=block["table"],
                filename=block["filename"],
                conversions=block["conversions"],
            )
            print(f"{block['table']}: loaded {count} rows")

        cursor = connection.cursor()
        for table in TABLE_DEFINITIONS.keys():
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            total = cursor.fetchone()[0]
            print(f"{table}: {total} rows committed")


if __name__ == "__main__":
    main()
