import sqlite3
import pandas as pd
import os

DB_PATH      = "data/tiktok_shop.db"
QUERIES_DIR  = "queries"
OUTPUTS_DIR  = "outputs"

os.makedirs(OUTPUTS_DIR, exist_ok=True)

query_files = sorted([
    f for f in os.listdir(QUERIES_DIR) if f.endswith(".sql")
])

conn = sqlite3.connect(DB_PATH)

print("=" * 60)
print("  TikTok Shop SQL Portfolio — Query Results")
print("=" * 60)

for filename in query_files:
    path  = os.path.join(QUERIES_DIR, filename)
    name  = filename.replace(".sql", "").replace("_", " ").title()
    csv_out = os.path.join(OUTPUTS_DIR, filename.replace(".sql", ".csv"))

    with open(path, "r") as f:
        sql = f.read()

    # strip comment lines for execution
    lines = [l for l in sql.split("\n") if not l.strip().startswith("--")]
    clean_sql = "\n".join(lines).strip()

    try:
        df = pd.read_sql_query(clean_sql, conn)
        df.to_csv(csv_out, index=False)

        print(f"\n{'─'*60}")
        print(f"  {filename}")
        print(f"  {name}")
        print(f"{'─'*60}")
        print(df.to_string(index=False))
        print(f"\n  rows: {len(df)}  |  saved: {csv_out}")
    except Exception as e:
        print(f"\n  ERROR in {filename}: {e}")

conn.close()
print(f"\n{'='*60}")
print("  All queries complete. Results saved to outputs/")
print("=" * 60)
