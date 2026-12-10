# Practice SQLLite db 

import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("CREATE TABLE readings (id INTEGER PRIMARY KEY, value REAL)")

for v in [512, 498, 530, 610]:
    cur.execute("INSERT INTO readings (value) VALUES (?)", (v,))
conn.commit()

cur.execute("SELECT * FROM readings")
cur.execute("select * from readings where value > 500")
print(cur.fetchall())

cur.execute("SELECT COUNT(*) FROM readings")
cur.execute("SELECT COUNT(*) FROM readings WHERE value > 600")
cur.execute("SELECT AVG(value) FROM readings")
cur.execute("SELECT MAX(value) FROM readings")
print(cur.fetchall()) 
