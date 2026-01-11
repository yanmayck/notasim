# ==============================================================================
# 🎓 SCHEMAS DE ENDEREÇO
# ==============================================================================
from pydantic import BaseModel, ConfigDict
import uuid
# --- EXPLICAÇÃO ---
# Este arquivo define como os dados do endereço entram e saem da API.
# Ele será usado DENTRO do schema do Usuário (aninhado).

# --- IMPORTS ---
# from pydantic import BaseModel, ConfigDict
# import uuid
class AddressBase(BaseModel):
    rua: str
    numero: str | None = None
    cidade: str
    estado: str
    cep: str
# --- INSTRUÇÕES: ADDRESS BASE ---
# 1. Crie 'class AddressBase(BaseModel)'.
# 2. Liste os campos comuns: rua, numero, cidade, estado, cep.
class AddressCreate(AddressBase):
    pass
# --- INSTRUÇÕES: ADDRESS CREATE ---
# 1. 'class AddressCreate(AddressBase)'.
# 2. Pode ser pass.
class AddressRead(AddressBase):
    id: uuid.UUID
    
    model_config = ConfigDict(from_attributes=True)
# --- INSTRUÇÕES: ADDRESS READ ---
# 1. 'class AddressRead(AddressBase)'.
# 2. Adicione 'id: uuid.UUID'.
# 3. model_config = ConfigDict(from_attributes=True).
