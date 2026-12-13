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

CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY,
    kind TEXT NOT NULL,
    name TEXT NOT NULL,
    UNIQUE(kind, name)
);

CREATE TABLE IF NOT EXISTS movie_categories (
    movie_id INTEGER NOT NULL REFERENCES movies(id) ON DELETE CASCADE,
    category_id INTEGER NOT NULL REFERENCES categories(id),
    PRIMARY KEY(movie_id, category_id)
);

INSERT OR IGNORE INTO categories(kind, name) VALUES
    ('Lajityyppi', 'Draama'), ('Lajityyppi', 'Komedia'), ('Lajityyppi', 'Kauhu'),
    ('Lajityyppi', 'Toiminta'), ('Lajityyppi', 'Animaatio'), ('Lajityyppi', 'Dokumentti'),
    ('Valmistusmaa', 'Suomi'), ('Valmistusmaa', 'Ruotsi'), ('Valmistusmaa', 'Yhdysvallat'),
    ('Valmistusmaa', 'Japani'), ('Valmistusmaa', 'Ranska'), ('Valmistusmaa', 'Iso-Britannia');

CREATE INDEX IF NOT EXISTS movies_by_user ON movies(user_id);

CREATE TABLE IF NOT EXISTS movie_extra_categories (
    movie_id INTEGER NOT NULL REFERENCES movies(id) ON DELETE CASCADE,
    kind TEXT NOT NULL CHECK (kind IN ('Lajityyppi', 'Valmistusmaa')),
    name TEXT NOT NULL CHECK (length(name) BETWEEN 1 AND 60),
    PRIMARY KEY (movie_id, kind)
);

CREATE INDEX IF NOT EXISTS reviews_by_user ON reviews(user_id);
