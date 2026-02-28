from app.banco import cursor, conn
from app.utils.security import criptografar_senha, verificar_senha


def autenticar_usuario(usuario, senha):

    cursor.execute(
        """
        SELECT id, usuario, senha, nivel, empresa_id
        FROM usuarios
        WHERE usuario=%s
    """,
        (usuario,),
    )

    user = cursor.fetchone()

    if not user:
        return None

    user_id, username, senha_hash, nivel, empresa_id = user

    if not verificar_senha(senha, senha_hash):
        return None

    return {
        "id": user_id,
        "usuario": username,
        "nivel": nivel,
        "empresa_id": empresa_id,
    }


def criar_usuario(usuario, senha, nivel):
    senha_hash = criptografar_senha(senha)

    cursor.execute(
        """
        INSERT INTO usuarios (usuario, senha, nivel)
        VALUES (%s, %s, %s)
    """,
        (usuario, senha_hash, nivel),
    )

    conn.commit()


def listar_usuarios():
    cursor.execute(
        """
        SELECT id, usuario, nivel FROM usuarios
    """
    )
    return cursor.fetchall()


def deletar_usuario(usuario_id):
    cursor.execute(
        """
        DELETE FROM usuarios WHERE id=%s
    """,
        (usuario_id,),
    )
    conn.commit()
