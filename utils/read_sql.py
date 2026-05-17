from dotenv import load_dotenv
import os

# Load environment variable from .env file
load_dotenv()
src_query = os.getenv("SRC_QUERY")

def read_sql(table_name):
    #open your file .sql
    with open(f"{src_query}{table_name}.sql", 'r') as file:
        content = file.read()

    #return query text
    return content