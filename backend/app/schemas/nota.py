# ==============================================================================
# 🎓 SCHEMAS DE NOTA FISCAL
# ==============================================================================
from pydantic import BaseModel, ConfigDict
from datetime import datetime
import uuid
# --- EXPLICAÇÃO DOS IMPORTS ---
# 1. pydantic: 'BaseModel' (A base de tudo), 'ConfigDict' (Configuração).
# 2. datetime: 'datetime' (Para data de criação).
# 3. uuid: 'UUID' (Para IDs).
# ------------------------------------------------------------------------------
# ...

class NotaBase(BaseModel):
    valor: float
    descricao: str
    tomador_nome: str
    tomador_documento: str
# --- INSTRUÇÕES: CLASSE BASE (NotaBase) ---
# 1. Crie 'class NotaBase(BaseModel)'.
# 2. Coloque campos comuns: valor, descricao, tomador_nome, tomador_documento.
# 3. Evita repetir código na Create e Read.
class NotaCreate(NotaBase):
    pass 
# --- INSTRUÇÕES: INPUT (NotaCreate) ---
# 1. Crie 'class NotaCreate(NotaBase)'.
# 2. Pode deixar vazio ('pass') se não tiver campos especiais só para criação.
# 3. Exemplo de campo especial: "aceito_termos: bool".

# --- INSTRUÇÕES: OUTPUT (NotaRead) ---
class NotaRead(NotaBase):
    id: uuid.UUID
    status: str
    criado_em: datetime
    user_id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)
# 1. Crie 'class NotaRead(NotaBase)'.
# 2. Adicione campos gerados pelo sistema:
#    - id (UUID), status (str), criado_em (datetime), user_id (UUID).
# 3. IMPORTANTE: 'model_config = ConfigDict(from_attributes=True)'.
#    -> Sem isso, a API dá erro 500 ao tentar ler o banco.
