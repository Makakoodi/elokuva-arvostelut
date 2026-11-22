import db


def find_movies(keyword):
    sql = """
        SELECT id, title, director, release_year
        FROM movies
        WHERE INSTR(casefold(title), ?) > 0
           OR INSTR(casefold(director), ?) > 0
           OR INSTR(casefold(description), ?) > 0
        ORDER BY id DESC
    """
    term = keyword.casefold()
    return db.query(sql, (term, term, term))


def get_movie(movie_id):
    sql = """
        SELECT movies.id, movies.title, movies.director, movies.release_year,
               movies.description, movies.user_id, users.username
        FROM movies JOIN users ON users.id = movies.user_id
        WHERE movies.id = ?
    """
    rows = db.query(sql, (movie_id,))
    return rows[0] if rows else None


def add_movie(user_id, title, director, release_year, description):
    sql = """
        INSERT INTO movies (user_id, title, director, release_year, description)
        VALUES (?, ?, ?, ?, ?)
    """
    return db.execute(sql, (user_id, title, director, release_year, description)).lastrowid


def update_movie(movie_id, user_id, title, director, release_year, description):
    sql = """
        UPDATE movies SET title = ?, director = ?, release_year = ?, description = ?
        WHERE id = ? AND user_id = ?
    """
    params = (title, director, release_year, description, movie_id, user_id)
    return db.execute(sql, params).rowcount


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
