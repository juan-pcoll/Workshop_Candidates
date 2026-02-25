CREATE TABLE dim_candidate (
    candidate_key INT IDENTITY(1,1) PRIMARY KEY,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    email VARCHAR(150)
);

CREATE TABLE dim_country (
    country_key INT IDENTITY(1,1) PRIMARY KEY,
    country VARCHAR(100)
);

CREATE TABLE dim_seniority (
    seniority_key INT IDENTITY(1,1) PRIMARY KEY,
    seniority VARCHAR(100)
);

CREATE TABLE dim_technology (
    technology_key INT IDENTITY(1,1) PRIMARY KEY,
    technology VARCHAR(100)
);

CREATE TABLE dim_date (
    date_key INT PRIMARY KEY,
    full_date DATE,
    year INT,
    month INT,
    day INT,
    quarter INT
);

CREATE TABLE fact_applications (
    application_id INT IDENTITY(1,1) PRIMARY KEY,
    candidate_key INT,
    date_key INT,
    country_key INT,
    seniority_key INT,
    technology_key INT,
    yoe INT,
    code_challenge_score INT,
    technical_interview_score INT,
    is_hired INT,

    FOREIGN KEY (candidate_key) REFERENCES dim_candidate(candidate_key),
    FOREIGN KEY (date_key) REFERENCES dim_date(date_key),
    FOREIGN KEY (country_key) REFERENCES dim_country(country_key),
    FOREIGN KEY (seniority_key) REFERENCES dim_seniority(seniority_key),
    FOREIGN KEY (technology_key) REFERENCES dim_technology(technology_key)
);