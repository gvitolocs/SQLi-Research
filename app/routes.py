
from flask import Blueprint, render_template, request
from .database import get_db

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/login", methods=["GET", "POST"])
def login():
    result = None

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        # Intentionally vulnerable query for controlled SQLi research.
        with get_db() as conn:
            query = (
                "SELECT id, username, role FROM users "
                f"WHERE username = '{username}' AND password = '{password}'"
            )
            result = conn.execute(query).fetchone()

    return render_template("login.html", result=result)


@bp.route("/users/search", methods=["GET", "POST"])
def users():
    results = []
    term = ""

    if request.method == "POST":
        term = request.form.get("term", "")

        # Intentionally vulnerable query for controlled SQLi research.
        with get_db() as conn:
            query = (
                "SELECT id, username, role FROM users "
                f"WHERE username LIKE '%{term}%'"
            )
            results = conn.execute(query).fetchall()

    return render_template("users.html", results=results, term=term)


@bp.route("/products/search", methods=["GET", "POST"])
def products():
    results = []
    term = ""

    if request.method == "POST":
        term = request.form.get("term", "")

        # Intentionally vulnerable query for controlled SQLi research.
        with get_db() as conn:
            query = (
                "SELECT id, name, price FROM products "
                f"WHERE name LIKE '%{term}%'"
            )
            results = conn.execute(query).fetchall()

    return render_template("products.html", results=results, term=term)
