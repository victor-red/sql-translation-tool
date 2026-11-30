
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
            # 1. Establish database connection and retrieve schema.
            self._database.connect()
            schema = self._database.get_schema()

            # 2. Generate and execute the original SQL.
            sql = self._llm.generate_sql(question, schema)

            try:
                rows = self._database.execute_query(sql)
            except DatabaseError as error:
                # 3. Repair failed SQL exactly once, then execute it once.
                sql = self._llm.fix_sql(
                    question=question,
                    schema=schema,
                    broken_sql=sql,
                    error_message=str(error),
                )
                rows = self._database.execute_query(sql)

            # 4. Explain successful results.
            summary = self._llm.explain_result(question, schema, sql, rows)

            return QueryResult(
                rows=rows,
                sql=sql,
                summary=summary,
                error=None,
            )

        except (DatabaseError, LLMError) as error:
            return QueryResult(
                rows=rows,
                sql=sql,
                summary=summary,
                error=str(error),
            )
        except Exception as error:
            return QueryResult(
                rows=rows,
                sql=sql,
                summary=summary,
                error=f"Unexpected application error: {error}",
            )
