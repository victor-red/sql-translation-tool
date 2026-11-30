
from database.database_strategy import DatabaseStrategy, DatabaseError
from llm.llm_strategy import LLMStrategy, LLMError
from models.query_result import QueryResult


class ApplicationFacade:
    #
    # Main entry point of the application.
    # Coordinates database and LLM strategies.
    #

    def __init__(
        self,
        database: DatabaseStrategy,
        llm: LLMStrategy
    ):
        self._database = database
        self._llm = llm

    def query(self, question: str) -> QueryResult:
        #
        # Process a natural-language question and return its result.
        #
        # Args:
        #     question: Natural-language question submitted by the user.
        #
        # Returns:
        #     QueryResult: Rows, executed SQL, summary and possible error.
        #
        # This method must never raise exceptions.
        #

        rows = []
        sql = None
        summary = None

        try:
            # 1. Establish database connection
            # 2. Retrieve database schema
            # 3. Generate SQL using the LLM
            # 4. Execute generated SQL
            # 5. If execution fails, attempt SQL repair exactly once
            # 6. Generate a summary of the results

            self._database.connect()

        except Exception as error:
            return QueryResult(
                rows=rows,
                sql=sql,
                summary=summary,
                error=str(error)
            )

        return QueryResult(
            rows=rows,
            sql=sql,
            summary=summary,
            error=None
        )
