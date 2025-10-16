import sqlite3
from datetime import datetime

def adicionar_transacao(descricao, valor, tipo):
    conn = sqlite3.connect("financeiro.db")
    c = conn.cursor()
    data = datetime.now().strftime("%Y-%m-%d")
    c.execute("INSERT INTO transacoes (descricao, valor, tipo, data) VALUES (?, ?, ?, ?)",
              (descricao, valor, tipo, data))
    conn.commit()
    conn.close()

def listar_transacoes():
    conn = sqlite3.connect("financeiro.db")
    c = conn.cursor()
    c.execute("SELECT * FROM transacoes ORDER BY data DESC")
    dados = c.fetchall()
    conn.close()
    return dados

def calcular_saldo():
    conn = sqlite3.connect("financeiro.db")
    c = conn.cursor()
    c.execute("SELECT SUM(valor) FROM transacoes WHERE tipo='Receita'")
    receitas = c.fetchone()[0] or 0
    c.execute("SELECT SUM(valor) FROM transacoes WHERE tipo='Despesa'")
    despesas = c.fetchone()[0] or 0
    conn.close()
    return receitas - despesas
