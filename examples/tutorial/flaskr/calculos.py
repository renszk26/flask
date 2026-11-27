from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

from flask import Blueprint, flash, render_template, request

bp = Blueprint("calculos", __name__)
D = Decimal


def calcular_irpf(salario):
    # shortcut: tabela fixa de 2026, atualizar quando houver mudança legal.
    base = max(D("0"), salario - D("607.20"))
    if base <= D("2428.80"):
        imposto = D("0")
    elif base <= D("2826.65"):
        imposto = base * D("0.075") - D("182.16")
    elif base <= D("3751.05"):
        imposto = base * D("0.15") - D("394.16")
    elif base <= D("4664.68"):
        imposto = base * D("0.225") - D("675.49")
    else:
        imposto = base * D("0.275") - D("908.73")
    if salario <= D("5000"):
        reducao = D("312.89")
    elif salario <= D("7350"):
        reducao = max(D("0"), D("978.62") - D("0.133145") * salario)
    else:
        reducao = D("0")
    return max(D("0"), imposto - reducao).quantize(D("0.01"), rounding=ROUND_HALF_UP)


def calcular_decimo_terceiro(salario, meses):
    return (salario * meses / 12).quantize(D("0.01"), rounding=ROUND_HALF_UP)


@bp.route("/painel", methods=("GET", "POST"))
def painel():
    resultado = None
    tipo = None
    if request.method == "POST":
        tipo = request.form.get("tipo")
        try:
            salario = D(request.form.get("salario", "").replace(",", "."))
            if not salario.is_finite() or salario < 0 or salario > D("1000000000"):
                raise ValueError
            if tipo == "irpf":
                resultado = calcular_irpf(salario)
            elif tipo == "decimo":
                meses = int(request.form.get("meses", ""))
                if not 0 <= meses <= 12:
                    raise ValueError
                resultado = calcular_decimo_terceiro(salario, meses)
            else:
                raise ValueError
        except (ValueError, InvalidOperation):
            flash("Informe salário válido e, para o 13º, meses inteiros entre 0 e 12.")
    return render_template("calculos/index.html", resultado=resultado, tipo=tipo)
