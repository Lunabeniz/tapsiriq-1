import pandas as pd, tracemalloc
from collections import defaultdict

CSV_FILE = "sales_2026201240.csv"
CHUNK = 100_000
totals = defaultdict(float)
bad = 0
fixed = 0

tracemalloc.start()
for chunk in pd.read_csv(CSV_FILE, chunksize=CHUNK):
    raw = chunk["amount"].astype(str)
    num = pd.to_numeric(raw.str.replace(",", ".", regex=False), errors="coerce")
    fixed += int(num.notna().sum())
    g = chunk.assign(amount=num).groupby(["category", "store"])["amount"].sum()
    for (cat, store), total in g.items():
        totals[(cat, store)] += total
_, peak = tracemalloc.get_traced_memory()

for (cat, store), total in sorted(totals.items()):
    print(cat, store, round(total, 2))
print(f"Peak memory: {peak / 1024 / 1024:.2f} MB")

import duckdb, tracemalloc

tracemalloc.start()
con = duckdb.connect()
res = con.sql("""
    SELECT category, store,
           ROUND(SUM(TRY_CAST(REPLACE(amount, ',', '.') AS DOUBLE)), 2) AS total
    FROM read_csv_auto('sales_2026201240.csv')
    GROUP BY category, store
    ORDER BY category, store
""").df()
_, peak = tracemalloc.get_traced_memory()
print(res)
print(f"Peak memory: {peak / 1024 / 1024:.2f} MB")
