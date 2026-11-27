from decimal import Decimal as D

import pytest

from flaskr.calculos import calcular_irpf, calcular_decimo_terceiro
from flaskr.models import db, Post, User
from sqlalchemy import func, select


@pytest.mark.parametrize(("salario", "esperado"), [
    ("0", "0.00"), ("5000", "0.00"), ("6000", "394.54"),
    ("7350", "945.54"), ("8000", "1124.29"),
])
def test_irpf(salario, esperado):
    assert calcular_irpf(D(salario)) == D(esperado)


def test_decimo():
    assert calcular_decimo_terceiro(D("3000"), 5) == D("1250.00")


def test_painel_nao_persiste(client, app):
    with app.app_context():
        before = (db.session.scalar(select(func.count(User.id))), db.session.scalar(select(func.count(Post.id))))
    assert b"394.54" in client.post("/painel", data={"tipo": "irpf", "salario": "6000"}).data
    assert b"1250.00" in client.post("/painel", data={"tipo": "decimo", "salario": "3000", "meses": "5"}).data
    for salario, meses in [("-1", "1"), ("NaN", "1"), ("1000", "13"), ("1000", "1.5")]:
        assert "Informe salário válido".encode() in client.post("/painel", data={"tipo": "decimo", "salario": salario, "meses": meses}).data
    with app.app_context():
        assert before == (db.session.scalar(select(func.count(User.id))), db.session.scalar(select(func.count(Post.id))))


def test_erro_preserva_valores_e_associa_mensagem(client):
    response = client.post("/painel", data={"tipo": "decimo", "salario": "3000", "meses": "13"})
    assert b'id="form-errors"' in response.data
    assert b'aria-describedby="meses-help form-errors"' in response.data
    assert b'value="3000"' in response.data
    assert b'value="13"' in response.data
