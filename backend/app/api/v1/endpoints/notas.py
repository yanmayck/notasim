# ==============================================================================
# 🎓 ARQUIVO: ENDPOINT DE NOTAS (Router)
# ==============================================================================
#
# BIBLIOTECAS:
# - APIRouter: O FastAPI é o "app" principal, mas ele é grande demais. 
#   O APIRouter serve pra criar "mini-apps" (ex: só pra notas) que depois a gente conecta no principal.
# - Depends: O sistema de Injeção de Dependência. (O Garçom que busca o banco de dados).
# - status: Códigos HTTP prontos (ex: HTTP_201_CREATED). Pra não ter que decorar números.

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.services.nota_service import create_nota_services, listar_notas_services
from app.schemas.nota import NotaRead, NotaCreate
import uuid

# Criamos o roteador. Toda rota aqui dentro vai começar com o prefixo definido no main.py (/api/v1/notas).
router = APIRouter()

# ------------------------------------------------------------------------------
# 🟢 ROTA: CRIAR NOTA (POST)
#
# Parâmetros do @router.post:
# - "/": A URL da rota (somada ao prefixo).
# - response_model=NotaRead: Diz pro FastAPI: "O que essa função retornar, valide com o schema NotaRead".
#   Isso garante que a gente não devolva senhas ou dados internos sem querer.
# - status_code=201: O código HTTP de sucesso pra "Criação". (201 Created).

@router.post("/create_nota", response_model=NotaRead, status_code=status.HTTP_201_CREATED)
async def create_nota(
    nota_in: NotaCreate, 
    user_id: uuid.UUID, 
    # db: AsyncSession = Depends(get_db):
    # - O FastAPI vê o 'Depends(get_db)'.
    # - Ele pausa essa função.
    # - Vai lá no 'get_db()', executa, pega a 'session'.
    # - Injeta a 'session' aqui na variável 'db'.
    db: AsyncSession = Depends(get_db) 
):
    resultado = await create_nota_services(db, nota_in, user_id)
    return resultado

# ------------------------------------------------------------------------------
# 🔵 ROTA: LISTAR NOTAS (GET)
#
# - response_model=list[NotaRead]: Como retorna VÁRIAS notas, usamos list[NotaRead].
#   O FastAPI vai pegar cada objeto do banco e transformar num JSON bonitinho.

@router.get("/listar_notas", response_model=list[NotaRead])
async def listar_nota(db: AsyncSession = Depends(get_db)):
    return await listar_notas_services(db)
