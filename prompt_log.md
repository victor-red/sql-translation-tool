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
Used in set_generate_sql_response (/llm/strategies/mock_llm.py at line 38). It is the happy path prompt/SQL.
