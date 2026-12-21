"""Exemplo educacional de login local com SQL parametrizado (correcao do CWE-89).

Compare com app_vulneravel.py: aqui o usuario e a senha nunca entram
na string da query, entao nao ha como "escapar" do valor esperado.
"""
import sqlite3


def criar_banco():
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE usuarios (usuario TEXT, senha TEXT)')
    db.execute('INSERT INTO usuarios VALUES (?, ?)', ('aluna', 'senha-de-teste'))
    return db


def autenticar(db, usuario, senha):
    return db.execute(
        'SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ?',
        (usuario, senha)
    ).fetchone() is not None


if __name__ == '__main__':
    db = criar_banco()
    print(autenticar(db, 'aluna', 'senha-de-teste'))
