# ==============================================================================
# 🎓 ARQUIVO: CELERY APP (O Gerente dos Trabalhadores)
# ==============================================================================
#
# BIBLIOTECAS:
# - Celery: Uma biblioteca de "Fila de Tarefas". Permite rodar código pesado em outro lugar
#   (outro processo ou outro servidor), pra não travar o FastAPI.

from celery import Celery
from app.core.config import settings

# ------------------------------------------------------------------------------
# 1. CRIANDO A INSTÂNCIA DO CELERY
#
# Celery("nome_do_app", broker=..., backend=...):
# - "worker": O nome interno desse worker.
# - broker: O endereço da FILA (Redis). É onde o FastAPI deixa os recados.
# - backend: O endereço de RESULTADOS (Redis). É onde o Worker coloca a resposta (sucesso/falha).

celery_app = Celery(
    "worker",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL
)

# ------------------------------------------------------------------------------
# 2. CONFIGURAÇÕES EXTRAS (conf.update)
#
# - task_serializer='json': Transforma os dados da função (resumo, valor) em JSON antes de mandar pra fila.
#   É mais seguro que 'pickle'.
# - accept_content=['json']: Só aceita tarefas que venham em JSON.
# - result_serializer='json': A resposta também vai em JSON.
# - timezone='America/Sao_Paulo': O horário que ele usa pra agendar tarefas.
# - enable_utc=True: Internamente usa UTC pra não dar confusão de fuso horário.

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="America/Sao_Paulo",
    enable_utc=True,
)

# ------------------------------------------------------------------------------
# 3. AUTODISCOVER (Detector Automático)
#
# celery_app.autodiscover_tasks(['app.worker.tasks']):
# O Celery precisa saber ONDE estão as funções com @task.
# Esse comando diz: "Vai lá na pasta 'app/worker/tasks.py' e acha as tarefas pra mim".
# Se não fizer isso, o worker liga mas não sabe fazer nada.

celery_app.autodiscover_tasks(['app.worker.tasks'])
