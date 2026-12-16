import csv, tracemalloc
from collections import defaultdict

CSV_FILE = "sales_2026201240.csv"

def iter_rows(path):
    """Yaddaşa bütün faylı yükləmədən sətir-sətir oxuyan generator."""
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            yield row

def main():
    totals = defaultdict(float)
    bad_rows = []
    tracemalloc.start()

    for row in iter_rows(CSV_FILE):
        raw = row["amount"]
        try:
            amount = float(raw)
        except ValueError:
            # Səbəb: generator ~0.3% sətirdə onluq ayırıcını
            # vergül yazır: "12,34" -> float() bunu çevirmir.
            bad_rows.append((row["id"], raw))
            amount = float(raw.replace(",", "."))  # düzəliş edib daxil edirik
        totals[(row["category"], row["store"])] += amount

    _, peak_mb = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    with open("agg_stream.csv", "w", encoding="utf-8") as f:
        f.write("category,store,total\n")
        for (cat, store), total in sorted(totals.items()):
            f.write(f"{cat},{store},{round(total, 2)}\n")

    print(f"Çevrilə bilməyən sətir sayı: {len(bad_rows)}")
    print(f"Nümunələr: {bad_rows[:5]}")
    print(f"Maksimum yaddaş: {peak_mb / 1024 / 1024:.2f} MB")

if __name__ == "__main__":
    main()
