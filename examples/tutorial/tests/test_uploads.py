import io
import os

from PIL import Image

from flaskr.models import db, Post, User
from sqlalchemy import select


def image():
    data = io.BytesIO()
    Image.new("RGB", (2, 2), "red").save(data, "PNG")
    data.seek(0)
    return data


def test_avatar(client, app):
    response = client.post("/auth/register", data={"username": "foto", "password": "senha", "avatar": (image(), "../../avatar.png")})
    assert response.status_code == 302
    with app.app_context():
        user = db.session.scalar(select(User).where(User.username == "foto"))
        assert os.path.isfile(os.path.join(app.config["UPLOAD_FOLDER"], user.avatar))
        avatar = user.avatar
    client.post("/auth/login", data={"username": "foto", "password": "senha"})
    assert avatar.encode() in client.get("/").data


def test_post_image_and_update(client, auth, app):
    auth.login()
    assert client.post("/create", data={"title": "foto", "body": "", "imagem_post": (image(), "img.png")}).status_code == 302
    with app.app_context():
        post = db.session.scalar(select(Post).where(Post.title == "foto"))
        post_id, filename = post.id, post.imagem_post
        assert os.path.isfile(os.path.join(app.config["UPLOAD_FOLDER"], filename))
    assert filename.encode() in client.get("/").data
    client.post(f"/{post_id}/update", data={"title": "alterado", "body": "texto"})
    with app.app_context():
        assert db.session.get(Post, post_id).imagem_post == filename
    client.post(f"/{post_id}/update", data={"title": "alterado", "body": "", "imagem_post": (image(), "outra.png")})
    with app.app_context():
        assert db.session.get(Post, post_id).imagem_post != filename


def test_invalid_image_and_size(client, auth, app):
    response = client.post("/auth/register", data={"username": "invalid", "password": "a", "avatar": (io.BytesIO(b"no image"), "a.png")})
    assert "imagem válida".encode() in response.data
    with app.app_context():
        assert db.session.scalar(select(User).where(User.username == "invalid")) is None
    auth.login()
    response = client.post("/1/update", data={"title": "novo", "body": "", "imagem_post": (io.BytesIO(b"x"), "a.svg")})
    assert "imagem JPG".encode() in response.data
    with app.app_context():
        assert db.session.get(Post, 1).title == "test title"
    assert client.post("/create", data=b"x" * (5 * 1024 * 1024 + 1), content_type="application/x-www-form-urlencoded").status_code == 413
