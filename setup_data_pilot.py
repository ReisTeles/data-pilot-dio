from pathlib import Path

files = {
    "requirements.txt": """pandas>=2.2.0
numpy>=1.26.0
streamlit>=1.38.0
plotly>=5.24.0
requests>=2.32.0
python-dotenv>=1.0.0
""",
    ".gitignore": """.env
__pycache__/
*.pyc
data/sales_clean.csv
""",
    ".env.example": """OPENROUTER_API_KEY=sua_chave_aqui
OPENROUTER_MODEL=openrouter/free
""",
    "src/__init__.py": "",
    "src/data_prep.py": """from pathlib import Path
import pandas as pd

DATA_DIR = Path("data")
CLEAN_PATH = DATA_DIR / "sales_clean.csv"

def load_and_clean_sales(raw_path: str = "data/sales.csv") -> pd.DataFrame:
    df = pd.read_csv(raw_path)
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["status"] = df["status"].astype(str).str.strip().str.lower()
    df["category"] = df["category"].astype(str).str.strip()
    df["city"] = df["city"].astype(str).str.strip()
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(0)
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce").fillna(0.0)
    df = df.dropna(subset=["order_id", "order_date"])
    df = df.drop_duplicates(subset=["order_id"]).copy()
    df["revenue"] = df["quantity"] * df["unit_price"]
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN_PATH, sep=";", decimal=",", index=False)
    return pd.read_csv(CLEAN_PATH, sep=";", decimal=",", parse_dates=["order_date"])
""",
}

for rel_path, content in files.items():
    path = Path(rel_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

print("Estrutura criada com sucesso.")
