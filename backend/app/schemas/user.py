# ==============================================================================
# 🎓 AULA: SCHEMAS DE USUÁRIO
# ==============================================================================
import uuid
from fastapi_users import schemas
from pydantic import ConfigDict, field_validator
from validate_docbr import CPF, CNPJ
from app.schemas.address import AddressRead, AddressCreate
import re

# ------------------------------------------------------------------------------
#
# 🟡 EXERCÍCIO 1: O LEITOR (UserRead)
class UserRead(schemas.BaseUser[uuid.UUID]):
    nome: str
    documento: str
    regime: str
    faturamento_acumulado_12m: float
    address: AddressRead | None = None

    model_config = ConfigDict(from_attributes=True)

    
# ------------------------------------------------------------------------------
#
# 🟢 EXERCÍCIO 2: O CRIADOR (UserCreate)
class UserCreate(schemas.BaseUserCreate):
    nome: str
    documento: str
    address: AddressCreate | None = None

    # CORREÇÃO DO PROFESSOR:
    # 1. @classmethod é necessário porque validamos o campo antes da instância existir.
    # 2. 'cls' é o padrão para métodos de classe (não clv).
    # 3. Nome da função: 'validar_documento' (mais descritivo).
    
    @field_validator("documento")
    @classmethod
    def validar_documento(cls, v):
        doc_limpo = re.sub(r'\D', '', v) # Remove tudo que não é dígito
        
        # Lógica de Seleção do Validador
        if len(doc_limpo) == 11:
            validador = CPF()
        elif len(doc_limpo) == 14:
            validador = CNPJ()
        else:
            raise ValueError('O documento deve ter 11 (CPF) ou 14 (CNPJ) dígitos.')
            
        # Validação Matemática
        if not validador.validate(doc_limpo):
            raise ValueError('CPF ou CNPJ inválido.')
            
        return doc_limpo


# ------------------------------------------------------------------------------
#
# � EXERCÍCIO 3: O ATUALIZADOR (UserUpdate)
class UserUpdate(schemas.BaseUserUpdate):
    nome: str | None = None
    documento: str | None = None
    address: AddressCreate | None = None