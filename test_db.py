import sqlite3

from db import average_temperature, highest_temperature, count_above


def make_test_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("""
        CREATE TABLE readings (
            id INTEGER PRIMARY KEY,
            recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            temperature_c REAL NOT NULL,
            humidity_pct REAL,
            pressure_hpa REAL
        )
    """)
    return conn


def test_average_temperature():
    conn = make_test_db()
    conn.executemany(
        "INSERT INTO readings (temperature_c) VALUES (?)",
        [(24.0,), (26.0,), (28.0,)],
    )
    conn.commit()

    assert average_temperature(conn) == 26.0

def test_highest_temperature():
    conn = make_test_db()
    conn.executemany(
        "INSERT INTO readings (temperature_c) VALUES (?)",
        [(24.0,), (26.0,), (28.0,)],
    )
    conn.commit()

    assert highest_temperature(conn) == 28.0

def test_count_above():
    conn = make_test_db()
    conn.executemany(
        "INSERT INTO readings (temperature_c) VALUES (?)",
        [(24.0,), (26.0,), (28.0,), (30.0,)],
    )
    conn.commit()

    assert count_above(conn, 25.0) == 3
    assert count_above(conn, 28.0) == 1
    assert count_above(conn, 30.0) == 0
  

