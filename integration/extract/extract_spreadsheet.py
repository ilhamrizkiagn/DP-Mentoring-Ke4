from utils.init_key_file import init_key_file
from utils.etl_log import etl_log
import pandas as pd
from datetime import datetime

def extract_sheet(key_file:str, worksheet_name: str) -> pd.DataFrame:
    try:
        # init sheet
        sheet_result = init_key_file(key_file)

        worksheet_result = sheet_result.worksheet(worksheet_name)

        df_result = pd.DataFrame(worksheet_result.get_all_values())

        # set first rows as columns
        df_result.columns = df_result.iloc[0]

        # get all the rest of the values
        df_result = df_result[1:].copy()

        # success log message
        log_msg = {
                "step" : "staging",
                "component":"extraction",
                "status": "success",
                "table_name": worksheet_name,
                "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Current timestamp
            }
        
        return df_result
    
    except Exception as e:
        # fail log message
        log_msg = {
                "step" : "staging",
                "component":"extraction",
                "status": "failed",
                "table_name": worksheet_name,
                "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),  # Current timestamp
                "error_msg": str(e)
            }
    finally:
        # load log to csv file
        etl_log(log_msg)
