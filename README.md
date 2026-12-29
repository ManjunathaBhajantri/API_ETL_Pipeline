# API ETL Pipeline

## Project Overview

A Python-based ETL (Extract, Transform, Load) pipeline that extracts user data from a REST API, transforms and validates the records, and loads the processed data into Microsoft SQL Server.

The project demonstrates practical Data Engineering concepts, including API integration, data quality validation, database connectivity, UPSERT operations, logging, and error handling.

## Architecture

```text
REST API (JSONPlaceholder)
          |
          v
   Extract API Data
          |
          v
 Transform & Validate
          |
          v
   Valid / Rejected Records
          |
          v
    Microsoft SQL Server
          |
          v
       API_Users
```

## Technologies Used

- Python
- REST API
- JSON
- Requests
- Microsoft SQL Server
- PyODBC
- Python Logging
- python-dotenv

## Project Features

- Extracts user data from a REST API.
- Handles HTTP responses and request errors.
- Transforms and standardizes user records.
- Validates required fields and data types.
- Separates valid and rejected records.
- Loads data into Microsoft SQL Server.
- Implements INSERT and UPDATE (UPSERT) operations.
- Prevents duplicate records using existing user IDs.
- Uses environment variables for database configuration.
- Implements logging and exception handling.

## API Source

The project uses the JSONPlaceholder API.

Endpoint:

https://jsonplaceholder.typicode.com/users

The API provides sample user information in JSON format.

## Database Configuration

Database: `DE_Learning`

Destination table: `dbo.API_Users`

```sql
CREATE TABLE dbo.API_Users
(
    user_id INT PRIMARY KEY,
    name NVARCHAR(100),
    username NVARCHAR(100),
    email NVARCHAR(150),
    city NVARCHAR(100)
);
```

## Project Structure

```text
API_ETL/
│
├── .gitignore
├── config.py
├── db_connection.py
├── extract_api.py
├── transform_api.py
├── load_api.py
├── main.py
│
└── logs/
    └── api_etl.log
```

*Note: The logs directory and log file are generated locally when the pipeline runs and are not committed to GitHub.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ManjunathaBhajantri/API_ETL_Pipeline.git
```

### 2. Navigate to the project directory

```bash
cd API_ETL_Pipeline
```

### 3. Install required Python packages

```bash
pip install requests pyodbc python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project directory.

Example:

```env
ETL_ENV=DEVELOPMENT
DB_SERVER=YOUR_SERVER_NAME
DB_DRIVER=ODBC Driver 18 for SQL Server
DB_NAME=DE_Learning
```

Replace the server name with your actual SQL Server instance.

Do not upload your `.env` file or credentials to GitHub.

### 5. Create the destination table

Run the SQL table creation script provided in the Database Configuration section using SQL Server Management Studio.

### 6. Run the ETL pipeline

```bash
python main.py
```

## ETL Execution Flow

1. **Extract:** Retrieve user records from the REST API.
2. **Transform:** Clean and standardize user information.
3. **Validate:** Check required fields and reject invalid records.
4. **Load:** Insert new records and update existing records in SQL Server.
5. **Monitor:** Record pipeline execution information using Python logging.

## Testing and Validation

The pipeline was tested with the JSONPlaceholder API.

Observed results during development:

| Operation | Result |
|---|---:|
| Records extracted | 10 |
| Valid records | 10 |
| Rejected records | 0 |
| First run inserted | 10 |
| Second run inserted | 0 |
| Second run updated | 10 |

The repeated execution demonstrated that existing user IDs were detected and duplicate inserts were avoided.

## Future Improvements

- Implement API pagination.
- Add retry mechanisms for transient API failures.
- Persist rejected records in a SQL Server quarantine table.
- Implement incremental API extraction.
- Add hash-based change detection to avoid unnecessary updates.
- Introduce automated unit testing.

## Author

**Manjunatha Bhajantri**

Aspiring Data Engineer

GitHub: https://github.com/ManjunathaBhajantri

---

*This project was developed as part of my hands-on Data Engineering learning journey.*
