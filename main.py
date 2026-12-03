from pathlib import Path
from database import get_connection


BASE_DIR = Path(__file__).resolve().parent


def initialize_database():
    schema_path = BASE_DIR / "schema.sql"

    with get_connection() as connection:
        with open(schema_path, "r", encoding="utf-8") as file:
            schema = file.read()

        connection.executescript(schema)


def main():
    initialize_database()
    print("Inventory Management System")
    print("Database initialized successfully.")


if __name__ == "__main__":
    main()
