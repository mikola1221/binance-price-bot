import sqlite3

def create_table():
    conn = sqlite3.connect("bot.db")
    cursor = conn.cursor()
    cursor.execute(" CREATE TABLE IF NOT EXISTS coins (user_id INTEGER, symbol TEXT, UNIQUE(user_id, symbol));")
    conn.commit()
    conn.close()


def add_coin(user_id: int, symbol: str) -> None:
    conn = sqlite3.connect("bot.db")
    cursor = conn.cursor()
    cursor.execute("INSERT OR IGNORE INTO coins (user_id, symbol) VALUES (?,?)", (user_id, symbol))
    conn.commit()
    conn.close()


def get_coins(user_id: int) -> list:
    conn = sqlite3.connect("bot.db")
    cursor = conn.cursor()
    cursor.execute("SELECT symbol FROM coins WHERE user_id = ?", (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return rows


def delete_coin(user_id: int, symbol: str) -> None:
    conn = sqlite3.connect("bot.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM coins WHERE user_id = ? AND symbol = ?", (user_id, symbol))
    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_table()

    delete_coin(111, "btc")
    add_coin(111, "btc")
    add_coin(111, "eth")
    add_coin(222, "sol")
    print(get_coins(111))
    delete_coin(111, "btc")
    print(get_coins(111))
    print(get_coins(222))