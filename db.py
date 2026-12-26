import sqlite3

def create_table():
    conn = sqlite3.connect("bot.db")
    cursor = conn.cursor()
    cursor.execute(" CREATE TABLE IF NOT EXISTS coins (user_id INTEGER, symbol TEXT);")
    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_table()