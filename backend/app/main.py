# ==============================================================================
# 🎓 AULA: MAIN.PY (O Coração da Aplicação)
# ==============================================================================
from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.core.config import settings
from app.api.v1.api import api_router
from app.db.session import engine
from app.db.base import Base

# --- IMPORTANTE: REGISTRAR MODELOS ---
# Para o SQLAlchemy criar as tabelas, ele precisa "ler" os arquivos dos models.
# Se a gente não importar, ele não sabe que a tabela existe!
from app.models.user import User 
from app.models.nota import Nota
from app.models.address import Address

# ------------------------------------------------------------------------------
# 🟣 PASSO 0: CRIAR TABELAS AO INICIAR
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Antes do App ligar: Cria as tabelas
    async with engine.begin() as conn:
        # Aqui ele lê o Base.metadata e cria tudo que foi importado acima
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Depois do App desligar: Nada por enquanto

# ------------------------------------------------------------------------------
# 🟢 PASSO 1: CRIAR A APLICAÇÃO
app = FastAPI(
    title="NotaSim API",
    description="API para emissão de NFS-e Simplificada.",
    version="1.0.0",
    docs_url="/docs",
    openapi_url="/openapi.json",
    lifespan=lifespan
)

# ------------------------------------------------------------------------------
# 🟡 PASSO 2: INCLUIR ROTAS (ROTEADORES)
app.include_router(api_router, prefix=settings.API_V1_STR) 

# ------------------------------------------------------------------------------
# 🔵 PASSO 3: MENSAGEM DE BOAS VINDAS (Opcional)
@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "Bem-vindo ao NotaSim! Acesse /docs para ver a documentação."}
