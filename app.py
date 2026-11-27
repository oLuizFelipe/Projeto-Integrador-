"""
JMS Bolsas Grajaú — aplicação Flask.

Responsabilidades:
- Python + Flask: rotas, cadastro, login, sessão e pedidos.
- SQLite (banco.db): usuários, pedidos e itens dos pedidos.
- HTML (templates/), CSS e JavaScript (static/): telas e interações.
"""

import os
import sqlite3
from datetime import datetime
from functools import wraps

from flask import (
    Flask, abort, flash, jsonify, redirect, render_template,
    request, session, url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

from produtos import (
    CATEGORIAS, PRODUTOS, buscar_produto, produtos_relacionados,
)

PASTA_PROJETO = os.path.dirname(os.path.abspath(__file__))
CAMINHO_BANCO = os.path.join(PASTA_PROJETO, "banco.db")

# Contatos da loja (usados no rodapé, na página de contato e no WhatsApp)
LOJA = {
    "telefone": "(11) 93652-0011",
    "telefone_link": "+5511936520011",
    "whatsapp": "(11) 91254-8855",
    "whatsapp_numero": "5511912548855",
    "email": "contato@jmsbolsas.com.br",
    "instagram": "https://www.instagram.com/jmsgrajau/",
    "facebook": "#",
    "mapa": "https://maps.app.goo.gl/kuMWaVRqJP6zfXWC7",
}

app = Flask(__name__)
# Em produção, defina a variável de ambiente SECRET_KEY.
app.secret_key = os.environ.get("SECRET_KEY", "chave_secreta_trocar_depois")


# ------------------------------------------------------------------
# BANCO DE DADOS
# ------------------------------------------------------------------

def conectar():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.row_factory = sqlite3.Row
    conexao.execute("PRAGMA foreign_keys = ON")
    return conexao


def criar_tabelas():
    with conectar() as conexao:
        conexao.executescript("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                nome      TEXT NOT NULL,
                email     TEXT UNIQUE NOT NULL,
                senha     TEXT NOT NULL,
                criado_em TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS pedidos (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER NOT NULL REFERENCES usuarios(id),
                criado_em  TEXT NOT NULL,
                status     TEXT NOT NULL DEFAULT 'Recebido',
                total      REAL NOT NULL
            );

            CREATE TABLE IF NOT EXISTS itens_pedido (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                pedido_id  INTEGER NOT NULL REFERENCES pedidos(id),
                produto_id TEXT NOT NULL,
                nome       TEXT NOT NULL,
                preco      REAL NOT NULL,
                quantidade INTEGER NOT NULL
            );
        """)


criar_tabelas()


# ------------------------------------------------------------------
# FUNÇÕES AUXILIARES
# ------------------------------------------------------------------

@app.template_filter("moeda")
def formatar_moeda(valor):
    """99.9 -> 'R$ 99,90'"""
    texto = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"


@app.template_filter("data")
def formatar_data(texto_iso):
    return datetime.fromisoformat(texto_iso).strftime("%d/%m/%Y às %H:%M")


@app.context_processor
def dados_globais():
    """Variáveis disponíveis em todos os templates."""
    return {
        "usuario_nome": session.get("usuario_nome"),
        "loja": LOJA,
        "ano_atual": datetime.now().year,
    }


def login_obrigatorio(funcao):
    @wraps(funcao)
    def verificar(*args, **kwargs):
        if "usuario_id" not in session:
            flash("Entre na sua conta para continuar.", "erro")
            return redirect(url_for("login", next=request.path))
        return funcao(*args, **kwargs)
    return verificar


def destino_seguro(destino):
    """Só permite redirecionar para páginas do próprio site."""
    if destino and destino.startswith("/") and not destino.startswith("//"):
        return destino
    return url_for("inicio")


def entrar_na_sessao(usuario):
    session.clear()
    session["usuario_id"] = usuario["id"]
    session["usuario_nome"] = usuario["nome"].split()[0]


def catalogo_para_js():
    """Dados que o carrinho (JavaScript) precisa de cada produto."""
    return {
        p["id"]: {
            "nome": p["nome"],
            "preco": p["preco"],
            "imagem": url_for("static", filename=p["imagem"]),
            "url": url_for("produto", produto_id=p["id"]),
        }
        for p in PRODUTOS
    }


# ------------------------------------------------------------------
# PÁGINAS DA LOJA
# ------------------------------------------------------------------

@app.route("/")
def inicio():
    destaques = [buscar_produto(i) for i in (
        "bolsa-feminina-caramelo", "mochila-executiva-preta",
        "mochila-stitch", "mala-fibra-rose-gold",
    )]
    return render_template("inicio.html", destaques=destaques)


@app.route("/produtos")
def produtos():
    return render_template(
        "produtos.html",
        produtos=PRODUTOS,
        categorias=CATEGORIAS,
        categoria_inicial=request.args.get("categoria", "Todos"),
    )


@app.route("/produto/<produto_id>")
def produto(produto_id):
    item = buscar_produto(produto_id)
    if item is None:
        abort(404)
    return render_template(
        "produto.html",
        produto=item,
        relacionados=produtos_relacionados(item),
    )


@app.route("/carrinho")
def carrinho():
    return render_template("carrinho.html", catalogo=catalogo_para_js())


@app.route("/contato")
def contato():
    return render_template("contato.html")


@app.route("/sobre")
def sobre():
    return render_template("sobre.html")


@app.errorhandler(404)
def pagina_nao_encontrada(erro):
    return render_template("404.html"), 404


# ------------------------------------------------------------------
# CONTA DO CLIENTE: CADASTRO, LOGIN E SAIR
# ------------------------------------------------------------------

@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if "usuario_id" in session:
        return redirect(url_for("pedidos"))

    destino = request.args.get("next", "")

    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")
        confirmar = request.form.get("confirmar_senha", "")

        erros = []
        if len(nome) < 3:
            erros.append("Informe seu nome completo.")
        if "@" not in email or "." not in email.split("@")[-1]:
            erros.append("Informe um e-mail válido.")
        if len(senha) < 6:
            erros.append("A senha precisa ter pelo menos 6 caracteres.")
        if senha != confirmar:
            erros.append("As senhas não conferem.")

        if not erros:
            conexao = conectar()
            try:
                with conexao:
                    cursor = conexao.execute(
                        "INSERT INTO usuarios (nome, email, senha, criado_em) VALUES (?, ?, ?, ?)",
                        (nome, email, generate_password_hash(senha),
                         datetime.now().isoformat(timespec="seconds")),
                    )
                usuario = conexao.execute(
                    "SELECT * FROM usuarios WHERE id = ?", (cursor.lastrowid,)
                ).fetchone()
            except sqlite3.IntegrityError:
                erros.append("Já existe uma conta com este e-mail.")
            finally:
                conexao.close()

        if erros:
            for erro in erros:
                flash(erro, "erro")
            return render_template("cadastro.html", nome=nome, email=email, destino=destino)

        entrar_na_sessao(usuario)
        flash(f"Conta criada! Bem-vindo(a), {session['usuario_nome']}.", "sucesso")
        return redirect(destino_seguro(destino))

    return render_template("cadastro.html", destino=destino)


@app.route("/login", methods=["GET", "POST"])
def login():
    if "usuario_id" in session:
        return redirect(url_for("pedidos"))

    destino = request.args.get("next", "")

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")

        conexao = conectar()
        usuario = conexao.execute(
            "SELECT * FROM usuarios WHERE email = ?", (email,)
        ).fetchone()
        conexao.close()

        if usuario and check_password_hash(usuario["senha"], senha):
            entrar_na_sessao(usuario)
            flash(f"Olá, {session['usuario_nome']}!", "sucesso")
            return redirect(destino_seguro(destino))

        flash("E-mail ou senha incorretos.", "erro")
        return render_template("login.html", email=email, destino=destino)

    return render_template("login.html", destino=destino)


@app.route("/logout")
def logout():
    session.clear()
    flash("Você saiu da sua conta.", "sucesso")
    return redirect(url_for("inicio"))


# ------------------------------------------------------------------
# PEDIDOS
# ------------------------------------------------------------------

@app.route("/pedidos")
@login_obrigatorio
def pedidos():
    conexao = conectar()
    lista = conexao.execute(
        "SELECT * FROM pedidos WHERE usuario_id = ? ORDER BY id DESC",
        (session["usuario_id"],),
    ).fetchall()

    pedidos_com_itens = []
    for pedido in lista:
        itens = conexao.execute(
            "SELECT * FROM itens_pedido WHERE pedido_id = ?", (pedido["id"],)
        ).fetchall()
        pedidos_com_itens.append({"pedido": pedido, "itens": itens})
    conexao.close()

    return render_template("pedidos.html", pedidos=pedidos_com_itens)


@app.route("/api/pedidos", methods=["POST"])
def criar_pedido():
    """Recebe o carrinho do JavaScript e grava o pedido no banco."""
    if "usuario_id" not in session:
        return jsonify({"erro": "Faça login para finalizar o pedido."}), 401

    dados = request.get_json(silent=True) or {}
    itens_recebidos = dados.get("itens", [])

    itens = []
    for item in itens_recebidos:
        produto_item = buscar_produto(str(item.get("id", "")))
        try:
            quantidade = int(item.get("quantidade", 0))
        except (TypeError, ValueError):
            quantidade = 0
        if produto_item and 1 <= quantidade <= 99:
            itens.append((produto_item, quantidade))

    if not itens:
        return jsonify({"erro": "Seu carrinho está vazio."}), 400

    # O total é calculado com os preços do servidor, não com os do navegador.
    total = round(sum(p["preco"] * q for p, q in itens), 2)

    conexao = conectar()
    with conexao:
        cursor = conexao.execute(
            "INSERT INTO pedidos (usuario_id, criado_em, total) VALUES (?, ?, ?)",
            (session["usuario_id"], datetime.now().isoformat(timespec="seconds"), total),
        )
        pedido_id = cursor.lastrowid
        conexao.executemany(
            "INSERT INTO itens_pedido (pedido_id, produto_id, nome, preco, quantidade) VALUES (?, ?, ?, ?, ?)",
            [(pedido_id, p["id"], p["nome"], p["preco"], q) for p, q in itens],
        )
    conexao.close()

    flash(f"Pedido #{pedido_id} realizado com sucesso!", "sucesso")
    return jsonify({"pedido_id": pedido_id, "redirecionar": url_for("pedidos")}), 201


if __name__ == "__main__":
    app.run(debug=True)
