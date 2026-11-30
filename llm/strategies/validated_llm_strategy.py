from typing import Any

from llm.llm_strategy import LLMError, LLMStrategy


class ValidatedLLMStrategy(LLMStrategy):
    # Configurable LLM test double backed by externally validated responses.

    def __init__(self) -> None:
        self._generate_sql_response: str | None = None
        self._fix_sql_response: str | None = None
        self._explain_result_response: str | None = None
        self._generate_sql_error: LLMError | None = None
        self._fix_sql_error: LLMError | None = None
        self._explain_result_error: LLMError | None = None

        self.generate_sql_requests: list[tuple[str, str]] = []
        self.fix_sql_requests: list[tuple[str, str, str, str]] = []
        self.explain_result_requests: list[
            tuple[str, str, str, list[dict[str, Any]]]
        ] = []

    def set_generate_sql_response(self, response: str) -> None:
        # Configure the SQL returned for a natural-language question.

        self._generate_sql_response = response
        self._generate_sql_error = None

    def set_fix_sql_response(self, response: str) -> None:
        # Configure the SQL returned after a database failure.

        self._fix_sql_response = response
        self._fix_sql_error = None

    def set_explain_result_response(self, response: str) -> None:
        # Configure the plain-language result summary.

        self._explain_result_response = response
        self._explain_result_error = None

    def set_generate_sql_error(self, message: str) -> None:
        # Configure SQL generation to raise an LLM error.

        self._generate_sql_error = LLMError(message)
        self._generate_sql_response = None

    def set_fix_sql_error(self, message: str) -> None:
        # Configure SQL repair to raise an LLM error.

        self._fix_sql_error = LLMError(message)
        self._fix_sql_response = None

    def set_explain_result_error(self, message: str) -> None:
        # Configure result explanation to raise an LLM error.

        self._explain_result_error = LLMError(message)
        self._explain_result_response = None

    def generate_sql(self, question: str, schema: str) -> str:
        # Return the configured SQL response for a question.

        self.generate_sql_requests.append((question, schema))
        return self._get_response(
            response=self._generate_sql_response,
            error=self._generate_sql_error,
            operation="SQL generation",
        )

    def fix_sql(
        self,
        question: str,
        schema: str,
        broken_sql: str,
        error_message: str,
    ) -> str:
        # Return the configured repaired SQL response.

        self.fix_sql_requests.append(
            (question, schema, broken_sql, error_message)
        )
        return self._get_response(
            response=self._fix_sql_response,
            error=self._fix_sql_error,
            operation="SQL repair",
        )

    def explain_result(
        self,
        question: str,
        schema: str,
        sql: str,
        rows: list[dict[str, Any]],
    ) -> str:
        # Return the configured business summary.

        self.explain_result_requests.append((question, schema, sql, rows))
        return self._get_response(
            response=self._explain_result_response,
            error=self._explain_result_error,
            operation="result explanation",
        )

    @staticmethod
    def _get_response(
        response: str | None,
        error: LLMError | None,
        operation: str,
    ) -> str:
        if error is not None:
            raise error

        if response is None:
            raise LLMError(
                f"{operation} response is not configured. "
                "Paste a validated prompt output before running the application."
            )

        return response
