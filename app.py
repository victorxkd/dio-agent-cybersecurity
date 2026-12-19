import sqlite3

# Configuração do banco de dados local de laboratório
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
cursor.execute("INSERT INTO users VALUES (1, 'admin', 'senha123')")
cursor.execute("INSERT INTO users VALUES (2, 'victor', 'abc456')")
conn.commit()

print("=== Sistema de autenticação ===")
username = input("Usuário: ")

# Correção: consulta parametrizada — o banco trata username como dado literal, não como SQL
query = "SELECT * FROM users WHERE username = ?"
cursor.execute(query, (username,))

result = cursor.fetchone()

if result:
    print(f"Acesso concedido: {result[1]}")
else:
    print("Usuário não encontrado.")

conn.close()
