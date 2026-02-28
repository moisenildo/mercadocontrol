def validar_usuario(usuario):
    if not usuario or len(usuario) < 3:
        return False, "Usuário deve ter pelo menos 3 caracteres"
    return True, None


def validar_senha(senha):
    if not senha or len(senha) < 4:
        return False, "Senha deve ter pelo menos 4 caracteres"
    return True, None


def validar_nivel(nivel):
    if nivel not in ["admin", "operador"]:
        return False, "Nível inválido"
    return True, None


def validar_usuario_completo(usuario, senha, nivel):

    regras = [
        validar_usuario(usuario),
        validar_senha(senha),
        validar_nivel(nivel),
    ]

    for valido, erro in regras:
        if not valido:
            return False, erro

    return True, None
