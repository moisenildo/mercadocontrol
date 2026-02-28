from app.domain.produto_rules import validar_produto_completo


def test_produto_valido():
    valido, erro = validar_produto_completo("Arroz", 10, 5, "12345")
    assert valido is True


def test_preco_invalido():
    valido, erro = validar_produto_completo("Arroz", -1, 5, "12345")
    assert valido is False
