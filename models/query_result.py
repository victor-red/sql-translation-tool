from typing import Any


class QueryResult:
    #
    # Result returned after processing a natural-language query.
    #

    def __init__(
        self,
        rows: list[dict[str, Any]],
        sql: str | None,
        summary: str | None,
        error: str | None
    ):
        self.rows = rows
        self.sql = sql
        self.summary = summary
        self.error = error
