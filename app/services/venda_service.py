from app.banco import cursor, conn
import datetime


def criar_venda(total):
    data = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

    cursor.execute(
        """
        INSERT INTO vendas (data, total)
        VALUES (?, ?)
    """,
        (data, total),
    )

    conn.commit()
    return cursor.lastrowid


def adicionar_item_venda(venda_id, produto_id, quantidade, preco):
    cursor.execute(
        """
        INSERT INTO itens_venda
        (venda_id, produto_id, quantidade, preco)
        VALUES (?, ?, ?, ?)
    """,
        (venda_id, produto_id, quantidade, preco),
    )
    conn.commit()


def total_vendido_hoje():
    hoje = datetime.datetime.now().strftime("%d/%m/%Y")

    cursor.execute(
        """
        SELECT SUM(total) FROM vendas
        WHERE data LIKE ?
    """,
        (f"{hoje}%",),
    )

    resultado = cursor.fetchone()[0]
    return resultado if resultado else 0
