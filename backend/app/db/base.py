# ==============================================================================
# 🎓 BASE MODEL (Stack Power: Alembic Migrations)
# ==============================================================================
# from sqlalchemy.orm import DeclarativeBase (Novo jeito do SQLAlchemy 2.0)
from sqlalchemy.orm import DeclarativeBase

# --- INSTRUÇÕES: CLASSE BASE ---
# CORREÇÃO DO PROFESSOR:
# O jeito antigo era 'Base = declarative_base()'.
# O jeito moderno (2.0) que habilita o 'Mapped[]' bonitão é herdar de 'DeclarativeBase'.

class Base(DeclarativeBase):
    """Base class for all ORM models."""
    pass

# 🔮 FUTURO DA STACK: ALEMBIC 🔮
# O Alembic olha para esta classe 'Base'.
# Ele vê tudo que herda dela (User, Nota, Address).
# E compara com o Banco de Dados.
