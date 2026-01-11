# ==============================================================================
# 🎓 ARQUIVO: CONEXÃO COM BANCO DE DADOS (Session)
# ==============================================================================
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.core.config import settings
from fastapi import Depends
from fastapi_users.db import SQLAlchemyUserDatabase
from app.models.user import User

# ------------------------------------------------------------------------------
# 1. CRIANDO O MOTOR (ENGINE) 🚗
# O 'engine' é a peça que sabe falar com o arquivo do banco de dados.
#
# create_async_engine(url, echo):
# - url: O endereço do banco (ex: "sqlite+aiosqlite:///./db.sqlite3").
# - echo: Se True, printa todo SQL que ele executa no terminal. Ótimo pra debug!
#
if settings.DEV:
    engine = create_async_engine(settings.DATABASE_URL, echo=True)
else:
    engine = create_async_engine(settings.DATABASE_URL)

# ------------------------------------------------------------------------------
# 2. CRIANDO A FÁBRICA DE SESSÕES 🏭
# O 'engine' é pesado para criar. A 'session' é leve e descartável.
# Criamos uma 'fábrica' que gera sessões novas para cada requisição.
#
# async_sessionmaker(bind, expire_on_commit):
# - bind: Liga a fábrica ao motor que criamos acima.
# - expire_on_commit: (IMPORTANTE) Em Async, isso deve ser False.
#   Se fosse True, depois de salvar (commit), o objeto sumiria da memória e
#   o Python tentaria buscar no banco de novo, causando erro de "sessão fechada".
#
async_session_factory = async_sessionmaker(bind=engine, expire_on_commit=False)

# ------------------------------------------------------------------------------
# 3. DEPENDÊNCIA: GET DB (O Garçom de Sessões) 🤵
# O FastAPI usa isso para injetar o banco nas rotas.
#
# yield: Diferente do 'return', ele entrega a sessão mas CONTINUA rodando.
# Isso permite que, depois que a rota terminar, ele feche a sessão (no bloco 'async with').
#
async def get_db():
    async with async_session_factory() as session:
        yield session

#🔴 DESAFIO: ADAPTADOR DO USUÁRIO (O Tradutor)
#
# ANTES DE ESCREVER, ENTENDA AS FERRAMENTAS:
#
# 1. O que é 'Depends'? (O Garçom) 🤵
#    - Você não cria a conexão com banco com 'db = get_db()'.
#    - Você pede pro FastAPI: "Ei, me vê uma conexão aí".
#    - O 'Depends(get_db)' vai lá, roda a função get_db, pega o resultado e te entrega.
#
# 2. O que é 'SQLAlchemyUserDatabase'? (O Tradutor) 🗣️
#    - O sistema de login (FastAPI Users) é mimado. Ele não quer saber de SQL.
#    - Ele quer chamar métodos bonitinhos tipo 'user_db.create()' ou 'user_db.get_by_email()'.
#    - Essa classe 'SQLAlchemyUserDatabase' pega esses pedidos bonitinhos e TRADUZ
#      para comandos de banco (session.add, session.execute) usando o modelo 'User' que criamos.
#
# SEU OBJETIVO:
# Crie uma função que:
# 1. Pede uma session pro garçom (Depends).
# 2. Cria o tradutor usando essa session e o modelo User.
# 3. Entrega o tradutor pronto.
#
# 
# [ESCREVA AQUI EM BAIXO]
async def get_user_db(session: AsyncSession = Depends(get_db)):
    yield SQLAlchemyUserDatabase(session=session, user_table=User)
