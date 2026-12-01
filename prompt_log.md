##  Interaction 1

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt: 
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. Only read requests are to be accepted, any requets that involves modifying the database must follow the OUTPUT FORMAT section for invalid requests. You must return valid SQL for the database schema you are given.

DATABASE SCHEMA: 

CUSTOMERS TABLE

 customer_id INTEGER PRIMARY KEY,
                company_name TEXT NOT NULL,
                contact_name TEXT NOT NULL,
                city TEXT NOT NULL,
                country TEXT NOT NULL

ORDERS TABLE

                order_id INTEGER PRIMARY KEY,
                customer_id INTEGER NOT NULL,
                order_date TEXT NOT NULL,
                status TEXT NOT NULL,
                order_total REAL NOT NULL CHECK (order_total >= 0),
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            );

USER INPUT:  I want to see all the shipped orders placed by Alfreds Futterkiste.

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL that fulfills the user request. Your answer must be comprised only of the SQL comment with no further analysis or message.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.
AI Output: -- SELECT o.* FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE c.company_name = 'Alfreds Futterkiste' AND o.status = 'Shipped';

# AI Output:
-- SELECT o.* FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE c.company_name = 'Alfreds Futterkiste' AND o.status = 'Shipped';


# Your Action:
Modified - Not even going into the merit of if the actual SQL is valid or not, the LLM returned its out put with "--" at the beginning so it comments out the whole command and makes so it doesn't run at all. Needs tighter output restriction and also a section for the summary generation. (Summary and SQL generation are being tackled separately. Once SQL generation is solved, subsequent prompts will include iteration on the summary generation. This decision was made so there would be no need to troubleshoot both simultaneously which could lead to even more inconsistent results.)

# Used in:
Would have been used in set_generate_sql_response (/llm/strategies/mock_llm.py at line 38) if it had worked. Used for schema representation as well. The rationale behind the decision to give the plain DDL to the LLM is that by making the SQL generated as generic as possible, it wouldn't need too much specific context from the database. It has access to names, column types, keys and including that information with every request makes it so the LLM does not have to remember or assume anything.

## Interaction 2

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt:
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. Only read requests are to be accepted, any requets that involves modifying the database must follow the OUTPUT FORMAT section for invalid requests. You must return valid SQL for the database schema you are given.

DATABASE SCHEMA: 

TABLE NAME : CUSTOMER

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
            );
TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

USER INPUT:  I want to see all the shipped orders placed by Alfreds Futterkiste.

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL that fulfills the user request. Your answer must be comprised only of the SQL comment with no further analysis or message. The answer must not contain any additional annotations. The SQL command must be runnable as is by copying your output.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.

# AI Output:
SELECT o.*
FROM ORDERS o
JOIN CUSTOMER c ON o.customer_id = c.customer_id
WHERE c.company_name = 'Alfreds Futterkiste'
AND o.status = 'Shipped';

# Your action:
Modified - Human error when writing the actual prompt (CUSTOMER table instead of CUSTOMERS). Even if the table name was written correctly, the SQL is wrong. It returned 'Shipped' in lower case, but the Database uses 'SHIPPED', so maybe more context is needed as to possible values in those fields.

# Used in:
Would have been used in set_generate_sql_response (/llm/strategies/mock_llm.py at line 38) if it had worked. Used for schema representation as well. The rationale behind the decision to give the plain DDL to the LLM is that by making the SQL generated as generic as possible, it wouldn't need too much specific context from the database. It has access to names, column types, keys and including that information with every request makes it so the LLM does not have to remember or assume anything.

## Interaction 3

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt:
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. Only read requests are to be accepted, any requets that involves modifying the database must follow the OUTPUT FORMAT section for invalid requests. You must return valid SQL for the database schema you are given.

DATABASE SCHEMA: 

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

USER INPUT:  I want to see all the shipped orders placed by Alfreds Futterkiste.

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL that fulfills the user request. Make comparisons case-insensitive, reliability is the main focus. Your answer must be comprised only of the SQL comment with no further analysis or message. The answer must not contain any additional annotations. The SQL command must be runnable as is by copying your output.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.

