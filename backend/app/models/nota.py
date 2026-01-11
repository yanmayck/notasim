# ==============================================================================
# 🎓 MODELO DE NOTA FISCAL (Já implementado)
# ==============================================================================
#
# --- DOCUMENTAÇÃO TÉCNICA ---
# Este arquivo define a tabela 'nota', que armazena as NFS-e emitidas.
#
# 1. Primary Key 'id':
#    - Usa UUID para segurança (impossível adivinhar IDs sequenciais).
#
# 2. Foreign Key 'user_id':
#    - Garante integridade referencial (Só existe nota se tiver dono).
#    - 'user.id' refere-se à tabela 'user', coluna 'id'.
#
# 3. Relacionamento 'user':
#    - Permite acessar o objeto User inteiro a partir da nota.
#    - Ex: minhanota.user.email
#
# 4. Tipagem com TYPE_CHECKING:
#    - Evita erros de Import Circular ao referenciar a classe User.
# ==============================================================================

# --- ÁREA DE IMPORTS ---
import uuid
from datetime import datetime, timezone
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Float, DateTime, ForeignKey
from app.db.base import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.user import User
# 1. Importe 'uuid' e 'datetime'
# 2. Do 'sqlalchemy.orm', importe 'Mapped', 'mapped_column', 'relationship'
# 3. Do 'sqlalchemy', importe 'String', 'Float', 'DateTime', 'ForeignKey'
# 4. Do 'app.db.base', importe 'Base'

# --- LÓGICA 1: A CLASSE NOTA ---
# Crie a classe 'Nota'.
class Nota(Base):

# Ela deve herdar de 'Base' (do SQLAlchemy).

    # --- TABELA ---
    # Defina __tablename__ = "nota"
    __tablename__ = "nota"
    # ---COLUNAS (DADOS) ---
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    # 1. id: Mapped[uuid.UUID] -> primary_key=True, default=uuid.uuid4
    tomador_nome:Mapped[str] = mapped_column(String(100))
    # 2. tomador_nome: Mapped[str] -> String(100)
    tomador_documento: Mapped[str] = mapped_column(String(20))
    # 3. tomador_documento: Mapped[str] -> String(20)
    valor: Mapped[float] = mapped_column(Float)
    # 4. valor: Mapped[float] -> Float
    descricao: Mapped[str] = mapped_column(String(255))
    # 5. descricao: Mapped[str] -> String(255)
    status: Mapped[str] = mapped_column(String, default="PENDENTE")
    # 6. status: Mapped[str] -> default="PENDENTE"
    criado_em: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))
    # 7. criado_em: Mapped[datetime] -> default=datetime.utcnow

    # --- RELACIONAMENTOS (O Vínculo) ---
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("user.id"))
    # 8. user_id: Mapped[uuid.UUID] -> ForeignKey("user.id")
    #    Isso cria a coluna física no banco que aponta pro usuário.
    user: Mapped["User"] = relationship(back_populates="notas")    
    # 9. (Opcional) user = relationship("User")
    #    Isso permite acessar 'nota.user' no código Python.
# ...