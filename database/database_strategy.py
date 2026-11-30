
from abc import ABC, abstractmethod
from typing import Any


class DatabaseError(Exception):
    # Base exception for database abstraction layer failures.
    pass


class DatabaseStrategy(ABC):
    # 
    # Abstract interface for database providers.
    #

    @abstractmethod
    def connect(self) -> None:
        # 
        # Establish a database connection.

        # Raises:
        #     DatabaseError: If the connection fails.
        #
        pass

    @abstractmethod
    def get_schema(self) -> str:
        # 
        # Retrieve the database schema.

        # Returns:
        #     str: Database schema representation.

        # Raises:
        #     DatabaseError: If schema retrieval fails.
        #
        pass

    @abstractmethod
    def execute_query(self, sql: str) -> list[dict[str, Any]]:
        # 
        # Execute a SQL statement and return its results.

        # Args:
        #     sql: SQL statement to execute.

        # Returns:
        #     list[dict[str, Any]]: Retrieved rows.

        # Raises:
        #     DatabaseError: If query execution fails.
        #
        pass

    @abstractmethod
    def close(self) -> None:
        # Close the database connection and release its resources.
        pass
