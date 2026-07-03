

from pathlib import Path
import pandas as pd
import sqlite3


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

DATASET = DATA_DIR / "Cleaned_Dataset.xlsx"
DATABASE = DATA_DIR / "data_analytics.db"



print("=" * 60)
print("Loading Dataset...")
print("=" * 60)

df = pd.read_excel(DATASET)



conn = sqlite3.connect(DATABASE)

df.to_sql("orders", conn, if_exists="replace", index=False)

print("Database Created Successfully!")


print("\n" + "=" * 60)
print("1. TOTAL RECORDS")
print("=" * 60)

query = "SELECT COUNT(*) AS Total_Records FROM orders"

print(pd.read_sql(query, conn))



print("\n" + "=" * 60)
print("2. FIRST 10 RECORDS")
print("=" * 60)

query = "SELECT * FROM orders LIMIT 10"

print(pd.read_sql(query, conn))


numeric_cols = df.select_dtypes(include="number").columns

for col in numeric_cols:

    print("\n" + "=" * 60)
    print(f"STATISTICS : {col}")
    print("=" * 60)

    print(pd.read_sql(
        f"""
        SELECT
            COUNT([{col}]) AS Count,
            AVG([{col}]) AS Average,
            SUM([{col}]) AS Total,
            MIN([{col}]) AS Minimum,
            MAX([{col}]) AS Maximum
        FROM orders
        """,
        conn
    ))


cat_cols = df.select_dtypes(include="object").columns

for col in cat_cols:

    print("\n" + "=" * 60)
    print(f"TOP 5 VALUES : {col}")
    print("=" * 60)

    query = f"""
    SELECT [{col}],
           COUNT(*) AS Total
    FROM orders
    GROUP BY [{col}]
    ORDER BY Total DESC
    LIMIT 5
    """

    print(pd.read_sql(query, conn))


print("\n" + "=" * 60)
print("ROWS WITH NULL VALUES")
print("=" * 60)

for col in df.columns:

    query = f"""
    SELECT COUNT(*) AS Missing
    FROM orders
    WHERE [{col}] IS NULL
    """

    result = pd.read_sql(query, conn)

    print(f"{col}: {result.iloc[0]['Missing']}")


if len(numeric_cols) > 0:

    col = numeric_cols[0]

    print("\n" + "=" * 60)
    print(f"HIGHEST VALUES OF {col}")
    print("=" * 60)

    query = f"""
    SELECT *
    FROM orders
    ORDER BY [{col}] DESC
    LIMIT 10
    """

    print(pd.read_sql(query, conn))

conn.close()

print("\n" + "=" * 60)
print("PROJECT 3 COMPLETED SUCCESSFULLY")
print("=" * 60)