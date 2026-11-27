"""
Cria um usuário de teste no banco.

Uso:  python criar_usuario.py

O banco e as tabelas são criados automaticamente ao importar o app.
Login de teste:  teste@gmail.com  /  123456

Novas contas também podem ser criadas normalmente pelo site, em /cadastro.
"""

from datetime import datetime

from werkzeug.security import generate_password_hash

from app import conectar

with conectar() as conexao:
    conexao.execute(
        "INSERT OR IGNORE INTO usuarios (nome, email, senha, criado_em) VALUES (?, ?, ?, ?)",
        ("Teste", "teste@gmail.com", generate_password_hash("123456"),
         datetime.now().isoformat(timespec="seconds")),
    )

print("Usuário de teste pronto: teste@gmail.com / 123456")
