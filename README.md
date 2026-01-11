# NotaSim App

Bem-vindo ao repositório do **NotaSim**, o aplicativo definitivo para emissão de NFS-e facilitada para a Reforma Tributária 2026.

## 📱 Funcionalidades
- **Emissão Simplificada:** Foco total no Nanoempreendedor com "Escudo Fiscal".
- **Simulador Inteligente:** Cálculo reverso (Líquido -> Bruto) com Split Payment.
- **Gestão Completa:** Histórico, Certificado A1 e Automação Mensal.
- **Visual Premium:** UX focado em agilidade e clareza.

## 🛠️ Tecnologias
- **Frontend:** Flutter (Mobile First)
- **Backend (Previsto):** Python / FastAPI

## 📚 Documentação da API

O Frontend foi construído esperando uma API RESTful robusta. A especificação completa das rotas (contrato) pode ser encontrada na pasta de documentação:

👉 **[Ver Documentação Completa da API (API_ROUTES.md)](docs/API_ROUTES.md)**

### Resumo das Rotas Principais
- **Auth:** `/auth/login`, `/auth/register`
- **User:** `/users/me` (Retorna flag `is_nano`)
- **Invoices:** `/invoices/issue`, `/invoices` (Histórico)
- **Certificates:** `/certificates/upload`

## 🚀 Como Rodar (Dev)
1. Clone o repo.
2. `flutter pub get`
3. `flutter run`

> **Nota:** Certifique-se de configurar o arquivo `.env` (se houver) com a URL da API backend.
