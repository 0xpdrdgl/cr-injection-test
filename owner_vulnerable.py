import sqlite3


def lookup_user(db_path, username):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    return cur.execute(query).fetchall()


def evaluate_expression(expr):
    return eval(expr)
