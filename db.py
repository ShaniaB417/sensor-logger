#db.py, written as small functions like average_temperature(), 
#highest_temperature() and count_above(threshold). 
#Each one opens the database, runs one query and returns the answer.

import sqlite3

def average_temperature(conn):
    cur = conn.cursor()
    cur.execute("SELECT AVG(temperature_c) FROM readings")
    return cur.fetchone()[0]

def highest_temperature(conn):
    cur = conn.cursor()
    cur.execute("SELECT MAX(temperature_c) FROM readings")
    return cur.fetchone()[0]

def count_above(conn, threshold):
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM readings WHERE temperature_c > ?", (threshold,))
    return cur.fetchone()[0]
