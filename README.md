# Avaliação de backend — Flaskr

Este fork contém uma aplicação de publicações baseada no tutorial Flaskr do
Flask 3.1.3, desenvolvida para uma avaliação prática de backend. O projeto
está em [`examples/tutorial`](examples/tutorial/).

## Funcionalidades

- Cadastro e autenticação, com foto de perfil opcional e senhas protegidas por hash.
- Criação, edição e exclusão de publicações, com imagens opcionais e acesso de edição restrito ao autor.
- Painel de cálculos de IRPF mensal e 13º proporcional, sem persistir os valores informados.
- Persistência com Flask-SQLAlchemy e SQLite, além de interface Bootstrap 5 inspirada no Material Design 3.

## Como executar

É necessário ter Python 3.10 ou superior e pip. Em Linux ou macOS:

```bash
git clone https://github.com/renszk26/flask.git
cd flask/examples/tutorial
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[test]'
python -m flask --app flaskr init-db
python -m flask --app flaskr run --debug
```

No Windows, ative o ambiente virtual com `.venv\Scripts\activate`. Acesse
<http://127.0.0.1:5000/> e use `Ctrl+C` para encerrar o servidor. Para executar
os testes, rode `python -m pytest` com o ambiente virtual ativado.

Consulte o [README da aplicação](examples/tutorial/README.rst) para detalhes
sobre configuração, acessibilidade, uploads e premissas dos cálculos.

---

## Projeto original: Flask

<div align="center"><img src="https://raw.githubusercontent.com/pallets/flask/refs/heads/stable/docs/_static/flask-name.svg" alt="" height="150"></div>

# Flask

Flask is a lightweight [WSGI] web application framework. It is designed
to make getting started quick and easy, with the ability to scale up to
complex applications. It began as a simple wrapper around [Werkzeug]
and [Jinja], and has become one of the most popular Python web
application frameworks.

Flask offers suggestions, but doesn't enforce any dependencies or
project layout. It is up to the developer to choose the tools and
libraries they want to use. There are many extensions provided by the
community that make adding new functionality easy.

[WSGI]: https://wsgi.readthedocs.io/
[Werkzeug]: https://werkzeug.palletsprojects.com/
[Jinja]: https://jinja.palletsprojects.com/

## A Simple Example

```python
# save this as app.py
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello, World!"
```

```
$ flask run
  * Running on http://127.0.0.1:5000/ (Press CTRL+C to quit)
```

## Donate

The Pallets organization develops and supports Flask and the libraries
it uses. In order to grow the community of contributors and users, and
allow the maintainers to devote more time to the projects, [please
donate today].

[please donate today]: https://palletsprojects.com/donate

## Contributing

See our [detailed contributing documentation][contrib] for many ways to
contribute, including reporting issues, requesting features, asking or answering
questions, and making PRs.

[contrib]: https://palletsprojects.com/contributing/
