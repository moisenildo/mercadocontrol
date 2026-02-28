from app.banco import cursor, conn, criptografar_senha
from app.banco import cursor
from app.banco import cursor, conn
from app.utils.security import criptografar_senha, verificar_senha


def autenticar_usuario(usuario, senha):

    cursor.execute(
        """
        SELECT id, usuario, nivel, empresa_id
        FROM usuarios
        WHERE usuario=? AND senha=?
    """,
        (usuario, senha),
    )

    return cursor.fetchone()


def criar_usuario(usuario, senha, nivel):
    senha_hash = criptografar_senha(senha)

    cursor.execute(
        """
        INSERT INTO usuarios (usuario, senha, nivel)
        VALUES (?, ?, ?)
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
        DELETE FROM usuarios WHERE id=?
    """,
        (usuario_id,),
    )
    conn.commit()
