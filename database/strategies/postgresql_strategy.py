from typing import Any

from database.database_strategy import DatabaseError, DatabaseStrategy


class PostgreSQLStrategy(DatabaseStrategy):
    # PostgreSQL strategy placeholder.

    def connect(self) -> None:
        raise DatabaseError("PostgreSQL backend is not implemented.")

    def get_schema(self) -> str:
        raise DatabaseError("PostgreSQL backend is not implemented.")

    def execute_query(self, sql: str) -> list[dict[str, Any]]:
        raise DatabaseError("PostgreSQL backend is not implemented.")

    def close(self) -> None:
        return None
