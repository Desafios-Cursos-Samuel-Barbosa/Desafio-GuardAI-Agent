import sqlite3


def init_db(conn: sqlite3.Connection) -> None:
    """Cria a tabela de usuários em um banco de laboratório."""
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    cursor.execute(
        "INSERT INTO users (username, password) VALUES ('admin', 'senha_super_secreta')"
    )
    conn.commit()


def login(conn: sqlite3.Connection, username: str, password: str) -> bool:
    """Autentica usuário usando consulta parametrizada para mitigar SQL Injection."""
    cursor = conn.cursor()
    query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    user = cursor.fetchone()
    return user is not None


if __name__ == "__main__":
    connection = sqlite3.connect(":memory:")
    init_db(connection)
    print("Login válido:", login(connection, "admin", "senha_super_secreta"))
    print("Teste de injeção:", login(connection, "admin' --", "qualquer_coisa"))
