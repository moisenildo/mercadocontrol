from jose import JWTError, jwt
from datetime import datetime, timedelta
from fastapi import HTTPException
import os

from app.services.modulo_service import empresa_tem_modulo

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


# ==========================================
# CRIAR TOKEN JWT
# ==========================================
def criar_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


# ==========================================
# VALIDAR TOKEN JWT
# ==========================================
def verificar_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido ou expirado")


# ==========================================
# EXIGIR MÓDULO ATIVO
# ==========================================
def exigir_modulo(payload: dict, nome_modulo: str):

    empresa_id = payload.get("empresa_id")

    if not empresa_id:
        raise HTTPException(status_code=401, detail="Token inválido")

    if not empresa_tem_modulo(empresa_id, nome_modulo):
        raise HTTPException(
            status_code=403,
            detail=f"Módulo '{nome_modulo}' não ativado para sua empresa",
        )

    return True
