from application.facade import ApplicationFacade
from database.database_strategy import DatabaseError, DatabaseStrategy
from database.setup import setup_database
from database.strategies.hana_strategy import HanaStrategy
from database.strategies.postgresql_strategy import PostgreSQLStrategy
from database.strategies.snowflake_strategy import SnowflakeStrategy
from database.strategies.sqlite_strategy import SQLiteStrategy
from models.query_result import QueryResult


def select_database() -> DatabaseStrategy:
    # Ask the user which database backend to use.

    print("Choose a database backend:")
    print("1. SQLite")
    print("2. SAP HANA - Not Implemented")
    print("3. PostgreSQL - Not Implemented")
    print("4. Snowflake - Not Implemented")

    choice = input("Selection: ").strip()

    if choice == "1":
        database_path = setup_database()
        return SQLiteStrategy(str(database_path))
    if choice == "2":
        return HanaStrategy()
    if choice == "3":
        return PostgreSQLStrategy()
    if choice == "4":
        return SnowflakeStrategy()

    raise DatabaseError("Invalid database selection.")


def display_result(result: QueryResult) -> None:
    # Display a result returned by the application facade.

    print("\nExecuted SQL:")
    print(result.sql or "No SQL executed.")
    print("\nRows:")
    print(result.rows)
    print("\nSummary:")
    print(result.summary or "No summary available.")

    if result.error:
        print("\nError:")
        print(result.error)


def main() -> None:
    # Run the application console.

    try:
        database = select_database()
    except DatabaseError as error:
        print(f"Error: {error}")
        return

    facade = ApplicationFacade(database=database, llm=None)

    try:
        while True:
            try:
                question = input("\nEnter your question (or 'exit'): ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nGoodbye.")
                return

            if question.lower() in {"exit", "quit"}:
                print("Goodbye.")
                return

            if not question:
                print("Please enter a question.")
                continue

            result = facade.query(question)
            display_result(result)

            if result.error:
                return
    finally:
        database.close()


if __name__ == "__main__":
    main()