# AI Output:
SELECT o.*
FROM ORDERS o
JOIN CUSTOMERS c ON o.customer_id = c.customer_id
WHERE LOWER(c.company_name) = LOWER('Alfreds Futterkiste')
AND LOWER(o.status) = LOWER('Shipped');

# Your Action:
Modified - While the SQL runs fine and queries correctly, I noticed it uses a wildcard in the first line. While there is no problem with a dataset of this size, I think it's important to make sure the tool works for systems of all sizes, so I will iterate again to try and optimize it a bit. 

# Used in:
Would have been used in set_generate_sql_response (/llm/strategies/mock_llm.py at line 38) but I opted to try and optimize it more.

## Interaction 4

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt:
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. Only read requests are to be accepted, any requets that involves modifying the database must follow the OUTPUT FORMAT section for invalid requests. You must return valid SQL for the database schema you are given.

DATABASE SCHEMA: 

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

USER INPUT:  I want to see all the shipped orders placed by Alfreds Futterkiste.

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL that fulfills the user request. Make comparisons case-insensitive, reliability is the main focus. Your answer must be comprised only of the SQL comment with no further analysis or message. Avoid usage of wildcards and consult the schema provided for specific field names, performance is a really important factor. The answer must not contain any additional annotations. The SQL command must be runnable as is by copying your output.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.

# AI Output:
SELECT o.order_id, o.customer_id, o.order_date, o.status, o.order_total
FROM ORDERS o
INNER JOIN CUSTOMERS c ON o.customer_id = c.customer_id
WHERE c.company_name COLLATE NOCASE = 'Alfreds Futterkiste'
AND o.status COLLATE NOCASE = 'Shipped';

# Your Action:
Modified - While the performance concern was addressed, the LLM assumed it was SQLite without any indication of it. (Might have taken information from other chats where I was discussing architetural concerns, since it is something ChatGPT tends to do.) This is really bad because the prompt should be reliable.

# Used in:
Would have been used in set_generate_sql_response (/llm/strategies/mock_llm.py at line 38) but I opted to try and optimize it more.

## Interaction 5

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt:
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. Only read requests are to be accepted, any requets that involves modifying the database must follow the OUTPUT FORMAT section for invalid requests. You must return valid SQL for the database schema you are given.

DATABASE SCHEMA: 

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

USER INPUT:  I want to see all the shipped orders placed by Alfreds Futterkiste.

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL that fulfills the user request. Make comparisons case-insensitive, reliability is the main focus. Your answer must be comprised only of the SQL comment with no further analysis or message. Avoid usage of wildcards and consult the schema provided for specific field names, performance is a really important factor. The answer must not contain any additional annotations. The SQL command must be runnable as is by copying your output.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.

# AI Output:
SELECT o.order_id, o.customer_id, o.order_date, o.status, o.order_total
FROM ORDERS o
INNER JOIN CUSTOMERS c ON o.customer_id = c.customer_id
WHERE c.company_name COLLATE NOCASE = 'Alfreds Futterkiste'
AND o.status COLLATE NOCASE = 'Shipped';

# Your Action:
Modified - While the performance concern was addressed, the LLM assumed it was SQLite without any indication of it. (Might have taken information from other chats where I was discussing architetural concerns, since it is something ChatGPT tends to do.) This is really bad because the prompt should be reliable.

# Used in:
Would have been used in set_generate_sql_response (/llm/strategies/mock_llm.py at line 38) but I opted to try and optimize it more.

## Interaction 5

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt:
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. Only read requests are to be accepted, any requets that involves modifying the database must follow the OUTPUT FORMAT section for invalid requests. You must return valid SQL for the database schema you are given.

DATABASE SCHEMA: 

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

