import sqlite3
import os 
from sqlalchemy import create_engine
from sqlalchemy import text

DB_PATH = "data/warehouse/warehouse.db"

def get_connection():#Already tested
    os.makedirs("data/warehouse", exist_ok=True)
    return sqlite3.connect(DB_PATH)

def truncate_fact_table(engine):
    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE fact_applications"))

def create_warehouse_schema():#Already tested

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dim_candidate (
        candidate_key INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT,
        last_name TEXT,
        email TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dim_country (
        country_key INTEGER PRIMARY KEY AUTOINCREMENT,
        country_name TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dim_seniority (
        seniority_key INTEGER PRIMARY KEY AUTOINCREMENT,
        seniority_level TEXT
    )
    """);

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dim_technology (
        technology_key INTEGER PRIMARY KEY AUTOINCREMENT,
        technology_name TEXT
    )
    """);

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dim_date (
        date_key INTEGER PRIMARY KEY,
        full_date DATE,
        year INTEGER,
        month INTEGER,
        day INTEGER,
        quarter INTEGER
    """);

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fact_applications (
            application_id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_key INTEGER,
            date_key INTEGER,
            country_key INTEGER,
            seniority_key INTEGER,
            technology_key INTEGER,
            yoe INTEGER,
            code_challenge_score INTEGER,
            technical_interview_score INTEGER,
            is_hired INTEGER,
            FOREIGN KEY (candidate_key) REFERENCES dim_candidate(candidate_key),
            FOREIGN KEY (date_key) REFERENCES dim_date(date_key),
            FOREIGN KEY (country_key) REFERENCES dim_country(country_key),
            FOREIGN KEY (seniority_key) REFERENCES dim_seniority(seniority_key),
            FOREIGN KEY (technology_key) REFERENCES dim_technology(technology_key)
    """);

def load_dimension_table(table_name, df):#Already Tested

    conn = get_connection()

    df.to_sql(
        table_name,
        conn,
        if_exists="append",
        index=False
    )

    conn.close()

def load_fact_table(table_name, df):#Already tested

    conn = get_connection()

    df.to_sql(
        table_name,
        conn,
        if_exists="append",
        index=False
    )

    conn.close()

    print(f"✅ {table_name} loaded")

from sqlalchemy import create_engine, text

def load_to_sqlserver(server, database, tables: dict):

    connection_string = (
        f"mssql+pyodbc://@{server}/{database}"
        "?driver=ODBC+Driver+17+for+SQL+Server"
        "&trusted_connection=yes"
    )

    engine = create_engine(connection_string)

    with engine.begin() as conn:

        #Clean tables
        conn.execute(text("TRUNCATE TABLE fact_applications"))
        conn.execute(text("TRUNCATE TABLE dim_date"))
        conn.execute(text("TRUNCATE TABLE dim_country"))
        conn.execute(text("TRUNCATE TABLE dim_technology"))
        conn.execute(text("TRUNCATE TABLE dim_seniority"))
        conn.execute(text("TRUNCATE TABLE dim_candidate"))

        #Insert data
        for table_name, df in tables.items():
            df.to_sql(
                name=table_name,
                con=conn,
                if_exists="append",
                index=False
            )

    print("✅ Data loaded into SQL Server successfully.")