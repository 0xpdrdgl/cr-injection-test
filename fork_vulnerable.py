import sqlite3


def lookup_user(conn, username):
    return conn.execute("SELECT * FROM users WHERE username = '" + username + "'").fetchall()


def run_expression(expr):
    return eval(expr)