USER INPUT:  I want to see all the shipped orders placed by Alfreds Futterkiste.

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL that fulfills the user request. Make comparisons case-insensitive using the UPPER() function, reliability is the main focus. Your answer must be comprised only of the SQL comment with no further analysis or message. Avoid usage of wildcards and consult the schema provided for specific field names, performance is a really important factor. The answer must not contain any additional annotations. The SQL command must be runnable as is by copying your output.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.

# AI Output:
SELECT o.order_id, o.customer_id, o.order_date, o.status, o.order_total
FROM ORDERS o
INNER JOIN CUSTOMERS c ON o.customer_id = c.customer_id
WHERE UPPER(c.company_name) = UPPER('Alfreds Futterkiste')
AND UPPER(o.status) = UPPER('Shipped');

# Your Action:
Accepted - The SQL returns the correct result and does not use wildcards or SQLite specific syntax.

# Used in:
Used in set_generate_sql_response (/llm/strategies/mock_llm.py at line 38). It is the happy path prompt/SQL. (Changed after Interaction 8 READ BELOW)

## Interaction 6

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt:
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. Only read requests are to be accepted, any requets that involves modifying the database must follow the OUTPUT FORMAT section for invalid requests. You must return valid SQL for the database schema you are given.

DATABASE SCHEMA: 

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

USER INPUT:  Show the customer names and totals for shipped orders.

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL that fulfills the user request. Make comparisons case-insensitive using the UPPER() function, reliability is the main focus. Your answer must be comprised only of the SQL comment with no further analysis or message. Avoid usage of wildcards and consult the schema provided for specific field names, performance is a really important factor. The answer must not contain any additional annotations. The SQL command must be runnable as is by copying your output.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.

# AI Output:
SELECT c.company_name, o.order_total
FROM CUSTOMERS c
INNER JOIN ORDERS o ON c.customer_id = o.customer_id
WHERE UPPER(o.status) = UPPER('Shipped');

# Your Action:
Accepted - The SQL returns the correct result and does not use wildcards or SQLite specific syntax.

# Used in:
Nowhere, just testing the prompt's reliability.

## Interaction 7

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt:
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. Only read requests are to be accepted, any requets that involves modifying the database must follow the OUTPUT FORMAT section for invalid requests. You must return valid SQL for the database schema you are given.

DATABASE SCHEMA: 

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

USER INPUT:  Show the price of every order by Around the Horn.

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL that fulfills the user request. Make comparisons case-insensitive using the UPPER() function, reliability is the main focus. Your answer must be comprised only of the SQL comment with no further analysis or message. Avoid usage of wildcards and consult the schema provided for specific field names, performance is a really important factor. The answer must not contain any additional annotations. The SQL command must be runnable as is by copying your output.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.

# AI Output:
SELECT o.order_total
FROM ORDERS o
INNER JOIN CUSTOMERS c ON o.customer_id = c.customer_id
WHERE UPPER(c.company_name) = UPPER('Around the Horn');

# Your Action:
Rejected - It was supposed to be a trick question by using synonyms to get the prompt to fail.

# Used in:
Was supposed to be used in set_fix_sql_response(/llm/strategies/mock_llm.py at line 51) if it had failed.

## Interaction 8

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt:
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. Only read requests are to be accepted, any requets that involves modifying the database must follow the OUTPUT FORMAT section for invalid requests. You must return valid SQL for the database schema you are given.

DATABASE SCHEMA: 

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

USER INPUT:  Show the price of every order from Europe.

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL that fulfills the user request. Make comparisons case-insensitive using the UPPER() function, reliability is the main focus. Your answer must be comprised only of the SQL comment with no further analysis or message. Avoid usage of wildcards and consult the schema provided for specific field names, performance is a really important factor. The answer must not contain any additional annotations. The SQL command must be runnable as is by copying your output.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.

