from typing import Any

from llm.llm_strategy import LLMError, LLMStrategy


class MockLLM(LLMStrategy):
    # Configurable LLM test double. It makes no HTTP calls.

    def __init__(self) -> None:
        self.sql: str | None = None
        self.fixed_sql: str | None = None
        self.summary: str | None = None
        self.error: str | None = None
        self.last_fix_call: tuple[str, str, str, str] | None = None

    def set_sql(self, sql: str) -> None:
        # Set the SQL returned by generate_sql().

        self.sql = sql

    def set_fixed_sql(self, sql: str) -> None:
        # Set the SQL returned by fix_sql().

        self.fixed_sql = sql

    def set_summary(self, summary: str) -> None:
        # Set the text returned by explain_result().

        self.summary = summary

    def set_error(self, message: str) -> None:
        # Configure every LLM method to raise the same error.

        self.error = message

    def generate_sql(self, question: str, schema: str) -> str:
        self._raise_error()

        if self.sql is None:
            raise LLMError("SQL response is not configured.")

        return self.sql

    def fix_sql(
        self,
        question: str,
        schema: str,
        broken_sql: str,
        error_message: str,
    ) -> str:
        self.last_fix_call = (question, schema, broken_sql, error_message)
        self._raise_error()

        if self.fixed_sql is None:
            raise LLMError("Fixed SQL response is not configured.")

        return self.fixed_sql

    def explain_result(
        self,
        question: str,
        schema: str,
        sql: str,
        rows: list[dict[str, Any]],
    ) -> str:
        self._raise_error()

        if self.summary is None:
            raise LLMError("Summary response is not configured.")

        return self.summary

    def _raise_error(self) -> None:
        if self.error is not None:
            raise LLMError(self.error)
