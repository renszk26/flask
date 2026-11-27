from sqlalchemy import inspect

from flaskr.models import db, Post


def test_models_and_relationship(app):
    with app.app_context():
        assert {"user", "post"}.issubset(inspect(db.engine).get_table_names())
        assert db.session.get(Post, 1).author.username == "test"


def test_init_db_does_not_delete_data(app, runner):
    result = runner.invoke(args=["init-db"])
    assert result.exit_code == 0
    assert "Initialized" in result.output
    with app.app_context():
        assert db.session.get(Post, 1) is not None
