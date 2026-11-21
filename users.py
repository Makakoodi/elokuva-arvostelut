from werkzeug.security import check_password_hash, generate_password_hash

import db


def username_exists(username):
    sql = "SELECT id FROM users WHERE username = ?"
    return bool(db.query(sql, (username,)))


def create_user(username, password):
    password_hash = generate_password_hash(password)
    sql = "INSERT INTO users (username, password_hash) VALUES (?, ?)"
    db.execute(sql, (username, password_hash))


def check_login(username, password):
    sql = "SELECT id, password_hash FROM users WHERE username = ?"
    rows = db.query(sql, (username,))
    if rows and check_password_hash(rows[0]["password_hash"], password):
        return rows[0]["id"]
    return None
