import sqlite3

def criar_banco():
    conn = sqlite3.connect("financeiro.db")
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS transacoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        descricao TEXT NOT NULL,
        valor REAL NOT NULL,
        tipo TEXT NOT NULL,
        data TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()
