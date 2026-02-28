from app.banco import cursor


def verificar_limite_produtos(empresa_id: int):

    cursor.execute(
        """
        SELECT p.limite_produtos
        FROM empresas e
        JOIN planos p ON e.plano = p.nome
        WHERE e.id = ?
    """,
        (empresa_id,),
    )

    limite = cursor.fetchone()[0]

    if limite == -1:
        return True  # ilimitado

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM produtos
        WHERE empresa_id = ?
    """,
        (empresa_id,),
    )

    total_produtos = cursor.fetchone()[0]

    return total_produtos < limite
