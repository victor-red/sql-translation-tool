from typing import Any

from database.database_strategy import DatabaseError, DatabaseStrategy


class HanaStrategy(DatabaseStrategy):
    # SAP HANA strategy placeholder.

    def connect(self) -> None:
        raise DatabaseError("SAP HANA backend is not implemented.")

    def get_schema(self) -> str:
        raise DatabaseError("SAP HANA backend is not implemented.")

    def execute_query(self, sql: str) -> list[dict[str, Any]]:
        raise DatabaseError("SAP HANA backend is not implemented.")

    def close(self) -> None:
        return None
