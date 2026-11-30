from typing import Any

from database.database_strategy import DatabaseError, DatabaseStrategy


class SnowflakeStrategy(DatabaseStrategy):
    # Snowflake strategy placeholder.

    def connect(self) -> None:
        raise DatabaseError("Snowflake backend is not implemented.")

    def get_schema(self) -> str:
        raise DatabaseError("Snowflake backend is not implemented.")

    def execute_query(self, sql: str) -> list[dict[str, Any]]:
        raise DatabaseError("Snowflake backend is not implemented.")

    def close(self) -> None:
        return None
