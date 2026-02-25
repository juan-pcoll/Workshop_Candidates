import pandas as pd
from sqlalchemy import create_engine

def get_engine():
    connection_string = (
        "mssql+pyodbc://@localhost\\SQLEXPRESS/ETL_Workshop"
        "?driver=ODBC+Driver+17+for+SQL+Server"
        "&trusted_connection=yes"
    )
    return create_engine(connection_string)

def run_query(query):
    engine = get_engine()
    df = pd.read_sql(query, engine)
    return df

#Queries:

def hires_by_technology():
    query = """
    SELECT 
        t.technology,
        COUNT(*) AS total_hires
    FROM fact_applications f
    JOIN dim_technology t ON f.technology_key = t.technology_key
    WHERE f.is_hired = 1
    GROUP BY t.technology
    ORDER BY total_hires DESC;
    """
    return run_query(query)

def hires_by_year():
    query = """
    SELECT d.year, COUNT(*) AS total_hires
    FROM fact_applications f
    JOIN dim_date d ON f.date_key = d.date_key
    WHERE f.is_hired = 1
    GROUP BY d.year
    ORDER BY d.year
    """
    return run_query(query)

def hires_by_seniority():
    query = """
    SELECT s.seniority, COUNT(*) AS total_hires
    FROM fact_applications f
    JOIN dim_seniority s ON f.seniority_key = s.seniority_key
    WHERE f.is_hired = 1
    GROUP BY s.seniority
    ORDER BY total_hires DESC
    """
    return run_query(query)

def hire_rate():
    query = """
    SELECT 
        ROUND(
            100.0 * SUM(CASE WHEN is_hired = 1 THEN 1 ELSE 0 END) / COUNT(*),
            2
        ) AS hire_rate_percentage
    FROM fact_applications
    """
    return run_query(query)

def hired_by_country():
        query = """
        SELECT 
            c.country,
            d.year,
            COUNT(*) AS total_hires
        FROM fact_applications f
        JOIN dim_country c ON f.country_key = c.country_key
        JOIN dim_date d ON f.date_key = d.date_key
        WHERE f.is_hired = 1
        AND c.country IN ('United States of America', 'Brazil', 'Colombia', 'Ecuador')
        GROUP BY c.country, d.year
        ORDER BY d.year, c.country; 
        """
        return run_query(query)

def technology_success_rate():
    query = """
    SELECT 
        t.technology,
        COUNT(*) AS total_applications,
        SUM(f.is_hired) AS total_hires,
        ROUND(
            100.0 * SUM(f.is_hired) / COUNT(*),
            2
        ) AS success_rate_percentage
    FROM fact_applications f
    JOIN dim_technology t ON f.technology_key = t.technology_key
    GROUP BY t.technology
    ORDER BY success_rate_percentage DESC;
    """
    return run_query(query)
