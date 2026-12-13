import db


def get_reviews(movie_id):
    sql = """
        SELECT reviews.user_id, users.username, reviews.rating, reviews.content,
               AVG(reviews.rating) OVER () AS average_rating
        FROM reviews JOIN users ON users.id = reviews.user_id
        WHERE reviews.movie_id = ?
        ORDER BY reviews.user_id
    """
    return db.query(sql, (movie_id,))


def save_review(movie_id, user_id, rating, content):
    sql = """
        INSERT INTO reviews (movie_id, user_id, rating, content)
        SELECT id, ?, ?, ? FROM movies WHERE id = ?
        ON CONFLICT (movie_id, user_id) DO UPDATE
        SET rating = excluded.rating, content = excluded.content
    """
    return db.execute(sql, (user_id, rating, content, movie_id)).rowcount


def remove_review(movie_id, user_id):
    sql = "DELETE FROM reviews WHERE movie_id = ? AND user_id = ?"
    return db.execute(sql, (movie_id, user_id)).rowcount


def get_reviews_by_user(user_id):
    sql = """
        SELECT reviews.movie_id, movies.title, movies.release_year,
               reviews.rating, reviews.content
        FROM reviews JOIN movies ON movies.id = reviews.movie_id
        WHERE reviews.user_id = ?
        ORDER BY reviews.rating DESC, casefold(movies.title), movies.id
    """
    return db.query(sql, (user_id,))
