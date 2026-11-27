Flaskr — avaliação de backend
=============================

Aplicação de publicações baseada no tutorial Flaskr do Flask 3.1.3, desenvolvida
para a avaliação prática de backend. Utiliza Flask-SQLAlchemy, SQLite e uma
interface responsiva com Bootstrap 5 e estilos inspirados no Material Design 3.

Funcionalidades
---------------

* Cadastro e autenticação de usuários, com senha armazenada como hash e foto
  de perfil opcional.
* Publicação, edição e exclusão de posts. Apenas o autor pode editar ou
  excluir sua publicação; posts podem conter uma imagem.
* Painel de cálculos em ``/painel`` para estimar o IRPF mensal e o 13º salário
  proporcional, sem salvar os valores informados.

Interface e acessibilidade
-------------------------

A interface mantém o grid e os componentes do Bootstrap 5 exigidos pela
atividade, com tokens de cor, formas e tipografia inspirados no Material 3.
O tema claro ou escuro acompanha a preferência do sistema operacional.

Entre os recursos implementados estão o link para pular ao conteúdo, indicadores
visíveis de foco, rótulos e instruções nos formulários, mensagens de erro e
respeito à preferência por movimento reduzido. Esses recursos não constituem
certificação WCAG: a validação completa com leitores de tela, teclado, zoom e
diferentes tamanhos de janela ainda é necessária.

Instalação e execução
---------------------

Requer Python 3.10 ou superior e pip. A partir de ``examples/tutorial``::

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -e '.[test]'
    python -m flask --app flaskr init-db
    python -m flask --app flaskr run --debug

No Windows, ative o ambiente com ``.venv\Scripts\activate``. Acesse
http://127.0.0.1:5000/; o painel está em http://127.0.0.1:5000/painel.
Para encerrar o servidor, pressione ``Ctrl+C``. Nas próximas execuções, ative
o ambiente virtual e execute novamente o comando ``python -m flask --app flaskr
run --debug``.

Para executar os testes, com o ambiente virtual ativado::

    python -m pytest

Banco e arquivos
----------------

O banco SQLite fica em ``instance/flaskr.sqlite``. ``init-db`` cria tabelas
ausentes, sem apagar dados. O esquema antigo do tutorial não é migrado
automaticamente: faça backup e use um banco novo ou migre os dados antes de
utilizar uma instalação existente. Imagens ficam em ``flaskr/static/uploads``;
o diretório é criado no primeiro upload e não é versionado. São aceitos JPEG,
PNG, GIF e WebP válidos, com até 5 MiB por requisição.

Configure ``SECRET_KEY`` no ambiente ou em ``instance/config.py`` com um valor
aleatório antes de qualquer uso fora do ambiente de desenvolvimento. Bootstrap
e Roboto são carregados de serviços externos e requerem conexão com a internet;
a fonte possui alternativas locais caso não seja carregada.

Premissas dos cálculos
----------------------

O IRPF estima o imposto mensal de 2026 a partir do salário bruto, com o
desconto simplificado de R$ 607,20 e a redução da tabela mensal. Não calcula
INSS nem considera outras deduções. Fonte: https://www.gov.br/receitafederal/pt-br/assuntos/meu-imposto-de-renda/tabelas/2026

O 13º é uma estimativa bruta (salário base × meses considerados / 12), para
meses inteiros de 0 a 12; não representa a rescisão completa. Os valores dos
formulários são processados em memória e não são gravados no banco.
