# ==============================================================================
# 🎓 CONFIGURAÇÃO DE TESTES (Fixtures)
# ==============================================================================

# --- CONCEITO: FIXTURE ---
# Fixtures são "preparações" que rodam antes de cada teste.
# Ex: Criar banco, Criar usuário, Conectar cliente.
# O pytest gerencia isso pra você.

# --- INSTRUÇÕES: DB SESSION (Fixture) ---
# 1. Crie uma engine SQLite em memória (ram). É super rápido.
# 2. Crie todas as tabelas (Base.metadata.create_all).
# 3. Entregue a sessão (yield session).
# 4. Destrua as tabelas depois (Base.metadata.drop_all).
# -> Isso garante que um teste não suje o banco do outro.

# --- INSTRUÇÕES: CLIENT (Fixture) ---
# 1. Crie um 'AsyncClient' do pacote 'httpx'.
# 2. O SEGREDO: app.dependency_overrides[get_db] = override_get_db.
#    -> Isso faz o FastAPI usar o nosso banco de memória falso, e não o banco real.
#    -> Essencial para não deletar dados de produção rodando testes!
