import gspread
from oauth2client.service_account import ServiceAccountCredentials
from dotenv import load_dotenv
import os

# load environment fro .env file
load_dotenv()

def init_key_file(key_file):
    cred_path = os.getenv("CRED_PATH")

    scope = ['https://spreadsheets.google.com/feeds',
             'https://www.googleapis.com/auth/drive']

    #Define your credentials
    credentials = ServiceAccountCredentials.from_json_keyfile_name(cred_path, scope) # Your json file here

    gc = gspread.authorize(credentials)

    #open spreadsheet file by key
    sheet_result = gc.open_by_key(key_file)

    return sheet_result