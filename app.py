import os
import secrets
import sqlite3
from pathlib import Path

from flask import Flask, abort, flash, redirect, render_template, request, session, url_for

import db
import movies
import reviews
import users

MOVIES_PER_PAGE = 20

app = Flask(__name__)
app.config["DATABASE"] = Path(__file__).with_name("database.db")
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.teardown_appcontext(db.close_connection)


@app.cli.command("init-db")
def init_db_command():
    db.init_database()
    print("Tietokanta alustettu.")


@app.before_request
def protect_forms():
    if request.method == "POST":
        expected = session.get("csrf_token", "")
        submitted = request.form.get("csrf_token", "")
        if not expected or not secrets.compare_digest(expected.encode(), submitted.encode()):
            abort(403)
    elif request.endpoint != "static" and "csrf_token" not in session:
        session["csrf_token"] = secrets.token_hex(16)


def require_login():
    if "user_id" not in session:
        abort(403)


def find_movie_or_404(movie_id):
    movie = movies.get_movie(movie_id)
    if movie is None:
        abort(404)
    return movie


def require_owner(movie):
    if movie["user_id"] != session.get("user_id"):
        abort(403)


def read_movie_form(categories):
    selected = set(request.form.getlist("category"))
    extras = {
        "Lajityyppi": request.form.get("other_genre", "").strip(),
        "Valmistusmaa": request.form.get("other_country", "").strip(),
    }
    for option in categories:
        kind = option["kind"]
        if extras.get(kind, "").casefold() == option["name"].casefold():
            selected.add(str(option["id"]))
            extras[kind] = ""

    return {
        "categories": selected,
        "extras": extras,
        "title": request.form.get("title", "").strip(),
        "director": request.form.get("director", "").strip(),
        "release_year": request.form.get("release_year", "").strip(),
        "description": request.form.get("description", "").strip(),
    }


def validate_movie(form, categories):
    errors = []
    if not form["categories"].issubset({str(row["id"]) for row in categories}):
        errors.append("Valitse luokat lomakkeen vaihtoehdoista.")
    for kind, name in form["extras"].items():
        if len(name) > 60:
            errors.append(f"Muu {kind.lower()} saa olla enintään 60 merkkiä pitkä.")
    if not 1 <= len(form["title"]) <= 160:
        errors.append("Anna elokuvan nimi (1–160 merkkiä).")
    if not 1 <= len(form["director"]) <= 120:
        errors.append("Anna ohjaajan nimi (1–120 merkkiä).")
    year = form["release_year"]
    if len(year) != 4 or not year.isdecimal() or not 1800 <= int(year) <= 2100:
        errors.append("Anna julkaisuvuosi väliltä 1800–2100.")
    if not 1 <= len(form["description"]) <= 3000:
        errors.append("Anna kuvaus (1–3000 merkkiä).")
    return errors


def render_movie(movie, review_form=None):
    movie_reviews = reviews.get_reviews(movie["id"])
    own_review = next(
        (review for review in movie_reviews if review["user_id"] == session.get("user_id")),
        None,
    )
    average = movie_reviews[0]["average_rating"] if movie_reviews else None
    if review_form is None:
        review_form = own_review or {}
    return render_template(
        "movie.html", movie=movie, categories=movies.get_movie_categories(movie["id"]),
        reviews=movie_reviews, average=average,
        own_review=own_review, review_form=review_form,
    )


@app.get("/")
def index():
    keyword = request.args.get("q", "").strip()
    if len(keyword) > 120:
        flash("Hakusana saa olla enintään 120 merkkiä. Lyhennä hakua.", "error")
        return render_template("index.html", movies=[], keyword=keyword, invalid_query=True), 400
    page = request.args.get("page", default=1, type=int)
    if not 1 <= page <= 2**31:
        abort(404)
    offset = (page - 1) * MOVIES_PER_PAGE
    results = movies.find_movies(keyword, MOVIES_PER_PAGE + 1, offset)
    if page > 1 and not results:
        abort(404)
    return render_template(
        "index.html", movies=results[:MOVIES_PER_PAGE], keyword=keyword,
        page=page, has_next=len(results) > MOVIES_PER_PAGE,
    )


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("auth.html", registering=True, username="")

    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    confirmation = request.form.get("password_again", "")
    errors = []
    if not 3 <= len(username) <= 30 or any(char.isspace() for char in username):
        errors.append("Anna 3–30 merkin käyttäjätunnus ilman välilyöntejä.")
    elif users.username_exists(username):
        errors.append("Käyttäjätunnus on jo varattu.")
    if not 8 <= len(password) <= 128:
        errors.append("Salasanan pitää olla 8–128 merkkiä pitkä.")
    if password != confirmation:
        errors.append("Salasanat eivät täsmää.")

    if not errors:
        try:
            users.create_user(username, password)
        except sqlite3.IntegrityError:
            errors.append("Käyttäjätunnus on jo varattu.")

    if errors:
        for error in errors:
            flash(error, "error")
        return render_template("auth.html", registering=True, username=username), 400

    flash("Tunnus luotu. Voit nyt kirjautua sisään.")
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("auth.html", registering=False, username="")

    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    user_id = None
    if 3 <= len(username) <= 30 and 8 <= len(password) <= 128:
        user_id = users.check_login(username, password)

    if user_id is None:
        flash("Väärä käyttäjätunnus tai salasana.", "error")
        return render_template("auth.html", registering=False, username=username), 400

    session.clear()
    session["user_id"] = user_id
    session["username"] = username
    return redirect(url_for("index"))


