import pandas as pd
import duckdb
import time

sid = "2026201219"
file = f"sales_clean_{sid}.csv"

# Pandas
start = time.time()
df = pd.read_csv(file, dtype={"amount": str})
df["amount"] = pd.to_numeric(
    df["amount"].str.replace(",", ".", regex=False)
)
pandas_result = df.groupby(
    ["category", "store"]
)["amount"].sum()
pandas_time = time.time() - start

# DuckDB
start = time.time()
con = duckdb.connect()
duck_result = con.execute(f"""
    SELECT category, store,
    SUM(REPLACE(amount, ',', '.')::DOUBLE) AS total
    FROM read_csv('{file}', all_varchar=true, header=true)
    GROUP BY category, store
""").df()
duck_time = time.time() - start

print("Pandas müddəti:", round(pandas_time, 2))
print("DuckDB müddəti:", round(duck_time, 2))
print("Pandas nəticə sayı:", len(pandas_result))
print("DuckDB nəticə sayı:", len(duck_result))
print("Ümumi məbləğ:", round(df["amount"].sum(), 2))