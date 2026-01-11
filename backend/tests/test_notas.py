# ==============================================================================
# 🎓 TESTES DE INTEGRAÇÃO (Notas)
# ==============================================================================

# --- CONCEITO: AAA ---
# Todo teste segue o padrão AAA:
# 1. Arrange (Arrumar a casa).
# 2. Act (Agir/Executar).
# 3. Assert (Conferir resultado).

# --- INSTRUÇÕES: TESTE DE CRIAR NOTA ---
# 1. Use '@pytest.mark.asyncio' (pois nossa API é async).
# 2. Receba a fixture 'client'.

    # --- ARRANGE ---
    # Crie um dicionário com dados válidos de nota.
    
    # --- ACT ---
    # Faço o POST: 'resp = await client.post("/api/v1/notas/", json=dados)'.
    
    # --- ASSERT ---
    # Confira se resp.status_code == 201.
    # Confira se resp.json()["valor"] é igual ao enviado.
    # Confira se tem "id" na resposta.
