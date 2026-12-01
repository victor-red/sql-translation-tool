import unittest
from typing import Any

from application.facade import ApplicationFacade
from database.database_strategy import DatabaseError, DatabaseStrategy
from llm.strategies.mock_llm import (
    BROKEN_SQL_RESPONSE,
    FIXED_SQL_RESPONSE,
    HAPPY_PATH_QUESTION,
    HAPPY_SQL_RESPONSE,
    HAPPY_SUMMARY_RESPONSE,
    RETRY_QUESTION,
    RETRY_SUMMARY_RESPONSE,
    SCHEMA,
    MockLLM,
)


class FakeDatabase(DatabaseStrategy):
    # Returns rows, optionally failing on the first query.

    def __init__(
        self,
        rows: list[dict[str, Any]],
        first_error: DatabaseError | None = None,
    ) -> None:
        self.rows = rows
        self.first_error = first_error
        self.executed_sql: list[str] = []

    def connect(self) -> None:
        return None

    def get_schema(self) -> str:
        return SCHEMA

    def execute_query(self, sql: str) -> list[dict[str, Any]]:
        self.executed_sql.append(sql)

        if self.first_error is not None:
            error = self.first_error
            self.first_error = None
            raise error

        return self.rows

    def close(self) -> None:
        return None


class ApplicationFacadeTest(unittest.TestCase):
    # Tests the facade without a live database or LLM connection.

    def test_happy_path_returns_rows_sql_and_summary(self) -> None:
        expected_rows = [
            {"order_total": 450.00},
            {"order_total": 125.50},
            {"order_total": 999.99},
            {"order_total": 325.00},
            {"order_total": 150.00},
        ]
        database = FakeDatabase(expected_rows)
        llm = MockLLM()
        llm.set_generate_sql_response(HAPPY_SQL_RESPONSE)
        llm.set_explain_result_response(HAPPY_SUMMARY_RESPONSE)
        facade = ApplicationFacade(database, llm)

        result = facade.query(HAPPY_PATH_QUESTION)

        self.assertIsNone(result.error)
        self.assertEqual(result.rows, expected_rows)
        self.assertEqual(result.sql, HAPPY_SQL_RESPONSE)
        self.assertEqual(result.summary, HAPPY_SUMMARY_RESPONSE)

    def test_retry_uses_repaired_sql_after_database_failure(self) -> None:
        database_error = DatabaseError(
            "SQLite query execution failed: no such column: o.total_amount"
        )
        expected_rows = [
            {
                "order_id": 6,
                "customer_id": 4,
                "order_date": "2026-10-21",
                "status": "SHIPPED",
                "order_total": 999.99,
            }
        ]
        database = FakeDatabase(expected_rows, first_error=database_error)
        llm = MockLLM()
        llm.set_generate_sql_response(BROKEN_SQL_RESPONSE)
        llm.set_fix_sql_response(FIXED_SQL_RESPONSE)
        llm.set_explain_result_response(RETRY_SUMMARY_RESPONSE)
        facade = ApplicationFacade(database, llm)

        result = facade.query(RETRY_QUESTION)

        self.assertIsNone(result.error)
        self.assertEqual(result.rows, expected_rows)
        self.assertEqual(result.sql, FIXED_SQL_RESPONSE)
        self.assertEqual(result.summary, RETRY_SUMMARY_RESPONSE)
        self.assertEqual(
            database.executed_sql,
            [BROKEN_SQL_RESPONSE, FIXED_SQL_RESPONSE],
        )
