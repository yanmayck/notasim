# Documentação da API Backend - NotaSim

Este documento descreve as rotas (endpoints) que o Frontend do app NotaSim espera que o Backend forneça.

**Base URL:** `https://api.notasim.com.br/v1` (Exemplo)

---

## 🔐 Autenticação (Auth)

### `POST /auth/register`
Cria uma nova conta de usuário.
- **Request (JSON):**
  ```json
  {
    "name": "Yan Dev",
    "email": "yan@dev.com",
    "password": "senha_segura",
    "documento": "12345678900" // CPF ou CNPJ
  }
  ```
- **Response (201 Created):**
  ```json
  {
    "id": "uuid-user-123",
    "message": "User created successfully"
  }
  ```

### `POST /auth/login`
Autentica o usuário e retorna o token JWT.
- **Request:**
  ```json
  {
    "email": "yan@dev.com",
    "password": "senha_segura"
  }
  ```
- **Response (200 OK):**
  ```json
  {
    "access_token": "eyJhbGcV...",
    "token_type": "bearer",
    "expires_in": 3600
  }
  ```

---

## 👤 Perfil do Usuário

### `GET /users/me`
Retorna os dados do usuário logado. **Essencial para verificar o status Nano.**
- **Headers:** `Authorization: Bearer <token>`
- **Response:**
  ```json
  {
    "id": "uuid",
    "name": "Yan Dev",
    "email": "yan@dev.com",
    "documento": "12345678900",
    "regime": "NANO", // "NANO" ou "NORMAL" (Determina isenção de IBS/CBS)
    "faturamento_acumulado_12m": 35000.00,
    "address": {
      "street": "Rua das Flores",
      "number": "123",
      "city": "Goiânia",
      "state": "GO",
      "zip": "74000-000"
    }
  }
  ```

### `PUT /users/me`
Atualiza dados cadastrais.
- **Request:**
  ```json
  {
    "name": "Yan Dev Ltda",
    "address": { ... }
  }
  ```

---

## 📜 Emissão de Notas (NFS-e)

### `POST /invoices/issue`
Emite uma nova Nota Fiscal de Serviço.
- **Request:**
  ```json
  {
    "tomador": {
      "documento": "98765432100", // CPF/CNPJ do cliente
      "name": "Cliente Exemplo" // Opcional se já tiver cadastro
    },
    "service": {
      "description": "Desenvolvimento de Software",
      "amount": 1000.00,
      "service_code": "1.07" // Código LC 116 (Suporte técnico, etc)
    },
    "split_payment": true // Se o app calculou split, pode enviar flag
  }
  ```
- **Response (200 OK):**
  ```json
  {
    "invoice_id": "nf-123456",
    "status": "PROCESSING", // A nota entra em fila para assinatura
    "protocol": "PROTO-2026-999"
  }
  ```

### `GET /invoices`
Lista o histórico de notas.
- **Query Params:** `?page=1&limit=20&status=AUTHORIZED`
- **Response:**
  ```json
  [
    {
      "id": "nf-123",
      "number": "20260001",
      "tomador_name": "Cliente Exemplo",
      "amount": 1000.00,
      "status": "AUTHORIZED", // AUTHORIZED, CANCELED, PROCESSING
      "issued_at": "2026-12-27T10:00:00Z",
      "pdf_url": "https://...",
      "xml_url": "https://..."
    }
  ]
  ```

---

## 🔑 Certificado Digital

### `POST /certificates/upload`
Envia o arquivo .pfx (PKCS#12) do certificado A1.
- **Content-Type:** `multipart/form-data`
- **Form Fields:**
  - `file`: (Binary file .pfx)
  - `password`: "1234"
- **Response:**
  ```json
  {
    "status": "VALID",
    "expiration_date": "2027-12-31"
  }
  ```

---

## ⚙️ Configurações / Automação

### `GET /settings/automation`
Lê configurações de emissão automática.
- **Response:**
  ```json
  {
    "auto_emission_day": 5, // Dia do mês
    "emit_on_payment_trigger": true,
    "send_reminders": true
  }
  ```

### `PUT /settings/automation`
Atualiza regras de automação.
