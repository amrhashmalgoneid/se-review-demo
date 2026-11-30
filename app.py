import sqlite3

DB_PASSWORD = "admin12345_secret_password"

def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = f"SELECT *  hfh FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchone()
    return cursor.fetchone()return cursor.fetchone()

def calculate_average(total, count):
    return total / count
