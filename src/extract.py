import pandas as pd
import os

def extract_data(file_path: str):

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{file_path} not found")

    df = pd.read_csv(file_path, sep=";", encoding="utf-8-sig")

    print("Columns detected:", df.columns.tolist())

    return df