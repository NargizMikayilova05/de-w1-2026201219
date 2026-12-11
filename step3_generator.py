import csv, json, time, tracemalloc
from collections import defaultdict

PATH = "sales_2026201219.csv"

def read_rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            yield row

def main():
    totals = defaultdict(float)
    bad = 0
    bad_sum = 0.0
    tracemalloc.start()
    t0 = time.perf_counter()
    for _id, cat, store, amt, sold_at in read_rows(PATH):
        try:
            v = float(amt)
        except ValueError:
            bad += 1
            v = float(amt.replace(",", "."))
            bad_sum += v
        totals[(cat, store)] += v
    elapsed = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    result = {f"{c}|{s}": round(v, 2) for (c, s), v in sorted(totals.items())}
    with open("result_generator.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    total = sum(totals.values())
    print("Cevrilmeyen setir sayi:", bad)
    print("Cevrilmeyenlerin cemi:", round(bad_sum, 2))
    print("Umumi mebleg:", round(total, 2))
    print("Cevrilmeyenlerin payi (%):", round(bad_sum / total * 100, 3))
    print("Maks. yaddas (MB):", round(peak / 1024 / 1024, 2))
    print("Muddet (san):", round(elapsed, 2))

main()