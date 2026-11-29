import sqlite3
from pathlib import Path
from datetime import datetime
DB_PATH = Path("data/history.db")

def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS reports(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL, report TEXT NOT NULL, created_at TEXT NOT NULL
        )""")

def save_report(question, report):
    init_db()
    with sqlite3.connect(DB_PATH) as con:
        con.execute("INSERT INTO reports(question,report,created_at) VALUES(?,?,?)",
                    (question, report, datetime.now().isoformat(timespec="seconds")))

def get_reports():
    init_db()
    with sqlite3.connect(DB_PATH) as con:
        return con.execute("SELECT id,question,created_at FROM reports ORDER BY id DESC").fetchall()

def get_report(report_id):
    init_db()
    with sqlite3.connect(DB_PATH) as con:
        return con.execute("SELECT question,report FROM reports WHERE id=?", (report_id,)).fetchone()
