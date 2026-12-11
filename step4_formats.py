import csv
import time
import os
import pandas as pd

sid = "2026201219"
source = f"sales_{sid}.csv"
clean = f"sales_clean_{sid}.csv"

# CSV məlumatlarını düzəlt
with open(source, encoding="utf-8-sig", newline="") as f, \
     open(clean, "w", encoding="utf-8", newline="") as out:

    reader = csv.reader(f)
    writer = csv.writer(out)
    writer.writerow(["id", "category", "store", "amount", "sold_at"])
    next(reader)

    for row in reader:
        if len(row) == 6:
            row = row[:3] + [row[3] + "." + row[4]] + [row[5]]
        if len(row) == 5:
            writer.writerow(row)

df = pd.read_csv(clean)
print("Təmiz sətir sayı:", len(df))

# JSONL
start = time.time()
df.to_json(f"sales_{sid}.jsonl", orient="records", lines=True)
json_time = time.time() - start

# Parquet Snappy
start = time.time()
df.to_parquet(f"sales_{sid}_snappy.parquet", compression="snappy")
snappy_time = time.time() - start

# Parquet Zstd
start = time.time()
df.to_parquet(f"sales_{sid}_zstd.parquet", compression="zstd")
zstd_time = time.time() - start

# Oxuma müddətləri: 3 ölçmənin ortası
files = [
    f"sales_{sid}.jsonl",
    f"sales_{sid}_snappy.parquet",
    f"sales_{sid}_zstd.parquet"
]

for file in files:
    full_times = []
    amount_times = []

    for _ in range(3):
        start = time.time()
        if file.endswith(".jsonl"):
            pd.read_json(file, lines=True)
        else:
            pd.read_parquet(file)
        full_times.append(time.time() - start)

        start = time.time()
        if file.endswith(".jsonl"):
            pd.read_json(file, lines=True, columns=["amount"])
        else:
            pd.read_parquet(file, columns=["amount"])
        amount_times.append(time.time() - start)

    print("\nFayl:", file)
    print("Ölçü (MB):", round(os.path.getsize(file) / 1024**2, 2))
    print("Yazma (san):", round(
        {"sales_" + sid + ".jsonl": json_time,
         "sales_" + sid + "_snappy.parquet": snappy_time,
         "sales_" + sid + "_zstd.parquet": zstd_time}[file], 2))
    print("Tam oxuma ortası:", round(sum(full_times) / 3, 2))
    print("Amount oxuma ortası:", round(sum(amount_times) / 3, 2))