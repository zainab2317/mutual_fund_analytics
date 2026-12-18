import duckdb
import os

con = duckdb.connect("mutual_fund.db")

folder = "../../data/raw/"

for file in os.listdir(folder):
    if file.endswith(".csv"):
        table_name = os.path.splitext(file)[0]
        table_name = table_name.replace("-", "_")

        path = os.path.join(folder, file).replace("\\", "/")

        con.execute(f"""
            CREATE OR REPLACE TABLE "{table_name}" AS
            SELECT * FROM read_csv_auto('{path}')
        """)

        count = con.execute(
            f'SELECT COUNT(*) FROM "{table_name}"'
        ).fetchone()[0]

        print(table_name, ":", count, "rows loaded")

print("\nAll CSV files loaded successfully!")

print("\nTotal tables:", len(con.execute("SHOW TABLES").fetchall()))

con.close()