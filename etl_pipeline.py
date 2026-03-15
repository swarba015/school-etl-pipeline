# etl_pipeline.py — your interview project
import pandas as pd
import logging
from sqlalchemy import create_engine

logging.basicConfig(
    filename='pipeline.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def extract(filepath):
    logging.info(f'Extracting: {filepath}')
    return pd.read_csv(filepath)

def validate(df, name):
    assert not df.empty, f"{name} is empty"
    assert df.isnull().sum().sum() == 0, f"{name} has nulls"
    logging.info(f"Validation passed: {name}")

def transform(df):
    df.columns = df.columns.str.lower().str.strip()
    return df

def load(df, table, engine):
    df.to_sql(table, engine, if_exists='replace', index=False)
    logging.info(f"Loaded {len(df)} rows to {table}")

def run_pipeline():
    try:
        engine = create_engine(
            "mssql+pyodbc://NUZHAT\\SQLEXPRESS/school_db?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
        )
        import glob
        files = glob.glob(r"C:\Users\nuzha\Downloads\data\*.csv")
        logging.info(f"Found {len(files)} files to process")
        for filepath in files:
            table_name = filepath.split("\\")[-1].replace(".csv", "_clean")
            df = extract(filepath)
            validate(df, table_name)
            df = transform(df)
            load(df, table_name, engine)
            print(f"Loaded {table_name}")
        print("All files loaded successfully")
    except Exception as e:
        logging.error(f"Pipeline failed: {e}")
        raise

if __name__ == "__main__":
    run_pipeline()