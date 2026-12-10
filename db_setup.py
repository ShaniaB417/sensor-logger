import sqlite3

conn = sqlite3.connect("readings.db")
cur = conn.cursor()

# 1. Several rows with all values
rows = [
    ("2024-06-01 12:00:00", 25.5, 60.0, 1013.25),
    ("2024-06-01 12:05:00", 26.0, 58.0, 1013.30),
    ("2024-06-01 12:10:00", 26.5, 55.0, 1013.35),
]
cur.executemany(
    "INSERT INTO readings (recorded_at, temperature_c, humidity_pct, pressure_hpa) VALUES (?, ?, ?, ?)",
    rows,
)

# 2. Temperature only (time fills in by default, other columns stay NULL)
cur.execute("INSERT INTO readings (temperature_c) VALUES (?)", (24.7,))

# 3. No temperature: this should fail
try:
    cur.execute("INSERT INTO readings (humidity_pct) VALUES (?)", (55.0,))
except sqlite3.IntegrityError as e:
    print("Error:", e)

conn.commit()

cur.execute("SELECT * FROM readings")
for row in cur.fetchall():
    print(row)

conn.close()
