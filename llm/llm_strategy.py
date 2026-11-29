from abc import ABC, abstractmethod
from typing import Any


class LLMError(Exception):
    # Base exception for LLM abstraction layer failures.
    pass


class LLMStrategy(ABC):
    #
    # Abstract interface for LLM providers.
    #

    @abstractmethod
    def generate_sql(self, question: str, schema: str) -> str:
        #
        # Translate a natural-language question into SQL.
        #
        # Args:
        #     question: Original user question.
        #     schema: Database schema representation.
        #
        # Returns:
        #     str: Generated SQL statement.
        #
        # Raises:
        #     LLMError: If SQL generation fails.
        #
        pass

    @abstractmethod
    def fix_sql(
        self,
        question: str,
        schema: str,
        broken_sql: str,
        error_message: str
    ) -> str:
        #
        # Repair a SQL statement rejected by the database.
        #
        # Args:
        #     question: Original user question.
        #     schema: Database schema representation.
        #     broken_sql: SQL statement that failed.
        #     error_message: Exact error returned by the database.
        #
        # Returns:
        #     str: Corrected SQL statement.
        #
        # Raises:
        #     LLMError: If SQL repair fails.
        #
        pass

    @abstractmethod
    def explain_result(
        self,
        question: str,
        schema: str,
        sql: str,
        rows: list[dict[str, Any]]
    ) -> str:
        #
        # Generate a plain-language explanation of query results.
        #
        # Args:
        #     question: Original user question.
        #     schema: Database schema representation.
        #     sql: SQL statement that was executed successfully.
        #     rows: Retrieved database rows.
        #
        # Returns:
        #     str: Plain-language summary of the results.
        #
        # Raises:
        #     LLMError: If result explanation fails.
        #
        pass