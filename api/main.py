from fastapi import FastAPI, Request, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm

from api.auth import criar_token, verificar_token
from app.services.usuario_service import autenticar_usuario
from app.services.produto_service import listar_produtos
from app.banco import criar_tabelas

from api.auth import exigir_modulo


app = FastAPI()

criar_tabelas()


@app.middleware("http")
async def verificar_autenticacao_global(request: Request, call_next):

    rotas_publicas = ["/login", "/docs", "/openapi.json", "/"]

    if request.url.path in rotas_publicas:
        return await call_next(request)

    token = request.headers.get("Authorization")

    if not token:
        raise HTTPException(status_code=401, detail="Token obrigatório")

    token = token.replace("Bearer ", "")

    verificar_token(token)

    response = await call_next(request)
    return response


@app.get("/")
def home():
    return {"status": "MercadoControl SaaS Online 🔥"}


@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):

    usuario = form_data.username
    senha = form_data.password

    resultado = autenticar_usuario(usuario, senha)

    if not resultado:
        raise HTTPException(status_code=401, detail="Usuário ou senha inválidos")

    usuario_id, usuario_nome, nivel, empresa_id = resultado

    token = criar_token({"sub": usuario_nome, "nivel": nivel, "empresa_id": empresa_id})

    return {"access_token": token, "token_type": "bearer"}


@app.get("/produtos")
def get_produtos(request: Request):

    token = request.headers.get("Authorization").replace("Bearer ", "")
    payload = verificar_token(token)

    # 🔥 PROTEÇÃO POR MÓDULO
    exigir_modulo(payload, "mercado")

    empresa_id = payload.get("empresa_id")

    return listar_produtos(empresa_id)
