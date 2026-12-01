
from flask import Flask, render_template, request, redirect, flash, session
from datetime import datetime

from produto import Produto
from venda import Venda
from Pagamento_Pix import PagamentoPix
from Pagamento_Dinheiro import PagamentoDinheiro
from Pagamento_Cartao import PagamentoCartao
from Pagamento_debito import PagamentoDebito

app = Flask(__name__)
app.secret_key = "chave-secreta-sistema"

USUARIO = "admin"
SENHA = "123"

produtos = [
    Produto(1, "Mouse", 50, "Mouse sem fio", 100),
    Produto(2, "Teclado", 120, "Teclado USB", 50),
    Produto(3, "Monitor", 800, "Monitor LED", 20)
]

vendas = []


def login_obrigatorio():
    return session.get("logado") is True


@app.route("/login", methods=["GET", "POST"])
def login():
    if login_obrigatorio():
        return redirect("/")

    if request.method == "POST":
        usuario = request.form.get("usuario", "")
        senha = request.form.get("senha", "")

        if usuario == USUARIO and senha == SENHA:
            session["logado"] = True
            return redirect("/")

        flash("Usuário ou senha incorretos.")

    return render_template("login.html")


@app.route("/")
def inicio():
    if not login_obrigatorio():
        return redirect("/login")

    return render_template(
        "index.html",
        produtos=produtos,
        vendas=vendas
    )


@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    if not login_obrigatorio():
        return redirect("/login")

    id_produto = max([p.id for p in produtos], default=0) + 1

    nome = request.form.get("nome", "")
    preco = float(request.form.get("preco", 0))
    descricao = request.form.get("descricao", "")
    estoque = int(request.form.get("estoque", 0))

    if not nome.strip() or preco <= 0 or estoque < 0:
        flash("Confira os dados do produto.")
        return redirect("/")

    produto = Produto(id_produto, nome, preco, descricao, estoque)
    produtos.append(produto)

    flash("Produto cadastrado com sucesso!")
    return redirect("/")


@app.route("/alterar", methods=["POST"])
def alterar():
    if not login_obrigatorio():
        return redirect("/login")

    id_produto = int(request.form.get("id", 0))
    novo_nome = request.form.get("nome", "")
    novo_preco = float(request.form.get("preco", 0))
    nova_descricao = request.form.get("descricao", "")

    produto = next((p for p in produtos if p.id == id_produto), None)

    if produto is None:
        flash("Produto não encontrado.")
        return redirect("/")

    produto.alterar_nome(novo_nome)
    produto.alterar_preco(novo_preco)
    produto.alterar_descricao(nova_descricao)

    flash("Produto atualizado!")
    return redirect("/")


@app.route("/vender", methods=["POST"])
def vender():
    if not login_obrigatorio():
        return redirect("/login")

    id_produto = int(request.form.get("id", 0))
    quantidade = int(request.form.get("quantidade", 0))
    forma = request.form.get("pagamento")

    produto = next((p for p in produtos if p.id == id_produto), None)

    if produto is None:
        flash("Produto não encontrado.")
        return redirect("/")

    pagamentos = {
        "1": PagamentoPix(),
        "2": PagamentoDinheiro(),
        "3": PagamentoCartao(),
        "4": PagamentoDebito()
    }

    pagamento = pagamentos.get(forma)

    if pagamento is None:
        flash("Forma de pagamento inválida.")
        return redirect("/")

    venda = Venda(len(vendas) + 1, datetime.now(), pagamento)

    if venda.adicionar_item(produto, quantidade):
        if venda.finalizar_venda():
            vendas.append(venda)
            flash("Venda realizada com sucesso!")
        else:
            produto.incrementarEstoque(quantidade)
            flash("Não foi possível finalizar a venda.")
    else:
        flash("Não foi possível realizar a venda.")

    return redirect("/")


@app.route("/sair")
def sair():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)




    ###.\.venv\Scripts\Activate.ps1
###python app.py
##Running on http://127.0.0.1:5000