import os , json
import pandas as pd
from .constant import ds_dir_path


def check_ds_path():
    print(ds_dir_path)

def file_exists(file_path):
    if not os.path.exists(file_path):
        print("File not found")
        return False
    return True

# To do merge this with excel one
def retrieve_df_csv(excel_name):
    file_path = os.path.join(ds_dir_path , excel_name)
    if not file_exists(file_path):
        return None
    return pd.read_csv(file_path)

def save_df_csv(df, excel_name):
    file_path = os.path.join(ds_dir_path , excel_name)
    return df.to_csv(file_path , index=False)

def retrieve_df_excel(csv_name , sheet_name= None):
    file_path = os.path.join(ds_dir_path , csv_name)
    if not file_exists(file_path):
        return None
    sn = 0 if not sheet_name else sheet_name
    return pd.read_excel(file_path , sheet_name=sn)

def retrieve_df_json(json_name):
    file_path = os.path.join(ds_dir_path , json_name)
    if not file_exists(file_path):
        return None
    with open( file_path, "r") as f:
        return json.loads(f.read())



