# ==============================================================================
# 🎓 ROTEADOR CENTRAL V1 (O Gerente)
# ==============================================================================
from fastapi import APIRouter
from app.api.v1.endpoints import notas
# --- EXPLICAÇÃO ---
# Este arquivo serve para ORGANIZAR.
# Em vez do main.py importar 50 arquivos de rotas, ele importa só esse aqui.
# E esse aqui importa os 50. Chama-se "Pattern de Agregação".
api_router = APIRouter()
api_router.include_router(notas.router, prefix="/notas",tags=["notas"])
# --- INSTRUÇÕES ---
# 1. 'api_router = APIRouter()'.
# 2. 'api_router.include_router(notas.router, prefix="/notas", tags=["notas"])'.

# No futuro, você vai adicionar aqui:
# api_router.include_router(users.router, prefix="/users", tags=["users"])
# api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
