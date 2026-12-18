CREATE TABLE IF NOT EXISTS dim_fund_house (
    fund_house_id INTEGER PRIMARY KEY,
    fund_house VARCHAR(150) UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_fund (
    AMFI_code VARCHAR(20) PRIMARY KEY,
    scheme_name VARCHAR(250),
    category VARCHAR(100),
    sub_category VARCHAR(100),
    plan VARCHAR(50),
    fund_house_id INTEGER,
    risk_category VARCHAR(50),
    FOREIGN KEY (fund_house_id)
        REFERENCES dim_fund_house(fund_house_id)
);

CREATE TABLE IF NOT EXISTS dim_date (
    date_id INTEGER PRIMARY KEY,
    date DATE,
    year INTEGER,
    month INTEGER
);

CREATE TABLE IF NOT EXISTS fact_nav (
    AMFI_code VARCHAR(20),
    date_id INTEGER,
    nav DECIMAL(15,4),
    FOREIGN KEY (AMFI_code) REFERENCES dim_fund(AMFI_code),
    FOREIGN KEY (date_id) REFERENCES dim_date(date_id)
);

CREATE TABLE IF NOT EXISTS fact_aum (
    fund_house_id INTEGER,
    date_id INTEGER,
    aum_lakh_crore DECIMAL(15,4),
    aum_crore DECIMAL(15,4),
    num_schemes INTEGER,
    FOREIGN KEY (fund_house_id)
        REFERENCES dim_fund_house(fund_house_id),
    FOREIGN KEY (date_id) REFERENCES dim_date(date_id)
);