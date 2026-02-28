from datetime import datetime, timedelta
from jose import JWTError, jwt
from fastapi import HTTPException
from app.services.modulo_service import empresa_tem_modulo

SECRET_KEY = "mercadocontrol_secret"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


def criar_token(dados: dict):

    dados_para_token = dados.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    dados_para_token.update({"exp": expire})

    return jwt.encode(dados_para_token, SECRET_KEY, algorithm=ALGORITHM)


def verificar_token(token: str):

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        if payload.get("sub") is None:
            raise HTTPException(status_code=401, detail="Token inválido")

        return payload

    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido")


def exigir_modulo(payload: dict, nome_modulo: str):

    empresa_id = payload.get("empresa_id")

    if not empresa_tem_modulo(empresa_id, nome_modulo):
        raise HTTPException(
            status_code=403,
            detail=f"Módulo '{nome_modulo}' não ativado para sua empresa",
        )

    return True
