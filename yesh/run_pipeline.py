import sqlite3
from pathlib import Path

from ingest import main as ingest_main

ROOT = Path(__file__).parent
DB_PATH = ROOT / "ecom.db"
QUERY_PATH = ROOT / "query.sql"


def read_query() -> str:
    if not QUERY_PATH.exists():
        raise FileNotFoundError(f"Query file not found: {QUERY_PATH}")
    return QUERY_PATH.read_text(encoding="utf-8")


def run_query(sql: str):
    if not DB_PATH.exists():
        raise FileNotFoundError(
            f"Database not found at {DB_PATH}. Run ingest first or ensure the path is correct."
        )

    with sqlite3.connect(DB_PATH) as connection:
        connection.row_factory = sqlite3.Row
        cursor = connection.execute(sql)
        rows = cursor.fetchall()
        headers = [description[0] for description in cursor.description]

    return headers, rows


def print_table(headers, rows):
    col_widths = [len(header) for header in headers]
    for row in rows:
        for idx, header in enumerate(headers):
            col_widths[idx] = max(col_widths[idx], len(str(row[header])))

    divider = "+".join("-" * (width + 2) for width in col_widths)
    header_row = " | ".join(header.ljust(col_widths[idx]) for idx, header in enumerate(headers))

    print(divider)
    print(f" {header_row}")
    print(divider)

    for row in rows:
        print(
            " "
            + " | ".join(
                str(row[header]).ljust(col_widths[idx]) for idx, header in enumerate(headers)
            )
        )
    print(divider)


if __name__ == "__main__":
    print("Running ingestion...")
    ingest_main()

    print("\nExecuting latest orders query...\n")
    query_sql = read_query()
    header_names, result_rows = run_query(query_sql)
    print_table(header_names, result_rows)
    print("\nDone.")
