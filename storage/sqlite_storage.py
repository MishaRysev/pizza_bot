import sqlite3
from typing import Optional, Dict

DB_NAME = "orders.db"

def init_db() -> None:
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS user_orders (
                user_id INTEGER PRIMARY KEY,
                pizza TEXT,
                size TEXT,
                drink TEXT,
                step TEXT
            )
        """)

def get_order(user_id: int) -> Optional[Dict[str, Optional[str]]]:
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.execute("SELECT pizza, size, drink, step FROM user_orders WHERE user_id = ?", (user_id,))
        row = cur.fetchone()
        if row is None:
            return None
        return {"pizza": row[0], "size": row[1], "drink": row[2], "step": row[3]}

def save_order(user_id: int, pizza: Optional[str] = None, size: Optional[str] = None, drink: Optional[str] = None, step: Optional[str] = None) -> None:
    current = get_order(user_id) or {"pizza": None, "size": None, "drink": None, "step": None}
    if pizza is not None: current["pizza"] = pizza
    if size is not None: current["size"] = size
    if drink is not None: current["drink"] = drink
    if step is not None: current["step"] = step
    
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            INSERT INTO user_orders (user_id, pizza, size, drink, step)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                pizza=excluded.pizza, size=excluded.size, drink=excluded.drink, step=excluded.step
        """, (user_id, current["pizza"], current["size"], current["drink"], current["step"]))

def clear_order(user_id: int) -> None:
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("DELETE FROM user_orders WHERE user_id = ?", (user_id,))
