# extract
from integration.extract.exctact_database import extract_database
from integration.extract.extract_spreadsheet import extract_sheet

# staging
from integration.staging.load_staging import load_staging

from dotenv import load_dotenv
import os
import numpy as np

# load env
load_dotenv()
src_query = os.getenv("SRC_QUERY")
key_file = os.getenv("KEY_SPREADSHEET")

if __name__ == "__main__":
    print("===== Start Data Integration =====\n")

    print("===== Start Extract Data =====\n")
    extracted_data = {}
    db_files = os.listdir(src_query)
    for file in db_files:
        if file == 'log.sql':
            continue

        # extract database
        filename = file.replace(".sql", "")
        
        df_db = extract_database(filename)
        extracted_data[filename] = df_db
    

    # extract spreadsheet
    df_sheet = extract_sheet(key_file=key_file,
                             worksheet_name="store_branch")
    
    extracted_data['store_branch'] = df_sheet
    
    print("===== Finished Extract Data =====\n")

    print("===== Start Load Data to Staging =====\n")
    for table, df in extracted_data.items():
        if table == 'inventory_tracking':
            set_index = 'tracking_id'

        elif table == 'customers':
            set_index = 'customer_id'

        elif table == 'store_branch':
            set_index = 'store_id'

        elif table == 'products':
            set_index = table.replace("s","_id")
            df['store_branch'] = np.random.randint(1, 4, size=len(df))

        else:
            set_index = table.replace("s","_id")

        load_staging(data=df, schema='public', idx_name=set_index, table_name=table)

    print("===== Finished Load Data to Staging =====\n")
