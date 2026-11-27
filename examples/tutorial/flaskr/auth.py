import functools
import os

from flask import Blueprint, current_app, flash, g, redirect, render_template, request, session, url_for
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from werkzeug.security import check_password_hash, generate_password_hash

from .models import db, User
from .uploads import save_image

bp = Blueprint("auth", __name__, url_prefix="/auth")


def login_required(view):
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if g.user is None:
            return redirect(url_for("auth.login"))
        return view(**kwargs)
    return wrapped_view


@bp.before_app_request
def load_logged_in_user():
    user_id = session.get("user_id")
    g.user = db.session.get(User, user_id) if user_id is not None else None


@bp.route("/register", methods=("GET", "POST"))
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        error = None
        if not username:
            error = "Username is required."
        elif not password:
            error = "Password is required."
        elif len(username) > 150:
            error = "Nome de usuário muito longo."
        elif db.session.scalar(select(User).where(User.username == username)):
            error = f"User {username} is already registered."
        if error is None:
            avatar = None
            try:
                avatar = save_image(request.files.get("avatar"))
                db.session.add(User(username=username, password=generate_password_hash(password), avatar=avatar))
                db.session.commit()
                return redirect(url_for("auth.login"))
            except ValueError as exc:
                error = str(exc)
            except IntegrityError:
                db.session.rollback()
                if avatar:
                    os.remove(os.path.join(current_app.config["UPLOAD_FOLDER"], avatar))
                error = f"User {username} is already registered."
        flash(error)
    return render_template("auth/register.html")


@bp.route("/login", methods=("GET", "POST"))
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = db.session.scalar(select(User).where(User.username == username))
        error = None
        if user is None:
            error = "Incorrect username."
        elif not check_password_hash(user.password, password):
            error = "Incorrect password."
        if error is None:
            session.clear()
            session["user_id"] = user.id
            return redirect(url_for("index"))
        flash(error)
    return render_template("auth/login.html")


@bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))
