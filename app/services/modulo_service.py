from app.banco import cursor


def empresa_tem_modulo(empresa_id, nome_modulo):

    cursor.execute(
        """
        SELECT 1
        FROM empresa_modulos em
        JOIN modulos m ON m.id = em.modulo_id
        WHERE em.empresa_id=%s AND m.nome=%s
        """,
        (empresa_id, nome_modulo),
    )

    return cursor.fetchone() is not None
