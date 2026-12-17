
import sqlite3

DB_NAME = "atm_database.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS account (
            id INTEGER PRIMARY KEY,
            balance REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            type TEXT,
            amount REAL,
            balance REAL
        )
    """)

    cursor.execute("""
        INSERT OR IGNORE INTO account (id, balance)
        VALUES (1, 100000.00)
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    initialize_database()
    print("ATM Database Created Successfully!")