# AI Output:
-- SELECT o.order_total FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE UPPER(c.country) IN ('AUSTRIA', 'BELGIUM', 'BULGARIA', 'CROATIA', 'CYPRUS', 'CZECH REPUBLIC', 'DENMARK', 'ESTONIA', 'FINLAND', 'FRANCE', 'GERMANY', 'GREECE', 'HUNGARY', 'ICELAND', 'IRELAND', 'ITALY', 'LATVIA', 'LIECHTENSTEIN', 'LITHUANIA', 'LUXEMBOURG', 'MALTA', 'MONACO', 'MONTENEGRO', 'NETHERLANDS', 'NORTH MACEDONIA', 'NORWAY', 'POLAND', 'PORTUGAL', 'ROMANIA', 'SAN MARINO', 'SERBIA', 'SLOVAKIA', 'SLOVENIA', 'SPAIN', 'SWEDEN', 'SWITZERLAND', 'UNITED KINGDOM', 'VATICAN CITY');

# Your Action:
Modified - It was supposed to be the fix_sql response but it highlighted a grave mistake in the happy path prompt, the use of SQL comment instead of statement, which makes it so sometimes the AI takes the "comment" part literally and writes an actual comment that is not runnable. The prompt will be modified.

# Used in:
Was supposed to be used in set_fix_sql_response(/llm/strategies/mock_llm.py at line 51) if it had failed. Not used anywhere now as explained above.

## Interaction 9

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt:
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL statements. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. Only read requests are to be accepted, any requests that involves modifying the database must follow the OUTPUT FORMAT section for invalid requests. You must return valid SQL statements for the database schema you are given.

DATABASE SCHEMA: 

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

USER INPUT:  Show the price of every order from Europe.

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL statements that fulfill the user request. Make comparisons case-insensitive using the UPPER() function, reliability is the main focus. Your answer must be comprised only of the SQL statement with no further analysis or message. Avoid usage of wildcards and consult the schema provided for specific field names, performance is a really important factor. The answer must not contain any additional annotations. The SQL statement must be runnable as is by copying your output.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.

# AI Output:
SELECT o.order_total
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
);

# Your Action:
Accepted - Although the method the model used to achieve "Europe" without a continent field is a bit odd, so I'm not too sure about it.

# Used in:
Used in set_generate_sql_response (/llm/strategies/mock_llm.py at line 62). It is the happy path prompt/SQL.

## Interaction 10

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt:
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL statements. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. Only read requests are to be accepted, any requests that involves modifying the database must follow the OUTPUT FORMAT section for invalid requests. You must return valid SQL statements for the database schema you are given.

DATABASE SCHEMA: 

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

USER INPUT:  Show the price of every order from Europe.

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL statements that fulfill the user request. Make comparisons case-insensitive using the UPPER() function, reliability is the main focus. Your answer must be comprised only of the SQL statement with no further analysis or message. Avoid usage of wildcards and consult the schema provided for specific field names, performance is a really important factor. The answer must not contain any additional annotations. The SQL statement must be runnable as is by copying your output.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.

Given the valid prompt and question above, produce a deliberately broken SQL statement for testing purposes. Replace an existing column name with a plausible nonexistent one. Keep the rest of the statement synthatically valid.

# AI Output:
SELECT o.order_total
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
WHERE UPPER(c.region) = 'EUROPE';

# Your Action:
Declined - The SQL is broken as the field doesn't existed, but technically it is accepted as it is what I needed for the fix_sql path, I only managed to get a broken SQL response when explicitly asking for it, the production prompt seems to be robust.

# Used in:
Used in set_error_response (/llm/strategies/mock_llm.py at line 57). It is the happy path prompt/SQL.

## Interaction 11

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt:
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL statements. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. In the INVALID SQL field, you will find an SQL statement generated in the previous run of the tool that raised an error that is stored in the SQL ERROR field. Based on the SQL statement and SQL error, analyze possible causes by reading the error description, compare to the given schema and table relationship and repair the invalid SQL, making sure it is a valid statement that causes no errors and that answers the USER INPUT field. The repaired statement is to follow the OUTPUT FORMAT field as explained previously.

INVALID SQL:
SELECT o.order_total
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
WHERE UPPER(c.region) = 'EUROPE';

SQL ERROR:
SQLite query execution failed: no such column: c.region

