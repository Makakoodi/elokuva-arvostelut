import sqlite3
from pathlib import Path

from flask import current_app, g


def get_connection():
    if "database" not in g:
        connection = sqlite3.connect(current_app.config["DATABASE"])
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        connection.create_function("casefold", 1, str.casefold)
        g.database = connection
    return g.database


def close_connection(_error):
    connection = g.pop("database", None)
    if connection is not None:
        connection.close()


def init_database():
    schema = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")
    get_connection().executescript(schema)


def query(sql, params=()):
    return get_connection().execute(sql, params).fetchall()


def execute(sql, params=()):
    connection = get_connection()
    with connection:
        cursor = connection.execute(sql, params)
    return cursor
