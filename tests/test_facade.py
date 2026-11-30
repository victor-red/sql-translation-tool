import unittest
from typing import Any

from application.facade import ApplicationFacade
from database.database_strategy import DatabaseError, DatabaseStrategy
from llm.strategies.validated_llm_strategy import ValidatedLLMStrategy


# Replace these placeholders with exact AI outputs recorded in prompt_log.md.
GENERATED_SQL = "__PASTE_GENERATE_SQL_OUTPUT_FROM_PROMPT_LOG__"
REPAIRED_SQL = "__PASTE_REPAIRED_SQL_OUTPUT_FROM_PROMPT_LOG__"
SUMMARY = "__PASTE_TWO_SENTENCE_SUMMARY_FROM_PROMPT_LOG__"


class FakeDatabaseStrategy(DatabaseStrategy):
    # Configurable database test double for facade tests.

    def __init__(self) -> None:
        self.schema = "TABLE: customers\n  customer_id: INTEGER (PRIMARY KEY)"
        self.execution_responses: list[list[dict[str, Any]] | DatabaseError] = []
        self.executed_sql: list[str] = []
        self.connect_calls = 0

    def set_execution_responses(
        self,
        *responses: list[dict[str, Any]] | DatabaseError,
    ) -> None:
        # Configure responses in the order queries are executed.

        self.execution_responses = list(responses)

    def connect(self) -> None:
        self.connect_calls += 1

    def get_schema(self) -> str:
        return self.schema

    def execute_query(self, sql: str) -> list[dict[str, Any]]:
        self.executed_sql.append(sql)

        if not self.execution_responses:
            raise DatabaseError("No configured database response.")

        response = self.execution_responses.pop(0)

        if isinstance(response, DatabaseError):
            raise response

        return response

    def close(self) -> None:
        return None


class ApplicationFacadeTest(unittest.TestCase):
    # Tests the facade without a live database or LLM connection.

    def setUp(self) -> None:
        self.database = FakeDatabaseStrategy()
        self.llm = ValidatedLLMStrategy()
        self.facade = ApplicationFacade(self.database, self.llm)
        self.question = "Which customers have orders above 500?"

    def configure_successful_llm(self) -> None:
        # Configure values that must later be replaced from prompt_log.md.

        self.llm.set_generate_sql_response(GENERATED_SQL)
        self.llm.set_fix_sql_response(REPAIRED_SQL)
        self.llm.set_explain_result_response(SUMMARY)

    def test_happy_path_returns_rows_sql_and_summary(self) -> None:
        self.configure_successful_llm()
        expected_rows = [{"company_name": "Around the Horn", "order_total": 999.99}]
        self.database.set_execution_responses(expected_rows)

        result = self.facade.query(self.question)

        self.assertIsNone(result.error)
        self.assertEqual(result.rows, expected_rows)
        self.assertEqual(result.sql, GENERATED_SQL)
        self.assertEqual(result.summary, SUMMARY)
        self.assertEqual(self.database.connect_calls, 1)
        self.assertEqual(self.database.executed_sql, [GENERATED_SQL])

    def test_retry_uses_repaired_sql_after_database_failure(self) -> None:
        self.configure_successful_llm()
        database_error = DatabaseError("no such column: customer_name")
        expected_rows = [{"company_name": "Around the Horn", "order_total": 999.99}]
        self.database.set_execution_responses(database_error, expected_rows)

        result = self.facade.query(self.question)

        self.assertIsNone(result.error)
        self.assertEqual(result.rows, expected_rows)
        self.assertEqual(result.sql, REPAIRED_SQL)
        self.assertEqual(self.database.executed_sql, [GENERATED_SQL, REPAIRED_SQL])
        self.assertEqual(
            self.llm.fix_sql_requests,
            [(self.question, self.database.schema, GENERATED_SQL, str(database_error))],
        )

    def test_llm_error_is_returned_in_result(self) -> None:
        self.llm.set_generate_sql_error("LLM provider is unavailable.")

        result = self.facade.query(self.question)

        self.assertEqual(result.error, "LLM provider is unavailable.")
        self.assertEqual(result.rows, [])
        self.assertIsNone(result.sql)

    def test_second_database_failure_does_not_retry_again(self) -> None:
        self.configure_successful_llm()
        first_error = DatabaseError("no such column: customer_name")
        second_error = DatabaseError("near SELECT: syntax error")
        self.database.set_execution_responses(first_error, second_error)

        result = self.facade.query(self.question)

        self.assertEqual(result.error, str(second_error))
        self.assertEqual(result.sql, REPAIRED_SQL)
        self.assertEqual(self.database.executed_sql, [GENERATED_SQL, REPAIRED_SQL])
        self.assertEqual(len(self.llm.fix_sql_requests), 1)
