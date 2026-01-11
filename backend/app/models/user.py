# ==============================================================================
# 🎓 ARQUIVO: MODELO DE USUÁRIO (A Tabela)
# ==============================================================================
#
# BIBLIOTECAS:
# - Mapped: (Novo no SQLAlchemy 2.0) Diz pro Python "Isso aqui é uma coluna no banco".
#   Ajuda o editor (VS Code) a saber que tipo de dado tem ali dentro.
# - mapped_column: Configurações detalhadas da coluna (Tamanho, Obrigatório, Chave Primária).
# - relationship: Define a conexão mágica com outra tabela. Não cria coluna no banco,
#   mas permite fazer 'user.notas' e receber uma lista.
# - String, FLOAT: Tipos de dados SQL genéricos.

from fastapi_users.db import SQLAlchemyBaseUserTableUUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, FLOAT
from app.db.base import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.nota import Nota
    from app.models.address import Address

# ------------------------------------------------------------------------------
# A CLASSE USER
# Herança Múltipla:
# 1. SQLAlchemyBaseUserTableUUID: Uma classe pronta do FastAPI Users.
#    Ela já traz prontos: id (UUID), email, hashedPassword, isActive, isSuperuser.
# 2. Base: Nossa classe mãe (app.db.base) que conecta isso tudo ao create_all do main.py.

class User(SQLAlchemyBaseUserTableUUID, Base):
    __tablename__ = "user"  # O nome real da tabela no SQLite/Postgres
    
    # --------------------------------------------------------------------------
    # COLUNAS PERSONALIZADAS
    
    # Mapped[str]: "Essa variável 'nome' vai ser uma string no Python"
    # mapped_column(String, nullable=False): "No banco, vai ser VARCHAR e NÃO pode ser vazio".
    nome: Mapped[str] = mapped_column(String, nullable=False)
    
    # String(20): Limita o tamanho no banco para 20 caracteres (bom pra CPF/CNPJ).
    documento: Mapped[str] = mapped_column(String(20))
    
    # default="NANO": Se ninguém mandar valor, preenche com "NANO" automático.
    regime: Mapped[str] = mapped_column(String(10), default="NANO")
    
    # FLOAT: Tipo numérico com casas decimais.
    faturamento_acumulado_12m: Mapped[float] = mapped_column(FLOAT, default=0.00)
    
    # --------------------------------------------------------------------------
    # RELACIONAMENTOS (A Mágica do ORM)
    
    # notas: Mapped[list["Nota"]]:
    # - Diz: "A variável 'notas' vai me dar uma LISTA de objetos 'Nota'".
    #
    # relationship(back_populates="user"):
    # - Diz: "Se alguém perguntar, essas notas pertencem a mim".
    # - O 'back_populates' tem que ser igualzinho ao nome da variável na outra tabela (Nota.user).
    # - Isso permite fazer: 'usuario.notas' -> Retorna todas as notas dele.
    notas: Mapped[list["Nota"]] = relationship(back_populates="user")
    
    address: Mapped["Address"] = relationship(back_populates="user")