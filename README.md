# SQL Translation Tool

This console application demonstrates how a business user can submit a
plain-English question and receive database rows, the SQL that was executed,
and a plain-language summary. An application facade coordinates independently
replaceable database and LLM strategies, including one automatic SQL repair
attempt when the database rejects generated SQL.

## Architecture

```text
                           +-------------------+
User ----> Console ------> | ApplicationFacade | ----> QueryResult
                           +-------------------+       rows / SQL / summary / error
                              |             |
                              |             |
                              v             v
                    +------------------+  +---------------+
                    | DatabaseStrategy |  |  LLMStrategy  |
                    +------------------+  +---------------+
                       |                       |
                       +-- SQLite              +-- MockLLM
                       |   (implemented)           generate_sql()
                       |                           fix_sql()
                       +-- SAP HANA stub           explain_result()
                       +-- PostgreSQL stub
                       +-- Snowflake stub

Database error ----> MockLLM.fix_sql() ----> one repaired execution attempt
Successful query --> MockLLM.explain_result()
```

Both strategies are injected into `ApplicationFacade`, so the orchestration
logic does not change when a database or LLM implementation is replaced.

## Requirements

- Python 3.10 or later
- No third-party packages

## Setup and Run

From a clean checkout:

```bash
git clone https://github.com/victor-red/sql-translation-tool
cd sql-translation-tool
python3 -c "from database.setup import setup_database; print(setup_database())"
python3 main.py
```

The setup command creates and seeds `data/query_data.sqlite`. Setup is
idempotent, and running the application also performs it automatically when
SQLite is selected.

In the console:

1. Select **SQLite**.
2. Enter the configured demonstration question:

   ```text
   Show the price of every order from Europe.
   ```

3. Enter `exit` or `quit` to close the console.

The LLM implementation is a deterministic test double backed by outputs
validated externally and recorded in `prompt_log.md`; it is not a live API and
does not dynamically translate arbitrary questions.

## Tests

Run the happy-path and invalid-SQL retry tests without a network connection:

```bash
python3 -m unittest discover -s tests -v
```

## Backend Status

| Backend | Status |
| --- | --- |
| SQLite | Implemented |
| SAP HANA | Not implemented |
| PostgreSQL | Not implemented |
| Snowflake | Not implemented |

The SQLite `customers` and `orders` relationship is inspired by the Northwind
sample schema. The small seed dataset is specific to this project.

## Design Decisions

### Language

Python was selected as the language because it's the one I'm most familiar with and any other would require excessive AI assistance for me to develop something that works, because of that, I opted for the on where I could have full ownership of what is developed. ABAP was considered, but the trials were unavailable when the tool was developed and gaining access to an instance would have been hard.

### Database

SQLite was chosen because of the recommendation in the Technical test specification. I had no previous experience working with it, so it is the part where most AI assistance was used in development.

### LLM Provider

ChatGPT was used because it is the most deterministic in my experience and tends to assume less things compared to others like Claude. I find it suited for tasks that require an exact answer without extrapolation because of that.

### Schema Representation

I opted to mirror the way LLMs work by putting the tables' schema into every prompt so it would never have to assume or try to reason anything out of the user's input. Leaving things to memory can lead to hallucinations or assumptions and I find it best when the LLM has the tools it needs close to the problem to best solve it.

## AI Collaboration

### Tools Used

ChatGPT - Validating prompts only, prompt engineering was completely human developed. Having an LLM validate and also help build its own prompt defeats the purpose of having it be reliable, AI iteration over material created by AI can degenerate quickly, so I left the reasoning to myself and used it as a validation tool.
OpenCode with GPT-5.6 Sol - Assisted with development and architecture decisions. The interfaces and the facade were modelled by me and then later refined by the LLM. Most of it's assistance was used in developing the database connection and operations as I had no familiarity with it. Also used to point the exact line where I used each prompt in the log.

### Most Iterative Prompt
There are two answers to this question. Firstly, the happy path prompt was the hardest to get working, because there are a lot of points to be taken. I think I could have gone further into SQLite optimizations because of the Strategy model, since the implementations were decoupled I didn't need to try and make it as generic as possible as I thought I did, that was a mistake. The model does not concern itself with performance if you don't explicitly say it so, it uses wildcards freely. I think the logic could have been tighter in fields that can contain any string, such as the 'status'field, depending on user's language maybe it could return an empty query, but I'm unsure. The second answer is in the below section.

### Rejected or Heavily Modified Outputs
The most heavily modified outputs happened while developing the happy path prompt. The first version asked for an SQL comment instead of an SQL statement, so the model followed the instruction literally and returned the query prefixed with `--`, making the whole statement impossible to execute. Later outputs used wildcards even though I wanted to consider performance, and one used `COLLATE NOCASE` without the prompt ever specifying SQLite, so those were also rejected and used to make the instructions tighter.

After the prompt became robust enough, getting the model to naturally hallucinate a field and trigger a real database error was almost impossible. Most attempts either produced correct SQL or valid SQL that returned empty rows, which would not activate the repair path. In the end I had to explicitly ask for a deliberately broken field, which produced `o.total_amount` instead of `o.order_total`. It was not a naturally occurring failure, but I documented it honestly and used it as the test fixture that proves the repair flow works.

### Adapting the Prompts for PostgreSQL

If the database dialect changed to PostgreSQL, I would explicitly state it in every SQL generation and repair prompt instead of expecting the model to assume it from context. The schema representation could remain mostly the same, but functions and syntax that can differ between databases, especially date operations and case-insensitive comparisons, would need to be validated again with PostgreSQL before their outputs were accepted and added to the test double.


## Known Limitations and Possible Improvements

- `MockLLM` returns previously validated responses rather than translating
  arbitrary questions dynamically.
- Only SQLite is implemented; the other three database strategies intentionally
  return a clean "not implemented" error.
- The configured Europe query contains a fixed country list rather than a
  continent relationship stored in the database schema.
- With more time, a live provider could replace `MockLLM`, while preserving the
  existing `LLMStrategy` and facade orchestration.
- ABAP version could easily be implemented with trial availability.
