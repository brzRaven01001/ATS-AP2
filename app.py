import os
import sqlite3
from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

class GatewayPagamento:
    def processar(self, valor):
        return True

def obter_conexao():
    db_url = os.environ.get('DATABASE_URL', 'producao.db')
    return sqlite3.connect(db_url)

def inicializar_banco():
    conn = obter_conexao()
    conn.execute("CREATE TABLE IF NOT EXISTS produtos (id INTEGER, nome TEXT, estoque INTEGER)")
    conn.execute("INSERT OR IGNORE INTO produtos VALUES (1, 'Camiseta Geek', 10)")
    conn.commit()
    conn.close()

def processar_pedido(produto_id, gateway=None):
    if gateway is None:
        gateway = GatewayPagamento()
    
    conn = obter_conexao()
    cursor = conn.cursor()
    cursor.execute("SELECT estoque FROM produtos WHERE id = ?", (produto_id,))
    produto = cursor.fetchone()
    
    if produto and produto[0] > 0:
        sucesso_pagamento = gateway.processar(100.0)
        if sucesso_pagamento:
            cursor.execute("UPDATE produtos SET estoque = estoque - 1 WHERE id = ?", (produto_id,))
            conn.commit()
            conn.close()
            return True
    
    conn.close()
    return False

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/produtos', methods=['GET'])
def listar_produtos():
    conn = obter_conexao()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, estoque FROM produtos")
    produtos = [{"id": row[0], "nome": row[1], "estoque": row[2]} for row in cursor.fetchall()]
    conn.close()
    return jsonify(produtos), 200

@app.route('/comprar', methods=['POST'])
def comprar():
    dados = request.json
    sucesso = processar_pedido(dados.get('produto_id'))
    if sucesso:
        return jsonify({"mensagem": "Sucesso"}), 200
    return jsonify({"mensagem": "Erro"}), 400

if __name__ == '__main__':
    inicializar_banco()
    app.run(port=5000)