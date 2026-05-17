from pangres import upsert
from datetime import datetime
from utils.handle_error import handle_error
from utils.etl_log import etl_log
from utils.db_conn import db_connection

def load_staging(data, schema:str, idx_name: str, table_name: str):
    try:
        # create connection to database
        _, stg_engine, _, _ = db_connection()

        # set data index or primary key
        data = data.set_index(idx_name)

        # Do upsert (Update for existing data and Insert for new data)
        upsert(con = stg_engine,
                df = data,
                table_name = table_name,
                schema = schema,
                if_row_exists = "update")

        #create success log message
        log_msg = {
                "step" : "staging",
                "component":"load",
                "status": "success",
                "table_name": table_name,
                "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Current timestamp
            }
        # return data
    except Exception as e:

        #create fail log message
        log_msg = {
            "step" : "staging",
            "component":"load",
            "status": "failed",
            "table_name": table_name,
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S") , # Current timestamp
            "error_msg": str(e)
        }

        # Handling error: save data to Object Storage
        try:
            handle_error(data = data, bucket_name='error-paccafe', table_name= table_name)
        except Exception as e:
            print(e)
    finally:
        etl_log(log_msg)

