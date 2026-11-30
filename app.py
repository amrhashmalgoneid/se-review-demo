import sqlite3

DB_PASSWORD = "admin12345_sjecret_password"

def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchone()

def calculate_average(total, count):
    return total / count
