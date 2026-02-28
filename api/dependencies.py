from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from api.auth import verificar_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = verificar_token(token)

    if not payload:
        raise HTTPException(status_code=401, detail="Token inválido")

    return payload


def require_admin(user=Depends(get_current_user)):
    if user["nivel"] != "admin":
        raise HTTPException(status_code=403, detail="Acesso restrito a admin")

    return user


def require_gerente(user=Depends(get_current_user)):
    if user["nivel"] not in ["admin", "gerente"]:
        raise HTTPException(status_code=403, detail="Acesso restrito a gerente")

    return user
