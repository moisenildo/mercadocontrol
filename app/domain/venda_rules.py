from datetime import datetime


def validar_produto_existe(produto):
    if not produto:
        return False, "Produto não encontrado"
    return True, None


def validar_estoque(produto, quantidade):
    estoque = produto[3]

    if quantidade <= 0:
        return False, "Quantidade inválida"

    if estoque < quantidade:
        return False, "Estoque insuficiente"

    return True, None


def validar_validade(produto):
    validade = produto[4]

    try:
        validade_data = datetime.strptime(validade, "%d/%m/%Y")
        if validade_data < datetime.today():
            return False, "Produto vencido"
    except:
        pass

    return True, None


def validar_venda_itens(itens):
    if not itens:
        return False, "Venda sem itens"
    return True, None


def validar_produto_para_venda(produto, quantidade):

    regras = [
        validar_produto_existe(produto),
        validar_estoque(produto, quantidade),
        validar_validade(produto),
    ]

    for valido, erro in regras:
        if not valido:
            return False, erro

    return True, None
