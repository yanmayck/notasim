# ==============================================================================
# 🎓 ARQUIVO: LÓGICA DE NEGÓCIO (Service)
# ==============================================================================
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select 
from app.models.nota import Nota
from app.schemas.nota import NotaCreate
from app.worker.tasks import teste_worker
import uuid

# ------------------------------------------------------------------------------
# 🟢 CRIAR NOTA: ENTENDENDO O FLUXO SQL
#
# create_nota_services(db, nota_in, user_id):
#
async def create_nota_services(db: AsyncSession, nota_in: NotaCreate, user_id: uuid.UUID):
    # 1. Instanciar o Modelo:
    # Nota(**...): O '**' desempacota o dicionário do Pydantic (nota_in).
    # É igual a fazer: Nota(valor=100, descricao="Teste", ...)
    db_nota = Nota(**nota_in.model_dump(), user_id=user_id)
    
    # 2. db.add(db_nota):
    # Avisa a sessão: "Olha, tem esse objeto novo aqui pra salvar".
    # Ainda NÃO mandou pro banco (está na memória, "pending").
    db.add(db_nota)
    
    # 3. await db.commit():
    # Agora sim! Ele gera o SQL "INSERT INTO..." e manda pro banco.
    # Salva de verdade.
    await db.commit()
    
    # 4. await db.refresh(db_nota):
    # Por que isso? Porque o ID e a data de criação são gerados PELO BANCO.
    # O Python não sabe qual ID foi criado. O 'refresh' vai lá no banco,
    # lê o registro recém-criado e atualiza a variável 'db_nota' com o ID novo.
    await db.refresh(db_nota)
    
    # 5. Celery (.apply_async):
    # - kwargs: Passamos os argumentos nomeados pra tarefa.
    # - Por que não chamar direto? Porque queremos liberar o usuário IMEDIATAMENTE.
    #   O Celery vai rodar isso em outro processo, sem travar o app.
    teste_worker.apply_async(kwargs={"nome": "Nota Fiscal"}) # type: ignore
    
    return db_nota


# ------------------------------------------------------------------------------
# 🔵 LISTAR NOTAS: ENTENDENDO O SELECT
#
async def listar_notas_services(db: AsyncSession):
    # 1. select(Nota):
    # Cria a "pergunta" SQL: "SELECT * FROM nota".
    # Não executa nada ainda, só monta a frase.
    query = select(Nota)
    
    # 2. await db.execute(query):
    # Manda a pergunta pro banco e recebe uma caixa de resultados (Result).
    result = await db.execute(query)
    
    # 3. result.scalars().all():
    # - scalars(): O SQLAlchemy normalmente retorna linhas tipo (Nota, ), (Nota, )...
    #   O scalars() "descasca" essa linha e pega só o objeto Nota de dentro.
    # - all(): Pega TODOS os resultados de uma vez e transforma numa lista do Python.
    return result.scalars().all()
