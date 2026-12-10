import sqlite3


def get_user(user_id):
    conn = sqlite3.connect("app.db")
    query = "SELECT * FROM users WHERE id = " + user_id
    return conn.execute(query).fetchall()


PASSWORD = "admin123"
TOKEN = 'xyz789'

# small change

API_KEY = 'test123'

SECRET = 'abc'

SECRET = 'abc'
