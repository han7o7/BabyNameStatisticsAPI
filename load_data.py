import sqlite3
import pandas as pd
import os

conn = sqlite3.connect("babynames.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS names (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    sex TEXT,
    count INTEGER,
    year INTEGER
)
""")

for year in range(1880, 2025):
    file = os.path.join("data", f"yob{year}.txt")

    if os.path.exists(file):
        print(f"Loading year {year}...")
        df = pd.read_csv(file, names=["name", "sex", "count"])

        for _, row in df.iterrows():
            cursor.execute(
                "INSERT INTO names(name, sex, count, year) VALUES (?, ?, ?, ?)",
                (row["name"], row["sex"], int(row["count"]), year)
            )

conn.commit()
conn.close()

print("Database loaded successfully.")