from app.banco import cursor


def empresa_tem_modulo(empresa_id: int, nome_modulo: str) -> bool:

    cursor.execute(
        """
        SELECT 1
        FROM empresa_modulos em
        JOIN modulos m ON em.modulo_id = m.id
        WHERE em.empresa_id = ?
        AND m.nome = ?
    """,
        (empresa_id, nome_modulo),
    )

    return cursor.fetchone() is not None
