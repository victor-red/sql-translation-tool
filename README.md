# SQL Translation Tool

A console application that lets users query an operational SQLite database in
plain English. The Day One implementation establishes the database architecture
and console; LLM translation is added in Day Two.

## Requirements

- Python 3.10 or later
- No third-party packages

## Run

From the repository root:

```bash
python3 main.py
```

Choose **SQLite** from the menu, then enter a question. Enter `exit` or `quit`
to close the console.

The first SQLite selection creates and seeds `data/query_data.sqlite`.
The generated file is ignored by Git because `database/setup.py` recreates it
from scratch whenever needed.

## Backend status

| Backend | Status |
| --- | --- |
| SQLite | Implemented |
| SAP HANA | Not implemented |
| PostgreSQL | Not implemented |
| Snowflake | Not implemented |

The SQLite `customers` and `orders` relationship is inspired by the downloaded
Northwind sample database. Its small seed dataset is specific to this project.
