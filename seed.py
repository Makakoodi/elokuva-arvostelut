"""Create a separate sample database for testing movie lists and user profiles."""

import argparse
import sqlite3
from pathlib import Path


def seed(path, count):
    """Populate a new file, refusing to overwrite an existing database."""
    with path.open("xb"):
        pass
    connection = sqlite3.connect(path)
    try:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript(Path(__file__).with_name("schema.sql").read_text(encoding="utf-8"))
        connection.executemany(
            "INSERT INTO users (username, password_hash) VALUES (?, '')",
            [(f"sample-{number}",) for number in range(1, 1001)],
        )
        connection.executemany(
            """INSERT INTO movies (user_id, title, director, release_year, description)
               VALUES (?, ?, 'Testiohjaaja', 2025, 'Testiaineisto')""",
            ((number % 1000 + 1, f"Testielokuva {number + 1}") for number in range(count)),
        )
        connection.commit()
    finally:
        connection.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("--movies", type=int, default=45)
    args = parser.parse_args()
    if args.movies < 1:
        parser.error("--movies must be positive")
    seed(args.database, args.movies)
