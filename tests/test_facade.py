import unittest
from typing import Any

from application.facade import ApplicationFacade
from database.database_strategy import DatabaseError, DatabaseStrategy
from llm.strategies.mock_llm import MockLLM


# Replace these values with exact content from prompt_log.md.
SCHEMA = "__PASTE_SCHEMA_REPRESENTATION_FROM_PROMPT_LOG__"
HAPPY_QUESTION = "__PASTE_HAPPY_PATH_QUESTION_FROM_PROMPT_LOG__"
HAPPY_SQL = "__PASTE_HAPPY_PATH_SQL_FROM_PROMPT_LOG__"
RETRY_QUESTION = "__PASTE_RETRY_QUESTION_FROM_PROMPT_LOG__"
BROKEN_SQL = "__PASTE_BROKEN_SQL_FROM_PROMPT_LOG__"
FIXED_SQL = "__PASTE_REPAIRED_SQL_FROM_PROMPT_LOG__"
SUMMARY = "__PASTE_SUMMARY_FROM_PROMPT_LOG__"


class FakeDatabase(DatabaseStrategy):
    # Database test double for the required retry test.

    def __init__(self, responses: list[list[dict[str, Any]] | DatabaseError]):
        self.schema = SCHEMA
        self.responses = responses
        self.sql: list[str] = []

    def connect(self) -> None:
        return None

    def get_schema(self) -> str:
        return self.schema

    def execute_query(self, sql: str) -> list[dict[str, Any]]:
        self.sql.append(sql)

        if not self.responses:
            raise DatabaseError("No configured database response.")

        response = self.responses.pop(0)

        if isinstance(response, DatabaseError):
            raise response

        return response

    def close(self) -> None:
        return None


class ApplicationFacadeTest(unittest.TestCase):
    # Tests the facade without a live database or LLM connection.

    def make_llm(self, sql: str, fixed_sql: str | None = None) -> MockLLM:
        llm = MockLLM()
        llm.set_sql(sql)
        llm.set_summary(SUMMARY)

        if fixed_sql is not None:
            llm.set_fixed_sql(fixed_sql)

        return llm

    def test_happy_path_returns_rows_sql_and_summary(self) -> None:
        expected_rows = [{"company_name": "Around the Horn", "order_total": 999.99}]
        database = FakeDatabase([expected_rows])
        facade = ApplicationFacade(database, self.make_llm(HAPPY_SQL))

        result = facade.query(HAPPY_QUESTION)

        self.assertIsNone(result.error)
        self.assertEqual(result.rows, expected_rows)
        self.assertEqual(result.sql, HAPPY_SQL)
        self.assertEqual(result.summary, SUMMARY)
        self.assertEqual(database.sql, [HAPPY_SQL])

    def test_retry_uses_repaired_sql_after_database_failure(self) -> None:
        database_error = DatabaseError("no such column: customer_name")
        expected_rows = [{"company_name": "Around the Horn", "order_total": 999.99}]
        database = FakeDatabase([database_error, expected_rows])
        llm = self.make_llm(BROKEN_SQL, FIXED_SQL)
        facade = ApplicationFacade(database, llm)

        result = facade.query(RETRY_QUESTION)

        self.assertIsNone(result.error)
        self.assertEqual(result.rows, expected_rows)
        self.assertEqual(result.sql, FIXED_SQL)
        self.assertEqual(database.sql, [BROKEN_SQL, FIXED_SQL])
        self.assertEqual(
            llm.last_fix_call,
            (RETRY_QUESTION, SCHEMA, BROKEN_SQL, str(database_error)),
        )

    def test_llm_error_is_returned_in_result(self) -> None:
        database = FakeDatabase([])
        llm = MockLLM()
        llm.set_error("LLM provider is unavailable.")
        facade = ApplicationFacade(database, llm)

        result = facade.query(HAPPY_QUESTION)

        self.assertEqual(result.error, "LLM provider is unavailable.")
        self.assertEqual(result.rows, [])
        self.assertIsNone(result.sql)

    def test_second_database_failure_does_not_retry_again(self) -> None:
        first_error = DatabaseError("no such column: customer_name")
        second_error = DatabaseError("near SELECT: syntax error")
        database = FakeDatabase([first_error, second_error])
        llm = self.make_llm(BROKEN_SQL, FIXED_SQL)
        facade = ApplicationFacade(database, llm)

        result = facade.query(RETRY_QUESTION)

        self.assertEqual(result.error, str(second_error))
        self.assertEqual(result.sql, FIXED_SQL)
        self.assertEqual(database.sql, [BROKEN_SQL, FIXED_SQL])
        self.assertIsNotNone(llm.last_fix_call)
