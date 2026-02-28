def validar_nome(nome):
    if not nome or len(nome.strip()) == 0:
        return False, "Nome do produto é obrigatório"
    return True, None


def validar_preco(preco):
    try:
        preco = float(preco)
        if preco <= 0:
            return False, "Preço deve ser maior que zero"
    except:
        return False, "Preço inválido"

    return True, None


def validar_estoque(estoque):
    try:
        estoque = int(estoque)
        if estoque < 0:
            return False, "Estoque não pode ser negativo"
    except:
        return False, "Estoque inválido"

    return True, None


def validar_codigo(codigo):
    if not codigo or len(codigo) < 5:
        return False, "Código inválido"
    return True, None


def validar_produto_completo(nome, preco, estoque, codigo):

    regras = [
        validar_nome(nome),
        validar_preco(preco),
        validar_estoque(estoque),
        validar_codigo(codigo),
    ]

    for valido, erro in regras:
        if not valido:
            return False, erro

    return True, None
