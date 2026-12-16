import json, time, statistics
import pandas as pd
import pyarrow.parquet as pq

SRC = "sales_2026201240.csv"

# Vergüllü onluqları normallaşdır (Addım 3-dəki qərarla eyni olmalıdır)
df = pd.read_csv(SRC)
df["amount"] = pd.to_numeric(
    df["amount"].astype(str).str.replace(",", ".", regex=False),
    errors="raise",
)

# 1) JSON Lines
t0 = time.perf_counter()
with open(SRC.replace(".csv", ".jsonl"), "w", encoding="utf-8") as f:
    for rec in df.to_dict(orient="records"):
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
print(f"JSONL yazma: {time.perf_counter() - t0:.2f}s")

# 2) Parquet snappy
df.to_parquet(SRC.replace(".csv", "_snappy.parquet"), compression="snappy")

# 3) Parquet zstd
df.to_parquet(SRC.replace(".csv", "_zstd.parquet"), compression="zstd")

import time, statistics
import pandas as pd
import pyarrow.parquet as pq

FILES = {
    "CSV":         "sales_2026201240.csv",
    "JSONL":       "sales_2026201240.jsonl",
    "Parquet snappy": "sales_2026201240_snappy.parquet",
    "Parquet zstd":   "sales_2026201240_zstd.parquet",
}

def median_time(fn, n=3):
    ts = []
    for _ in range(n):
        t0 = time.perf_counter()
        fn()
        ts.append(time.perf_counter() - t0)
    return statistics.mean(ts)

for name, path in FILES.items():
    if path.endswith(".jsonl"):
        full = lambda: pd.read_json(path, lines=True)
        col = lambda: pd.read_json(path, lines=True)["amount"]
    elif path.endswith(".parquet"):
        full = lambda: pq.read_table(path)
        col = lambda: pq.read_table(path, columns=["amount"])
    else:
        full = lambda: pd.read_csv(path)
        col = lambda: pd.read_csv(path)["amount"]
    print(f"{name}: tam oxunma={median_time(full):.3f}s "
          f"yalnız amount={median_time(col):.3f}s")
