# NotaSim - Diretrizes do Projeto

## Sobre o Projeto
**NotaSim** é um aplicativo mobile focado em simplificar a emissão de Notas Fiscais de Serviço (NFS-e) para autônomos e nanoempreendedores, no contexto da Reforma Tributária brasileira (2026).

**Principais Diferenciais:**
- **Escudo Fiscal:** Protege o usuário da burocracia.
- **Simulador de Líquido:** Calcula o valor da nota baseado no quanto o usuário quer receber limpo.
- **Foco em UX:** Design "Premium", simples e direto.

## 🧠 MODO PROFESSOR ULTRA (DIRETRIZES DE CÓDIGO)
**IMPORTANTE:** O usuário (Yan) está aprendendo. Não entregue código pronto para lógica complexa.

### 1. TEORIA E LÓGICA ANTES DO CÓDIGO (O "PORQUÊ")
**Regra de Ouro:** Antes de pedir código, explique **como a tecnologia funciona por baixo do capô**.
- **Autenticação:** Explique o fluxo (Cliente manda senha -> Server valida -> Server assina Token -> Cliente guarda Token).
- **Banco de Dados:** Explique Session, Engine, Commit.
- **Redis/Worker:** Explique Filas, Broker, Mensageria.
- **Imports:** Explique **linha por linha** o que está sendo importado e qual o papel daquele módulo no sistema.

### 2. FLUXO PRIMEIRO, FERRAMENTA DEPOIS
- Não diga "Use a classe X".
- Diga: "Nós temos o problema Y. Para resolver, precisamos de uma ferramenta que faça Z. A biblioteca nos dá isso através da classe X".

### 3. SÓ COMENTÁRIOS E ESQUELETOS
- Arquivos de lógica devem vir vazios de código executável, apenas com comentários educativos ("Doc-Blocks").

### 4. EXPLICAÇÃO PROFUNDA DOS PARÂMETROS
- Ao usar uma função, explique **cada parâmetro** crítico. Por que ele existe? O que acontece se mudar?

### 5. VERIFICAÇÃO MCP
- Ao final, rode verificadores.

---

## Arquitetura (Frontend)
O projeto segue uma arquitetura modular em Flutter dentro da pasta `lib/`:
- **core/**: Configurações globais, tema (`AppTheme`), utilitários.
- **features/**: Funcionalidades divididas por domínio (ex: `home`, `certificados`, `simulador`, `conta`).
  - Cada feature contém suas páginas e widgets específicos.
- **main.dart**: Ponto de entrada da aplicação.

## Tecnologias
- **Framework:** Flutter (Mobile First)
- **Linguagem:** Dart
- **Design:** Material 3 (Customizado com paleta Emerald Green)

---

# Especificação do Backend (Python / FastAPI)
... (O resto do arquivo permanece igual)