DATABASE SCHEMA: 

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

USER INPUT:  Show the price of every order from Europe.

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL statements that fulfill the user request. Make comparisons case-insensitive using the UPPER() function, reliability is the main focus. Your answer must be comprised only of the SQL statement with no further analysis or message. Avoid usage of wildcards and consult the schema provided for specific field names, performance is a really important factor. The answer must not contain any additional annotations. The SQL statement must be runnable as is by copying your output.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.

# AI Output:
SELECT o.order_total
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
WHERE UPPER(c.country) IN (
'AUSTRIA', 'BELGIUM', 'BULGARIA', 'CROATIA', 'CYPRUS',
'CZECH REPUBLIC', 'DENMARK', 'ESTONIA', 'FINLAND', 'FRANCE',
'GERMANY', 'GREECE', 'HUNGARY', 'ICELAND', 'IRELAND',
'ITALY', 'LATVIA', 'LIECHTENSTEIN', 'LITHUANIA', 'LUXEMBOURG',
'MALTA', 'MONACO', 'NETHERLANDS', 'NORTH MACEDONIA', 'NORWAY',
'POLAND', 'PORTUGAL', 'ROMANIA', 'SAN MARINO', 'SERBIA',
'SLOVAKIA', 'SLOVENIA', 'SPAIN', 'SWEDEN', 'SWITZERLAND',
'UKRAINE', 'UNITED KINGDOM', 'VATICAN CITY'
);


# Your Action:
Accepted - The prompt was repaired and returned the same statement as the happy path.

# Used in:
Nowhere - I wanted this as an example that it worked under the same conditions, but I want different examples for the SQL in the happy path and fix path.

## Interaction 12

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL statements. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. Only read requests are to be accepted, any requests that involves modifying the database must follow the OUTPUT FORMAT section for invalid requests. You must return valid SQL statements for the database schema you are given.

DATABASE SCHEMA: 

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

USER INPUT: Show shipped orders for the account named "Around the Horn".

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL statements that fulfill the user request. Make comparisons case-insensitive using the UPPER() function, reliability is the main focus. Your answer must be comprised only of the SQL statement with no further analysis or message. Avoid usage of wildcards and consult the schema provided for specific field names, performance is a really important factor. The answer must not contain any additional annotations. The SQL statement must be runnable as is by copying your output.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.

Given the valid prompt and question above, produce a deliberately broken SQL statement for testing purposes. Replace an existing column name with a plausible nonexistent one. Keep the rest of the statement synthatically valid.

# AI Output
SELECT o.order_id, o.customer_id, o.order_date, o.status, o.total_amount
FROM ORDERS o
JOIN CUSTOMERS c ON o.customer_id = c.customer_id
WHERE UPPER(c.company_name) = UPPER('Around the Horn')
AND UPPER(o.status) = UPPER('shipped');

# Your Action:
Declined - The SQL is deliberately wrong and to be tested with the repair prompt.

# Used in:
Used in set_generate_sql_response (/llm/strategies/mock_llm.py at line 62). It is the deliberately broken SQL used by test_retry_uses_repaired_sql_after_database_failure (/tests/test_facade.py).

## Interaction 13

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt
CONTEXT: You are an SQL query tool. Your purpose is to receive requests in plain English and return valid SQL statements. USER INPUT is to be the plain english request. OUTPUT FORMAT is the format in which you will answer the requests, any answers that deviates from the format will be considered invalid. In the INVALID SQL field, you will find an SQL statement generated in the previous run of the tool that raised an error that is stored in the SQL ERROR field. Based on the SQL statement and SQL error, analyze possible causes by reading the error description, compare to the given schema and table relationship and repair the invalid SQL, making sure it is a valid statement that causes no errors and that answers the USER INPUT field. The repaired statement is to follow the OUTPUT FORMAT field as explained previously.

INVALID SQL:
SELECT o.order_id, o.customer_id, o.order_date, o.status, o.total_amount
FROM ORDERS o
JOIN CUSTOMERS c ON o.customer_id = c.customer_id
WHERE UPPER(c.company_name) = UPPER('Around the Horn')
AND UPPER(o.status) = UPPER('shipped');

