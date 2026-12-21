"""Exemplo educacional: login LOCAL vulneravel a SQL Injection (CWE-89).

Uso apenas em laboratorio isolado (banco em memoria, sem rede).
Esta e a versao "antes" que o agente deve analisar. A versao corrigida
esta em app.py (mesma pasta).
"""
import sqlite3


def criar_banco():
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE usuarios (usuario TEXT, senha TEXT)')
    db.execute('INSERT INTO usuarios VALUES (?, ?)', ('aluna', 'senha-de-teste'))
    return db


def autenticar_vulneravel(db, usuario, senha):
    # VULNERAVEL: concatena entrada do usuario diretamente na query (CWE-89).
    query = f"SELECT 1 FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    cursor = db.execute(query)
    return cursor.fetchone() is not None


if __name__ == '__main__':
    db = criar_banco()
    print('Login valido:', autenticar_vulneravel(db, 'aluna', 'senha-de-teste'))

    # Payload que evidencia a falha (comenta a checagem de senha).
    payload_usuario = "aluna' -- "
    print('Login com payload de SQL Injection:',
          autenticar_vulneravel(db, payload_usuario, 'qualquer-coisa'))
