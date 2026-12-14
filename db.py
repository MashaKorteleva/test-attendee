"""
Database layer for Maria's Tacos (SQLite).

The database is one file, tacos.db, created the first time the app starts.
Open it in VS Code (click tacos.db) to see the tables and rows.
"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "tacos.db"


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def slugify(name: str) -> str:
    return name.lower().replace(" ", "-")


def init_db(restaurants: list[dict]) -> None:
    """Create tables if missing and load the restaurant list."""
    with get_conn() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS restaurants (
                id       INTEGER PRIMARY KEY,
                name     TEXT NOT NULL,
                city     TEXT NOT NULL,
                cuisine  TEXT NOT NULL,
                open_now INTEGER NOT NULL
            )
            """
        )
        for r in restaurants:
            conn.execute(
                "INSERT OR REPLACE INTO restaurants (id, name, city, cuisine, open_now) "
                "VALUES (?, ?, ?, ?, ?)",
                (r["id"], r["name"], r["city"], r["cuisine"], int(r["open_now"])),
            )
        # TODO (database step): create the ratings table here.


def find_restaurant(slug: str):
    """Look a restaurant up by its URL name, e.g. 'taco-bar'. Returns a row or None."""
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM restaurants").fetchall()
    for row in rows:
        if slugify(row["name"]) == slug.lower():
            return row
    return None


# TODO (database step): save_rating(restaurant_id, customer, stars) -> bool
# TODO (database step): get_stars(restaurant_id) -> list[int]
