import sqlite3
from contextlib import closing
from datetime import datetime
import pandas as pd
from src.config import COLUMNS, DB_PATH

FIELDS = ["created", "name", "roll_no", *COLUMNS, "probability", "readiness"]


def connect():
    DB_PATH.parent.mkdir(exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.execute(f"CREATE TABLE IF NOT EXISTS assessments (id INTEGER PRIMARY KEY, {', '.join(FIELDS)})")
    return con


def save(record):
    record = {**record, "created": datetime.now().strftime("%Y-%m-%d %H:%M")}
    with closing(connect()) as con, con:
        con.execute(f"INSERT INTO assessments ({', '.join(FIELDS)}) VALUES ({', '.join('?' * len(FIELDS))})",
                    [record[f] for f in FIELDS])


def history():
    with closing(connect()) as con:
        return pd.read_sql("SELECT * FROM assessments ORDER BY id DESC", con)
