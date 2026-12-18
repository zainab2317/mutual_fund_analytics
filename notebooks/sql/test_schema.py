import duckdb

con = duckdb.connect("mutual_fund.db")

with open("schema.sql", "r") as file:
    schema = file.read()

con.execute(schema)

tables = con.execute("SHOW TABLES").fetchall()

print("SQL Schema Validation: PASSED")
print("Total Tables:", len(tables))
print("Tables:", tables)

con.close()