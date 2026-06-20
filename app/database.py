import os
import psycopg
import sys
from dotenv import load_dotenv
from psycopg.rows import dict_row

# Load the variables from the .env file into the environment
load_dotenv()

# future improvement note:
# use pydantic for validating env variables
# FastAPI's "Dependency Injection" (Depends) to safely open and close-
# -a fresh database connection for each user request

try:
    conn = psycopg.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        row_factory=dict_row
    )
    cur = conn.cursor()
        
except psycopg.OperationalError as e:
    print(f"Failed to connect to the database: {e}")
    sys.exit(1)
