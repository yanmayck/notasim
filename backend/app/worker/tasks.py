# ==============================================================================
# 🎓 AULA: TASKS (As Missões)
# ==============================================================================
#
# O QUE É ISSO?
# Aqui escrevemos as funções Python que queremos rodar em SEGUNDO PLANO.
# Elas não travam o site. O usuário clica "Emitir" e o site responde "OK",
# mas essa função continua rodando aqui no Worker por 10 segundos.
#
# FERRAMENTAS:
from app.worker.celery_app import celery_app
import time

# ------------------------------------------------------------------------------
# 🟢 COMO CRIAR UMA TAREFA?
#
# Usamos o decorador @celery_app.task
# Isso avisa o Celery: "Ei, essa função pode ser despachada pro Redis!".

@celery_app.task
def teste_worker(nome: str):
    """
    Apenas para testar se o worker está vivo.
    Ela finge que trabalha por 5 segundos.
    """
    print(f"👷 Iniciando trabalho para {nome}...")
    time.sleep(5) # Finge que está fazendo algo pesado (Simula lentidão da SEFAZ)
    print(f"✅ Trabalho finalizado para {nome}!")
    return f"Olá {nome}, sua tarefa foi concluída!"


# ------------------------------------------------------------------------------
# 🟡 TAREFA REAL (FUTURO)
#
# @celery_app.task
# def emitir_nota_sefaz(nota_id: str):
#     # IMPORTANTE: Importar services DENTRO da função.
#     # Se importar lá em cima, dá erro de ciclo (Service -> Worker -> Service).
#     from app.services.nota_service import NotaService
#     
#     service = NotaService()
#     service.enviar_xml_prefeitura(nota_id)
#     return "Nota Emitida"
