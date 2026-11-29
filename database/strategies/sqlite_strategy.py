
import sqlite3
from pathlib import Path
from typing import Any

from database.database_strategy import DatabaseStrategy, DatabaseError


class SQLiteStrategy(DatabaseStrategy):

    def __init__(self, db_path: str):
        self._db_path = Path(db_path).expanduser().resolve()
        self._connection: sqlite3.Connection | None = None

    def connect(self) -> None:
        # """Establish a read-only connection to the SQLite database."""

        try:
            if self._connection is not None:
                return

            if not self._db_path.is_file():
                raise DatabaseError(
                    f"Database file not found: {self._db_path}"
                )

            db_uri = f"{self._db_path.as_uri()}?mode=ro"

            self._connection = sqlite3.connect(
                db_uri,
                uri=True
            )

            self._connection.row_factory = sqlite3.Row

        except sqlite3.Error as error:
            raise DatabaseError(
                f"Failed to connect to SQLite database: {error}"
            ) from error

    def get_schema(self) -> str:
        # Retrieve tables, columns and foreign-key relationships.

        if self._connection is None:
            raise DatabaseError("Database is not connected.")

        try:
            schema = []

            tables = self._connection.execute("""
                SELECT name
                FROM sqlite_master
                WHERE type = 'table'
                AND name NOT LIKE 'sqlite_%'
                ORDER BY name
            """).fetchall()

            for table in tables:
                table_name = table["name"]

                # Escape table identifiers for PRAGMA.
                escaped_name = table_name.replace('"', '""')

                columns = self._connection.execute(
                    f'PRAGMA table_info("{escaped_name}")'
                ).fetchall()

                schema.append(f"TABLE: {table_name}")

                for column in columns:
                    description = (
                        f"  {column['name']}: {column['type']}"
                    )

                    if column["pk"]:
                        description += " (PRIMARY KEY)"

                    if column["notnull"]:
                        description += " (NOT NULL)"

                    schema.append(description)

                schema.append("")

            schema.append("RELATIONSHIPS:")

            for table in tables:
                table_name = table["name"]
                escaped_name = table_name.replace('"', '""')

                foreign_keys = self._connection.execute(
                    f'PRAGMA foreign_key_list("{escaped_name}")'
                ).fetchall()

                for fk in foreign_keys:
                    schema.append(
                        f"  {table_name}.{fk['from']} -> "
                        f"{fk['table']}.{fk['to']}"
                    )

            return "\n".join(schema)

        except sqlite3.Error as error:
            raise DatabaseError(
                f"Failed to retrieve database schema: {error}"
            ) from error

    def execute_query(self, sql: str) -> list[dict[str, Any]]:
        # Execute SQL and return the resulting rows as dictionaries.

        if self._connection is None:
            raise DatabaseError("Database is not connected.")

        try:
            cursor = self._connection.execute(sql)

            if cursor.description is None:
                cursor.close()
                return []

            rows = [
                dict(row)
                for row in cursor.fetchall()
            ]

            cursor.close()

            return rows

        except sqlite3.Error as error:
            raise DatabaseError(
                f"SQLite query execution failed: {error}"
            ) from error

    def close(self) -> None:
        # Close the database connection.

        if self._connection is not None:
            self._connection.close()
            self._connection = None