@app.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


@app.get("/users/<int:user_id>")
def show_user(user_id):
    user = users.get_profile(user_id)
    if user is None:
        abort(404)
    return render_template(
        "profile.html", user=user, movies=movies.get_movies_by_user(user_id),
        reviews=reviews.get_reviews_by_user(user_id),
    )


@app.get("/movies/<int:movie_id>")
def show_movie(movie_id):
    return render_movie(find_movie_or_404(movie_id))


@app.post("/movies/<int:movie_id>/review")
def save_review(movie_id):
    require_login()
    movie = find_movie_or_404(movie_id)
    rating = request.form.get("rating", "")
    content = request.form.get("content", "").strip()
    errors = []
    if rating not in ("1", "2", "3", "4", "5"):
        errors.append("Valitse arvosana väliltä 1–5.")
    if not 1 <= len(content) <= 3000:
        errors.append("Anna arvostelu (1–3000 merkkiä).")
    if errors:
        for error in errors:
            flash(error, "error")
        return render_movie(movie, {"rating": rating, "content": content}), 400

    if not reviews.save_review(movie_id, session["user_id"], int(rating), content):
        abort(404)
    flash("Arvostelu tallennettu.")
    return redirect(url_for("show_movie", movie_id=movie_id))


@app.post("/movies/<int:movie_id>/review/delete")
def delete_review(movie_id):
    require_login()
    find_movie_or_404(movie_id)
    if not reviews.remove_review(movie_id, session["user_id"]):
        abort(404)
    flash("Arvostelu poistettu.")
    return redirect(url_for("show_movie", movie_id=movie_id))


@app.route("/movies/new", methods=["GET", "POST"])
def new_movie():
    require_login()
    categories = movies.get_categories()
    if request.method == "GET":
        return render_template(
            "movie_form.html", movie={}, editing=False,
            categories=categories, selected=(),
        )

    form = read_movie_form(categories)
    errors = validate_movie(form, categories)
    if errors:
        for error in errors:
            flash(error, "error")
        return render_template(
            "movie_form.html", movie=form, editing=False,
            categories=categories, selected=form["categories"],
        ), 400

    movie_id = movies.add_movie(session["user_id"], form)
    flash("Elokuvaesittely lisätty.")
    return redirect(url_for("show_movie", movie_id=movie_id))


@app.route("/movies/<int:movie_id>/edit", methods=["GET", "POST"])
def edit_movie(movie_id):
    movie = find_movie_or_404(movie_id)
    require_owner(movie)
    categories = movies.get_categories()
    if request.method == "GET":
        rows = movies.get_movie_categories(movie_id)
        selected = {str(row["id"]) for row in rows if row["id"] is not None}
        movie = dict(movie)
        movie["extras"] = {row["kind"]: row["name"] for row in rows if row["id"] is None}
        return render_template(
            "movie_form.html", movie=movie, editing=True,
            categories=categories, selected=selected,
        )

    form = read_movie_form(categories)
    errors = validate_movie(form, categories)
    if errors:
        for error in errors:
            flash(error, "error")
        form["id"] = movie_id
        return render_template(
            "movie_form.html", movie=form, editing=True,
            categories=categories, selected=form["categories"],
        ), 400

    updated = movies.update_movie(movie_id, session["user_id"], form)
    if not updated:
        abort(404)
    flash("Elokuvaesittely päivitetty.")
    return redirect(url_for("show_movie", movie_id=movie_id))


@app.route("/movies/<int:movie_id>/delete", methods=["GET", "POST"])
def delete_movie(movie_id):
    movie = find_movie_or_404(movie_id)
    require_owner(movie)
    if request.method == "GET":
        return render_template("delete_movie.html", movie=movie)

    if not movies.delete_movie(movie_id, session["user_id"]):
        abort(404)
    flash("Elokuvaesittely poistettu.")
    return redirect(url_for("index"))


@app.errorhandler(400)
@app.errorhandler(403)
@app.errorhandler(404)
def show_error(error):
    messages = {
        400: "Pyyntö sisältää virheellisiä tietoja.",
        403: "Sinulla ei ole oikeutta tähän toimintoon.",
        404: "Sivua ei löytynyt.",
    }
    return render_template("error.html", message=messages[error.code]), error.code
