"""
Run:  python check.py
Tells you which parts of the rating feature work yet. The app must be running.
"""

import json
import random
import sqlite3
import sys
import urllib.error
import urllib.request
from pathlib import Path

BASE = "http://localhost:8000"
RESTAURANT = "taco-bar"


def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r:
            text = r.read().decode()
            return r.status, (json.loads(text) if text else None)
    except urllib.error.HTTPError as e:
        text = e.read().decode()
        try:
            return e.code, json.loads(text)
        except ValueError:
            return e.code, text


def step_service():
    import ratings
    assert ratings.is_valid_stars(5) and ratings.is_valid_stars(1)
    assert not ratings.is_valid_stars(0) and not ratings.is_valid_stars(6)
    assert ratings.average([]) is None
    assert ratings.average([5, 4, 4]) == 4.3


def step_database():
    db = Path(__file__).parent / "tacos.db"
    assert db.exists(), "tacos.db not found. Is the app running?"
    conn = sqlite3.connect(db)
    tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert "ratings" in tables, "no 'ratings' table in tacos.db yet"
    cols = {r[1] for r in conn.execute("PRAGMA table_info(ratings)")}
    assert {"restaurant_id", "customer", "stars"} <= cols, f"ratings columns are {sorted(cols)}"


def step_api():
    who = f"check-{random.randint(1000, 9999)}"
    status, body = call("POST", f"/restaurants/{RESTAURANT}/ratings", {"customer": who, "stars": 4})
    assert status == 201, f"POST returned {status}: {body}"
    status, _ = call("POST", f"/restaurants/{RESTAURANT}/ratings", {"customer": who, "stars": 5})
    assert status == 409, f"second rating by the same customer returned {status}, expected 409"
    status, _ = call("POST", f"/restaurants/{RESTAURANT}/ratings", {"customer": who + "x", "stars": 9})
    assert status == 422, f"stars=9 returned {status}, expected 422"
    status, _ = call("POST", "/restaurants/no-such-place/ratings", {"customer": who, "stars": 3})
    assert status == 404, f"unknown restaurant returned {status}, expected 404"
    status, body = call("GET", f"/restaurants/{RESTAURANT}/ratings")
    assert status == 200 and body["count"] >= 1 and 1 <= body["average"] <= 5, f"GET returned {status}: {body}"


def step_frontend():
    with urllib.request.urlopen(BASE + "/") as r:
        html = r.read().decode()
    assert 'id="ratingBox"' in html, "no element with id=\"ratingBox\" on the page yet"
    assert "/ratings" in html, "the page never calls the /ratings API"


STEPS = [("1 Service  (ratings.py)", step_service),
         ("2 Database (db.py)", step_database),
         ("3 API      (main.py)", step_api),
         ("4 Front end (static/index.html)", step_frontend)]

if __name__ == "__main__":
    failed = 0
    for name, fn in STEPS:
        try:
            fn()
            print(f"  PASS  {name}")
        except NotImplementedError:
            print(f"  TODO  {name}")
            failed += 1
        except Exception as e:  # noqa: BLE001
            print(f"  FAIL  {name}: {e}")
            failed += 1
    sys.exit(1 if failed else 0)
