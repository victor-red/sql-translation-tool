from typing import Any

from llm.llm_strategy import LLMError, LLMStrategy


# Values accepted in the final happy-path interaction in prompt_log.md.
SCHEMA = """TABLE NAME : CUSTOMERS

customer_id INTEGER PRIMARY KEY,
company_name TEXT NOT NULL,
contact_name TEXT NOT NULL,
city TEXT NOT NULL,
country TEXT NOT NULL

TABLE NAME: ORDERS

order_id INTEGER PRIMARY KEY,
customer_id INTEGER NOT NULL,
order_date TEXT NOT NULL,
status TEXT NOT NULL,
order_total REAL NOT NULL CHECK (order_total >= 0),
FOREIGN KEY (customer_id) REFERENCES customers(customer_id)

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS"""
HAPPY_PATH_QUESTION = "Show the price of every order from Europe."
RETRY_QUESTION = 'Show shipped orders for the account named "Around the Horn".'
HAPPY_SQL_RESPONSE = """SELECT o.order_total
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
WHERE UPPER(c.country) IN (
    'AUSTRIA', 'BELGIUM', 'BULGARIA', 'CROATIA', 'CYPRUS',
    'CZECH REPUBLIC', 'DENMARK', 'ESTONIA', 'FINLAND', 'FRANCE',
    'GERMANY', 'GREECE', 'HUNGARY', 'ICELAND', 'IRELAND', 'ITALY',
    'LATVIA', 'LIECHTENSTEIN', 'LITHUANIA', 'LUXEMBOURG', 'MALTA',
    'MONACO', 'MONTENEGRO', 'NETHERLANDS', 'NORTH MACEDONIA',
    'NORWAY', 'POLAND', 'PORTUGAL', 'ROMANIA', 'SAN MARINO',
    'SERBIA', 'SLOVAKIA', 'SLOVENIA', 'SPAIN', 'SWEDEN',
    'SWITZERLAND', 'UNITED KINGDOM', 'VATICAN CITY'
);"""
BROKEN_SQL_RESPONSE = """SELECT o.order_id, o.customer_id, o.order_date, o.status, o.total_amount
FROM ORDERS o
JOIN CUSTOMERS c ON o.customer_id = c.customer_id
WHERE UPPER(c.company_name) = UPPER('Around the Horn')
AND UPPER(o.status) = UPPER('shipped');"""
FIXED_SQL_RESPONSE = """SELECT o.order_id, o.customer_id, o.order_date, o.status, o.order_total
FROM ORDERS o
JOIN CUSTOMERS c ON o.customer_id = c.customer_id
WHERE UPPER(c.company_name) = UPPER('Around the Horn')
AND UPPER(o.status) = UPPER('shipped');"""
HAPPY_SUMMARY_RESPONSE = (
    '"Five orders from customers in Europe were found, with a combined value '
    'of 2,050.49. Their individual values range from 125.50 to 999.99."'
)
RETRY_SUMMARY_RESPONSE = (
    "Around the Horn has 1 shipped order, with a total value of 999.99. "
    "The order (ID: 6) was placed on October 21, 2026."
)


class MockLLM(LLMStrategy):
    # Configurable LLM test double. It makes no HTTP calls.

    def __init__(self) -> None:
        self.generate_sql_response: str | None = None
        self.fix_sql_response: str | None = None
        self.explain_result_response: str | None = None
        self.error_response: str | None = None

    def set_generate_sql_response(self, response: str) -> None:
        self.generate_sql_response = response

    def set_fix_sql_response(self, response: str) -> None:
        self.fix_sql_response = response

    def set_explain_result_response(self, response: str) -> None:
        self.explain_result_response = response

    def set_error_response(self, response: str) -> None:
        self.error_response = response

    def generate_sql(self, question: str, schema: str) -> str:
        self._raise_error()

        if self.generate_sql_response is None:
            raise LLMError("SQL response is not configured.")

        return self.generate_sql_response

    def fix_sql(
        self,
        question: str,
        schema: str,
        broken_sql: str,
        error_message: str,
    ) -> str:
        self._raise_error()

        if self.fix_sql_response is None:
            raise LLMError("Fixed SQL response is not configured.")

        return self.fix_sql_response

    def explain_result(
        self,
        question: str,
        schema: str,
        sql: str,
        rows: list[dict[str, Any]],
    ) -> str:
        self._raise_error()

        if self.explain_result_response is None:
            raise LLMError("Summary response is not configured.")

        return self.explain_result_response

    def _raise_error(self) -> None:
        if self.error_response is not None:
            raise LLMError(self.error_response)
