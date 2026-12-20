import sqlite3

conn = sqlite3.connect("data/mutual_fund.db")
cursor = conn.cursor()

cursor.execute("""
SELECT name FROM sqlite_master
WHERE type='table'
ORDER BY name
""")

tables = cursor.fetchall()

for table in tables:
    name = table[0]
    print("\nTABLE:", name)

    cursor.execute(f"PRAGMA table_info('{name}')")
    columns = cursor.fetchall()

    for column in columns:
        print(column[1], "-", column[2])

conn.close()