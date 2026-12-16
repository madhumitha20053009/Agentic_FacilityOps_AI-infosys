
from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB_FILE = ROOT / "database" / "energy.db"

def save_energy_data(df):
    with sqlite3.connect(DB_FILE) as conn:
        df.to_sql("energy_usage", conn, if_exists="replace", index=False)

def get_energy_data():
    with sqlite3.connect(DB_FILE) as conn:
        return pd.read_sql_query("SELECT * FROM energy_usage", conn)
