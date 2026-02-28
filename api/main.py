from fastapi import FastAPI, Request, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm

from api.dependencies import get_current_user, require_admin
from api.auth import criar_token, verificar_token, exigir_modulo

from app.services.usuario_service import autenticar_usuario
from app.services.produto_service import listar_produtos
from app.banco import criar_tabelas


app = FastAPI()


# ==========================================
# STARTUP EVENT (melhor prática)
# ==========================================
@app.on_event("startup")
def startup_event():
    criar_tabelas()


# ==========================================
# MIDDLEWARE GLOBAL DE AUTENTICAÇÃO
# ==========================================
@app.middleware("http")
async def verificar_autenticacao_global(request: Request, call_next):

    rotas_publicas = ["/login", "/docs", "/openapi.json", "/", "/redoc"]

    if request.url.path in rotas_publicas:
        return await call_next(request)

    token = request.headers.get("Authorization")

    if not token:
        raise HTTPException(status_code=401, detail="Token obrigatório")

    token = token.replace("Bearer ", "")

    verificar_token(token)

    response = await call_next(request)
    return response


# ==========================================
# HOME
# ==========================================
@app.get("/")
def home():
    return {"status": "MercadoControl SaaS Online 🔥"}


# ==========================================
# LOGIN
# ==========================================
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):

    usuario = form_data.username
    senha = form_data.password

    resultado = autenticar_usuario(usuario, senha)

    if not resultado:
        raise HTTPException(status_code=401, detail="Usuário ou senha inválidos")

    # usuario_service agora retorna dict
    token = criar_token(
        {
            "sub": resultado["usuario"],
            "nivel": resultado["nivel"],
            "empresa_id": resultado["empresa_id"],
        }
    )

    return {"access_token": token, "token_type": "bearer"}


# ==========================================
# USUÁRIO LOGADO
# ==========================================
@app.get("/me")
def me(user=Depends(get_current_user)):
    return user


# ==========================================
# ÁREA SOMENTE ADMIN
# ==========================================
@app.get("/admin-only")
def admin_area(user=Depends(require_admin)):
    return {"message": "Você é admin", "user": user}


# ==========================================
# PRODUTOS (PROTEÇÃO POR MÓDULO MERCADO)
# ==========================================
@app.get("/produtos")
def get_produtos(user=Depends(get_current_user)):

    # 🔐 Proteção por módulo
    exigir_modulo(user, "mercado")

    empresa_id = user.get("empresa_id")

    return listar_produtos(empresa_id)
