# Prompt Log

> Replace every placeholder with a real external AI interaction before
> submission. Every SQL string configured with `set_sql()` or `set_fixed_sql()`
> must appear verbatim in an **AI Output** section below.

## 1. Schema representation

- **Tool:** __PASTE_TOOL__
- **Prompt:** __PASTE_FULL_SCHEMA_REPRESENTATION_AND_PROMPT__
- **AI Output:** __PASTE_AI_OUTPUT__
- **Your Action:** __PASTE_ACTION_AND_REASON__
- **Used in:** Copy the schema representation from this prompt into `SCHEMA` in `tests/test_facade.py`.

## 2. `generate_sql()` happy path

- **Tool:** __PASTE_TOOL__
- **Prompt:** __PASTE_FULL_PROMPT_WITH_HAPPY_QUESTION__
- **AI Output:** `__PASTE_HAPPY_PATH_SQL_FROM_PROMPT_LOG__`
- **Your Action:** __PASTE_ACTION_AND_REASON__
- **Used in:** `HAPPY_SQL` passed to `set_sql()` in `test_happy_path_returns_rows_sql_and_summary()` and `create_llm()`.

## 3. `generate_sql()` edge case

- **Tool:** __PASTE_TOOL__
- **Prompt:** __PASTE_FULL_PROMPT_WITH_RETRY_QUESTION__
- **AI Output:** `__PASTE_BROKEN_SQL_FROM_PROMPT_LOG__`
- **Your Action:** __PASTE_ACTION_AND_REASON__
- **Used in:** `BROKEN_SQL` passed to `set_sql()` in `test_retry_uses_repaired_sql_after_database_failure()`.

## 4. `fix_sql()` design

- **Tool:** __PASTE_TOOL__
- **Prompt:** __PASTE_FULL_REPAIR_PROMPT_WITH_BROKEN_SQL_AND_DB_ERROR__
- **AI Output:** `__PASTE_REPAIRED_SQL_FROM_PROMPT_LOG__`
- **Your Action:** __PASTE_ACTION_AND_REASON__
- **Used in:** `FIXED_SQL` passed to `set_fixed_sql()` in retry tests and `create_llm()`.

## 5. `explain_result()` design

- **Tool:** __PASTE_TOOL__
- **Prompt:** __PASTE_FULL_SUMMARY_PROMPT__
- **AI Output:** `__PASTE_SUMMARY_FROM_PROMPT_LOG__`
- **Your Action:** __PASTE_ACTION_AND_REASON__
- **Used in:** `SUMMARY` passed to `set_summary()` in tests and `create_llm()`.