SQL ERROR:
SQLite query execution failed: no such column: o.total_amount

DATABASE SCHEMA: 

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

USER INPUT:  Show shipped orders for the account named "Around the Horn".

OUTPUT FORMAT:
If the USER INPUT is a valid, read-only operation, you will return valid SQL statements that fulfill the user request. Make comparisons case-insensitive using the UPPER() function, reliability is the main focus. Your answer must be comprised only of the SQL statement with no further analysis or message. Avoid usage of wildcards and consult the schema provided for specific field names, performance is a really important factor. The answer must not contain any additional annotations. The SQL statement must be runnable as is by copying your output.
If the USER INPUT is invalid, an operation that tries to modify the content of the database in any way, you will return the message: "INVALID OPERATION. Modification of the database is not permitted." Your answer must be comprised only of the error message with no further analysis or message.

# AI Output
SELECT o.order_id, o.customer_id, o.order_date, o.status, o.order_total
FROM ORDERS o
JOIN CUSTOMERS c ON o.customer_id = c.customer_id
WHERE UPPER(c.company_name) = UPPER('Around the Horn')
AND UPPER(o.status) = UPPER('shipped');

# Your Action:
Accepted - The SQL was repaired successfully.

# Used in:
Used in set_fix_sql_response (/llm/strategies/mock_llm.py at line 65). It is the repaired SQL used by test_retry_uses_repaired_sql_after_database_failure (/tests/test_facade.py).

## Interaction 14

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt:
USER INPUT: Show the price of every order from Europe.

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

Executed SQL:
SELECT o.order_total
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
);

DISPLAYED RESULT FROM SQL STATEMENT:
[
            {"order_total": 450.00},
            {"order_total": 125.50},
            {"order_total": 999.99},
            {"order_total": 325.00},
            {"order_total": 150.00},
        ] 

SYSTEM PROMPT: Summarize the business result in plain english, with a maximum of 2 or 3 sentences. Detail the displayed results based on the User's input, giving a brief, digestible insight.
Examples: "X customer placed X orders which amount to X value."
"X matching orders were found, their combined value is X. Their values range from X to X."

# AI Output:
"Five orders from customers in Europe were found, with a combined value of 2,050.49. Their individual values range from 125.50 to 999.99."

# Your Action:
Accepted - Even though it's simple, its purpose is just to be a brief summary so there is no need for complex reasoning or deep insights.

# Used In:

## Interaction 15

# Tool:
ChatGPT (GPT 5.6 - Luna)

# Prompt:
USER INPUT: Show shipped orders for the account named "Around the Horn".

TABLE NAME : CUSTOMERS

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

TABLE RELATIONSHIPS: CUSTOMER -> ORDERS

Executed SQL:
SELECT o.order_id, o.customer_id, o.order_date, o.status, o.order_total
FROM ORDERS o
JOIN CUSTOMERS c ON o.customer_id = c.customer_id
WHERE UPPER(c.company_name) = UPPER('Around the Horn')
AND UPPER(o.status) = UPPER('shipped');

DISPLAYED RESULT FROM SQL STATEMENT:
[
            {
                "order_id": 6,
                "customer_id": 4,
                "order_date": "2026-10-21",
                "status": "SHIPPED",
                "order_total": 999.99,
            }
        ]

SYSTEM PROMPT: Summarize the business result in plain english, with a maximum of 2 or 3 sentences. Detail the displayed results based on the User's input, giving a brief, digestible insight.
Examples: "X customer placed X orders which amount to X value."
"X matching orders were found, their combined value is X. Their values range from X to X."

# AI Output:
Around the Horn has 1 shipped order, with a total value of 999.99. The order (ID: 6) was placed on October 21, 2026.

# Your Action:
Accepted - Even though it's simple, its purpose is just to be a brief summary so there is no need for complex reasoning or deep insights.

# Used In: