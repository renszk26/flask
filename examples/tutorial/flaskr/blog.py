from flask import Blueprint, flash, g, redirect, render_template, request, url_for
from sqlalchemy import select
from werkzeug.exceptions import abort

from .auth import login_required
from .models import db, Post
from .uploads import save_image

bp = Blueprint("blog", __name__)


@bp.route("/")
def index():
    posts = db.session.scalars(select(Post).order_by(Post.created.desc())).all()
    return render_template("blog/index.html", posts=posts)


def get_post(id, check_author=True):
    post = db.session.get(Post, id)
    if post is None:
        abort(404)
    if check_author and (g.user is None or post.author_id != g.user.id):
        abort(403)
    return post


@bp.route("/create", methods=("GET", "POST"))
@login_required
def create():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        body = request.form.get("body", "")
        if not title:
            flash("Title is required.")
        elif len(title) > 255:
            flash("Título muito longo.")
        else:
            try:
                image = save_image(request.files.get("imagem_post"))
            except ValueError as exc:
                flash(str(exc))
            else:
                db.session.add(Post(title=title, body=body, author_id=g.user.id, imagem_post=image))
                db.session.commit()
                return redirect(url_for("blog.index"))
    return render_template("blog/create.html")


@bp.route("/<int:id>/update", methods=("GET", "POST"))
@login_required
def update(id):
    post = get_post(id)
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if not title:
            flash("Title is required.")
        elif len(title) > 255:
            flash("Título muito longo.")
        else:
            try:
                image = save_image(request.files.get("imagem_post"))
            except ValueError as exc:
                flash(str(exc))
            else:
                post.title = title
                post.body = request.form.get("body", "")
                if image:
                    post.imagem_post = image
                db.session.commit()
                return redirect(url_for("blog.index"))
    return render_template("blog/update.html", post=post)


@bp.route("/<int:id>/delete", methods=("POST",))
@login_required
def delete(id):
    db.session.delete(get_post(id))
    db.session.commit()
    return redirect(url_for("blog.index"))
