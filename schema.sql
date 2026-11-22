CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id),
    title TEXT NOT NULL,
    director TEXT NOT NULL,
    release_year INTEGER NOT NULL CHECK (release_year BETWEEN 1800 AND 2100),
    description TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS reviews (
    movie_id INTEGER NOT NULL REFERENCES movies(id) ON DELETE CASCADE,
    user_id INTEGER NOT NULL REFERENCES users(id),
    rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
    content TEXT NOT NULL CHECK (length(content) BETWEEN 1 AND 3000),
    PRIMARY KEY (movie_id, user_id)
);
