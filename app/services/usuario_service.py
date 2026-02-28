from app.banco import cursor, conn
from app.utils.security import criptografar_senha, verificar_senha


# ==========================================
# AUTENTICAÇÃO
# ==========================================
def autenticar_usuario(usuario, senha):
    """
    Autentica usuário usando senha criptografada (bcrypt)
    """

    cursor.execute(
        """
        SELECT id, usuario, senha, nivel, empresa_id
        FROM usuarios
        WHERE usuario=%s
        """,
        (usuario,),
    )

    usuario_db = cursor.fetchone()

    if not usuario_db:
        return None

    usuario_id, usuario_nome, senha_hash, nivel, empresa_id = usuario_db

    # Verifica senha usando bcrypt
    if not verificar_senha(senha, senha_hash):
        return None

    return {
        "id": usuario_id,
        "usuario": usuario_nome,
        "nivel": nivel,
        "empresa_id": empresa_id,
    }


# ==========================================
# CRIAR USUÁRIO
# ==========================================
def criar_usuario(usuario, senha, nivel, empresa_id):
    """
    Cria usuário com senha criptografada
    """

    senha_hash = criptografar_senha(senha)

    cursor.execute(
        """
        INSERT INTO usuarios (usuario, senha, nivel, empresa_id)
        VALUES (%s, %s, %s, %s)
        """,
        (usuario, senha_hash, nivel, empresa_id),
    )

    conn.commit()


# ==========================================
# LISTAR USUÁRIOS
# ==========================================
def listar_usuarios(empresa_id):
    """
    Lista usuários por empresa (multiempresa seguro)
    """

    cursor.execute(
        """
        SELECT id, usuario, nivel
        FROM usuarios
        WHERE empresa_id=%s
        """,
        (empresa_id,),
    )

    usuarios = cursor.fetchall()

    return [
        {
            "id": u[0],
            "usuario": u[1],
            "nivel": u[2],
        }
        for u in usuarios
    ]


# ==========================================
# DELETAR USUÁRIO
# ==========================================
def deletar_usuario(usuario_id, empresa_id):
    """
    Deleta usuário da própria empresa
    """

    cursor.execute(
        """
        DELETE FROM usuarios
        WHERE id=%s AND empresa_id=%s
        """,
        (usuario_id, empresa_id),
    )

    conn.commit()


# ==========================================
# ALTERAR SENHA
# ==========================================
def alterar_senha(usuario_id, nova_senha):
    """
    Atualiza senha com criptografia
    """

    nova_senha_hash = criptografar_senha(nova_senha)

    cursor.execute(
        """
        UPDATE usuarios
        SET senha=%s
        WHERE id=%s
        """,
        (nova_senha_hash, usuario_id),
    )

    conn.commit()
