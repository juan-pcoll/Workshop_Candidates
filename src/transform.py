import pandas as pd 


def cleaning(df):

    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    print("Columns after normalization:", df.columns.tolist())
    print("Total columns:", len(df.columns))

    expected_columns = {
    "first_name",
    "last_name",
    "email",
    "application_date",
    "country",
    "yoe",
    "seniority",
    "technology",
    "code_challenge_score",
    "technical_interview_score"
    }

    actual_columns = set(df.columns)

    missing = expected_columns - actual_columns
    extra = actual_columns - expected_columns

    print("Actual columns:", actual_columns)
    print("Missing columns:", missing)
    print("Extra columns:", extra)

    if missing:
        raise ValueError(f"Missing columns: {missing}")
    
    #Data type convertion
    df["application_date"] = pd.to_datetime(df["application_date"], errors="coerce")
    df["yoe"] = pd.to_numeric(df["yoe"], errors="coerce")
    df["code_challenge_score"] = pd.to_numeric(df["code_challenge_score"], errors="coerce")
    df["technical_interview_score"] = pd.to_numeric(df["technical_interview_score"], errors="coerce")

    #Critic Null elimination
    df = df.dropna(subset=[
        "application_date",
        "code_challenge_score",
        "technical_interview_score"
    ])
    
    return df
    
def hired_rule(df):#Already tested

    df["is_hired"] = (
        (df["code_challenge_score"] >= 7) &
        (df["technical_interview_score"] >= 7)
    ).astype(int)

    return df

def transform_candidate(df):

    dim_candidate = (
        df[["first_name", "last_name", "email"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    dim_candidate["candidate_key"] = dim_candidate.index + 1

    return dim_candidate

def transform_country(df):

    dim_country = (
        df[["country"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    dim_country["country_key"] = dim_country.index + 1

    return dim_country

def transform_seniority(df):

    dim_seniority = (
        df[["seniority"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    dim_seniority["seniority_key"] = dim_seniority.index + 1

    return dim_seniority

def transform_technology(df):

    dim_technology = (
        df[["technology"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    dim_technology["technology_key"] = dim_technology.index + 1

    return dim_technology

def date_dimension(df):

    df["date_key"] = df["application_date"].dt.strftime("%Y%m%d").astype(int)

    dim_date = df[["date_key", "application_date"]].drop_duplicates().copy()

    dim_date["year"] = dim_date["application_date"].dt.year
    dim_date["month"] = dim_date["application_date"].dt.month
    dim_date["day"] = dim_date["application_date"].dt.day
    dim_date["quarter"] = dim_date["application_date"].dt.quarter

    dim_date = dim_date.rename(columns={"application_date": "full_date"})

    return dim_date

def fact_candidates(#Already tested
        df,
        dim_candidate,
        dim_country,
        dim_seniority,
        dim_technology,
        dim_date
):
    df = df.merge(
    dim_candidate[["candidate_key", "email"]],
    on="email",
    how="left"
    )

    df = df.merge(
    dim_country,
    on="country",
    how="left"
    )

    df = df.merge(
    dim_seniority,
    on="seniority",
    how="left"
    )

    df = df.merge(
    dim_technology,
    on="technology",
    how="left"
    )

    fact_applications = df[[
        "candidate_key",
        "country_key",
        "seniority_key",
        "date_key",
        "technology_key",
        "yoe",
        "code_challenge_score",
        "technical_interview_score",
        "is_hired"
    ]].copy()

    fact_applications = fact_applications.reset_index(drop=True)
    fact_applications["application_id"] = fact_applications.index + 1   

    return fact_applications
#Final function 
def transform_data(df):#Already tested
    print(">>> TRANSFORM DATA EXECUTED")
    
    # 1. Cleaning
    df = cleaning(df)

    # 2. Apply hired rule
    df = hired_rule(df)

    # 3. Create dimensions
    dim_candidate = transform_candidate(df)
    dim_country = transform_country(df)
    dim_seniority = transform_seniority(df)
    dim_technology = transform_technology(df)
    dim_date = date_dimension(df)

    # 4. Create fact table
    fact_applications = fact_candidates(
        df,
        dim_candidate,
        dim_country,
        dim_seniority,
        dim_technology,
        dim_date
    )

    return {
        "dim_candidate": dim_candidate,
        "dim_country": dim_country,
        "dim_seniority": dim_seniority,
        "dim_technology": dim_technology,
        "dim_date": dim_date,
        "fact_applications": fact_applications
    }