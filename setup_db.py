import os
import sys
import sqlite3

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(os.path.abspath(sys.argv[0]))
    DATA_DIR = getattr(sys, "_MEIPASS", BASE_DIR)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR = BASE_DIR

DB_PATH = os.path.join(BASE_DIR, "vehicle_maintenance.db")
SQL_PATH = os.path.join(DATA_DIR, "vehicle_system.sql")

def setup_database():
    if os.path.exists(DB_PATH):
        return False

    with open(SQL_PATH, "r", encoding="utf-8") as f:
        sql_script = f.read()

    try:
        with open(DB_PATH, "xb"):
            pass
    except FileExistsError:
        return False

    try:
        conn = sqlite3.connect(DB_PATH)
        try:
            conn.executescript(sql_script)
        finally:
            conn.close()
    except Exception:
        os.remove(DB_PATH)
        raise

    return True

if __name__ == "__main__":
    if setup_database():
        print("Database created.")
    else:
        print("Database already exists. No changes made.")
