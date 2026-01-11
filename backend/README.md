# NotaSim Backend (FastAPI)

Este diretório contém a API do sistema, rodando com **FastAPI** e gerenciado pelo **uv**.

## Estrutura
- `main.py`: Ponto de entrada da aplicação.
- `pyproject.toml`: Gerenciamento de dependências.

## Como Rodar (Desenvolvimento)

Certifique-se de ter o [uv](https://github.com/astral-sh/uv) instalado.

1. **Instalar dependências (automático no primeiro run):**
   ```powershell
   uv sync
   ```

2. **Rodar o servidor:**
   ```powershell
   uv run uvicorn main:app --reload
   ```

## Stack Tecnológico
- **Framework:** FastAPI
- **Servidor:** Uvicorn
- **Admin:** SQLAdmin
- **Banco:** SQLAlchemy + aiosqlite (Dev)
