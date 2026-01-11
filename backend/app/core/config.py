# ==============================================================================
# 🎓 ARQUIVO: CONFIGURAÇÃO (Settings)
# ==============================================================================
#
# BIBLIOTECAS:
# - pydantic_settings: Uma extensão do Pydantic feita só pra ler variáveis de ambiente (.env).
# - BaseSettings: A classe mãe que sabe ler o arquivo .env sozinho.
# - SettingsConfigDict: Um dicionario especial pra configurar ONDE está o arquivo .env.

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # --------------------------------------------------------------------------
    # 1. DEFININDO VARIÁVEIS
    
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "NotaSim"
    
    # DATABASE_URL:
    # O endereço do banco. "sqlite+aiosqlite" significa:
    # - sqlite: O tipo do banco.
    # - aiosqlite: O driver (o motorista) que permite acesso ASSÍNCRONO (async/await).
    DATABASE_URL: str  = "sqlite+aiosqlite:///./db_dev.db"
    
    REDIS_URL: str = "redis://localhost:6379/0"
    
    DEV: bool = False

    # 🔴 DESAFIO: SEGURANÇA MÁXIMA
    # Precisamos de uma chave mestra para assinar os Tokens de Login (JWT).
    # Se alguém roubar essa chave, pode criar logins falsos!
    #
    # 1. Crie uma variável chamada 'SECRET_KEY'.
    # 2. Defina um valor padrão difícil (uma string aleatória).
    # Mãos à obra! 👇
    
    

    # --------------------------------------------------------------------------
    # 2. CONFIGURAÇÃO DA CLASSE (model_config)
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

# Instancia a classe pra gente usar 'settings.DATABASE_URL' no resto do código.
settings = Settings()
