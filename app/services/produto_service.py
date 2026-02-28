from app.banco import cursor, conn
from app.services.plano_service import verificar_limite_produtos


def criar_produto(nome: str, preco: float, estoque: int, empresa_id: int):

    # 🔒 Verificar limite do plano
    if not verificar_limite_produtos(empresa_id):
        return {"erro": True, "mensagem": "Limite de produtos atingido para seu plano"}

    # 🧠 Validações básicas
    if not nome:
        return {"erro": True, "mensagem": "Nome do produto é obrigatório"}

    if preco < 0:
        return {"erro": True, "mensagem": "Preço inválido"}

    if estoque < 0:
        return {"erro": True, "mensagem": "Estoque inválido"}

    cursor.execute(
        """
        INSERT INTO produtos (nome, preco, estoque, empresa_id)
        VALUES (?, ?, ?, ?)
        """,
        (nome, preco, estoque, empresa_id),
    )

    conn.commit()

    return {"erro": False, "mensagem": "Produto criado com sucesso"}


def listar_produtos(empresa_id: int):

    cursor.execute(
        "SELECT id, nome, preco, estoque FROM produtos WHERE empresa_id=?",
        (empresa_id,),
    )

    produtos = cursor.fetchall()

    return [
        {
            "id": p[0],
            "nome": p[1],
            "preco": p[2],
            "estoque": p[3],
        }
        for p in produtos
    ]
