python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install pandas pyarrow duckdb
pip freeze > requirements.txt

git init
git remote add origin https://github.com/<istifadəçi>/de-w1-2026201240.git
