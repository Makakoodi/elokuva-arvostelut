import db


def find_movies(keyword, limit, offset):
    sql = """
        WITH page AS (
            SELECT id, title, director, release_year FROM movies
            WHERE INSTR(casefold(title), ?) > 0
               OR INSTR(casefold(director), ?) > 0
               OR INSTR(casefold(description), ?) > 0
               OR EXISTS (
                   SELECT 1 FROM movie_categories mc JOIN categories c ON c.id = mc.category_id
                   WHERE mc.movie_id = movies.id AND INSTR(casefold(c.name), ?) > 0
               )
               OR EXISTS (
                   SELECT 1 FROM movie_extra_categories ec
                   WHERE ec.movie_id = movies.id AND INSTR(casefold(ec.name), ?) > 0
               )
            ORDER BY id DESC LIMIT ? OFFSET ?
        )
        SELECT page.id, page.title, page.director, page.release_year,
               COUNT(reviews.rating) AS review_count, AVG(reviews.rating) AS average_rating
        FROM page LEFT JOIN reviews ON reviews.movie_id = page.id
        GROUP BY page.id ORDER BY page.id DESC
    """
    term = keyword.casefold()
    return db.query(sql, (term, term, term, term, term, limit, offset))


def get_movie(movie_id):
    sql = """
        SELECT movies.id, movies.title, movies.director, movies.release_year,
               movies.description, movies.user_id, users.username
        FROM movies JOIN users ON users.id = movies.user_id
        WHERE movies.id = ?
    """
    rows = db.query(sql, (movie_id,))
    return rows[0] if rows else None


def add_movie(user_id, form):
    sql = """
        INSERT INTO movies (user_id, title, director, release_year, description)
        VALUES (?, ?, ?, ?, ?)
    """
    with db.get_connection() as connection:
        params = (user_id, form["title"], form["director"],
                  int(form["release_year"]), form["description"])
        movie_id = connection.execute(sql, params).lastrowid
        insert_categories(connection, movie_id, form)
    return movie_id


def update_movie(movie_id, user_id, form):
    sql = """
        UPDATE movies SET title = ?, director = ?, release_year = ?, description = ?
        WHERE id = ? AND user_id = ?
    """
    params = (form["title"], form["director"], int(form["release_year"]),
              form["description"], movie_id, user_id)
    with db.get_connection() as connection:
        updated = connection.execute(sql, params).rowcount
        if updated:
            connection.execute("DELETE FROM movie_categories WHERE movie_id = ?", (movie_id,))
            connection.execute("DELETE FROM movie_extra_categories WHERE movie_id = ?", (movie_id,))
            insert_categories(connection, movie_id, form)
    return updated


def delete_movie(movie_id, user_id):
    sql = "DELETE FROM movies WHERE id = ? AND user_id = ?"
    return db.execute(sql, (movie_id, user_id)).rowcount


def get_movies_by_user(user_id):
    sql = """
        SELECT id, title, release_year
        FROM movies
        WHERE user_id = ?
        ORDER BY id DESC
    """
    return db.query(sql, (user_id,))


def insert_categories(connection, movie_id, form):
    connection.executemany(
        "INSERT INTO movie_categories(movie_id, category_id) VALUES (?, ?)",
        [(movie_id, category_id) for category_id in form["categories"]],
    )
    connection.executemany(
        "INSERT INTO movie_extra_categories(movie_id, kind, name) VALUES (?, ?, ?)",
        [(movie_id, kind, name) for kind, name in form["extras"].items() if name],
    )


def get_categories():
    return db.query("SELECT id, kind, name FROM categories ORDER BY kind, name")


def get_movie_categories(movie_id):
    sql = """
        SELECT c.id, c.kind, c.name FROM categories c
        JOIN movie_categories mc ON mc.category_id = c.id
        WHERE mc.movie_id = ?
        UNION ALL
        SELECT NULL, kind, name FROM movie_extra_categories WHERE movie_id = ?
        ORDER BY kind, name
    """
    return db.query(sql, (movie_id, movie_id))
