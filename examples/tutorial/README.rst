Flaskr — avaliação de backend
=============================

Aplicação baseada no tutorial Flaskr do Flask 3.1.3, com Flask-SQLAlchemy,
Bootstrap 5, uploads de imagens e painel de cálculos financeiros.

Instalação e execução
---------------------

Requer Python 3.10 ou superior. A partir deste diretório::

    python -m venv .venv
    source .venv/bin/activate
    pip install -e '.[test]'
    flask --app flaskr init-db
    flask --app flaskr run --debug

No Windows, ative o ambiente com ``.venv\Scripts\activate``. Acesse
http://127.0.0.1:5000/; o painel está em http://127.0.0.1:5000/painel.
Para executar os testes: ``pytest``.

O banco SQLite fica em ``instance/flaskr.sqlite``. ``init-db`` cria tabelas
ausentes, sem apagar dados. O esquema antigo do tutorial não é migrado
automaticamente: faça backup e use um banco novo ou migre os dados antes de
utilizar uma instalação existente. Imagens ficam em ``flaskr/static/uploads``;
o diretório é criado no primeiro upload e não é versionado. São aceitos JPEG,
PNG, GIF e WebP válidos, com até 5 MiB por requisição.

Configure ``SECRET_KEY`` no ambiente ou em ``instance/config.py`` com um valor
aleatório antes de qualquer uso fora do ambiente de desenvolvimento. O
Bootstrap é carregado por CDN e requer conexão com a internet.

Premissas dos cálculos
----------------------

O IRPF estima o imposto mensal de 2026 a partir do salário bruto, com o
desconto simplificado de R$ 607,20 e a redução da tabela mensal. Não calcula
INSS nem considera outras deduções. Fonte: https://www.gov.br/receitafederal/pt-br/assuntos/meu-imposto-de-renda/tabelas/2026

O 13º é uma estimativa bruta (salário base × meses considerados / 12), para
meses inteiros de 0 a 12; não representa a rescisão completa. Os valores dos
formulários são processados em memória e não são gravados no banco.
