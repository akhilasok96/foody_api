import os
import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row
from fastapi import HTTPException, status

# Load the variables from the .env file into the environment
load_dotenv()

# A generator is a function that can be paused and resumed.
# Instead of return, it uses yield. When Python hits yield,
# it hands a value back, but it freezes the function's state.
# All the local variables, the current line of code, and the 
# execution context are kept alive in memory, just waiting 
# to be unpaused.
# get_db_connection is a generator since it can be paused and resumed with the help of yield
def get_db_connection():
    try:
        conn = psycopg.connect(
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            row_factory=dict_row
        )
        
    except psycopg.OperationalError as e:
        print(f"Failed to connect to the database: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not connect to the database at this time."
        )
    
    try:
        # PAUSE & HANDOFF: Give the connection to the route
        # When Python hits yield, it suspends the function's 
        # execution, hands the conn variable to your API route,
        # and just waits. Once your API route finishes sending 
        # the JSON response to the user, Python "unpauses" the 
        # generator and immediately runs whatever is below yield
        # (which in your case, is the finally block that closes the connection).
        yield conn
        
    finally:
        # TEARDOWN: The route is done, run the cleanup
        conn.close()