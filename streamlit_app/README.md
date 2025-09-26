# repo
https://github.com/wiweq05/PostgresHealthCheck

# Postgres Health Check Streamlit App

A Streamlit web application for running PostgreSQL health check queries loaded from an Excel file.

## Overview

This app allows you to connect to a PostgreSQL database and execute predefined health check queries stored in an Excel spreadsheet (`poet_sql.xlsx`). You can run individual queries or execute all queries at once with progress tracking.

## Features

- Connect to PostgreSQL databases via sidebar configuration
- Load and display queries from Excel file
- Run individual queries with results display
- Run all queries in batch with progress bar
- Support for both SELECT queries (displaying results) and other SQL commands

## Prerequisites

- Python 3.13 or higher
- PostgreSQL database access
- Excel file `poet_sql.xlsx` in the parent directory with the following columns:
  - `id`: Query identifier
  - `name`: Query name
  - `purpose`: Description of what the query checks
  - `query`: The SQL query to execute

## Installation

1. Navigate to the streamlit_app directory:
   ```bash
   cd streamlit_app
   ```

2. Install dependencies using uv (recommended):
   ```bash
   uv sync
   ```

   Or using pip:
   ```bash
   pip install -r requirements.txt
   ```

## Running the App

1. Ensure the `poet_sql.xlsx` file is present in the parent directory (`../poet_sql.xlsx`)

2. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

   Or using uv:
   ```bash
   uv run streamlit run app.py
   ```

3. Open your browser to the URL displayed (typically http://localhost:8501)

4. In the sidebar:
   - Enter your PostgreSQL connection details (host, port, database, user, password)
   - Click "Connect"

5. Once connected:
   - Select a query from the dropdown to run individually
   - Or click "Run All Queries" to execute all queries

## Usage

- **Connection**: Configure database connection in the sidebar
- **Query Selection**: Choose from available queries loaded from Excel
- **Individual Run**: Execute single queries and view results immediately
- **Batch Run**: Execute all queries with a progress indicator
- **Results**: SELECT queries display results in a table; other queries show affected row count

## Dependencies

- streamlit: Web app framework
- pandas: Data manipulation
- psycopg2-binary: PostgreSQL database adapter
- openpyxl: Excel file reading