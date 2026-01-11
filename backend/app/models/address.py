# ==============================================================================
# 🎓 MODELO DE ENDEREÇO
# ==============================================================================
#
# --- CHECKLIST DE CORREÇÃO (IMPORTANTE) ---
# 1. Falta ID: Toda tabela precisa de um 'id' (Primary Key).
# 2. Falta Tabela: Defina __tablename__ = "address".
# 3. Falta Foreign Key: Você criou o 'relationship' (user), mas esqueceu a
#    coluna física 'user_id' que guarda o UUID do dono do endereço.
#
# --- DOCUMENTAÇÃO TÉCNICA ---
# Tabela satélite para guardar dados de localização do usuário.
# Relação 1-para-Muitos ou 1-para-1 com User.
# ==============================================================================

from sqlalchemy.orm import Mapped, mapped_column , relationship
from sqlalchemy import String, ForeignKey
from app.db.base import Base
from typing import TYPE_CHECKING
import uuid

if TYPE_CHECKING:
    from app.models.user import User


class Address(Base):
    # --- CORREÇÃO 1: NOME DA TABELA ---
    __tablename__ = "address"

    # --- CORREÇÃO 2: ID ---
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    # --- CAMPOS (JÁ ESTAVAM AQUI) ---
    rua: Mapped[str] = mapped_column(String(100), nullable=True)
    numero: Mapped[str] = mapped_column(String(10), nullable=True, default="S/N")
    cidade: Mapped[str] = mapped_column(String(50), nullable=True)
    estado: Mapped[str] = mapped_column(String(2), nullable=True) # UF (SP, RJ...)
    cep: Mapped[str] = mapped_column(String(9), nullable=True)
    
    # --- CORREÇÃO 3: COLUNA FÍSICA USER_ID ---
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("user.id"), unique=True)
    # unique=True força ser 1-para-1 (Um user só tem 1 endereço principal)

    # --- RELACIONAMENTO ---
    user: Mapped["User"] = relationship(back_populates="address")