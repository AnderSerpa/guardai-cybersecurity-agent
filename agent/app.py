import hashlib
import sqlite3


def fazer_login(usuario: str, senha: str) -> str:
    # Hash da senha fornecida para comparação com o hash armazenado
    senha_hash = hashlib.sha256(senha.encode("utf-8")).hexdigest()

    # SEGURO: Uso de consulta parametrizada (Prepared Statement) previne SQL Injection
    query = "SELECT * FROM usuarios WHERE username = ? AND password_hash = ?"

    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        cursor.execute(query, (usuario, senha_hash))
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    return "Acesso Permitido!" if resultado else "Acesso Negado."