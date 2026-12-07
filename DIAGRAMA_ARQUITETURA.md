# 🏛️ DIAGRAMA DE ARQUITETURA

## Fluxo de Requisições HTTP

```mermaid
graph TD
    A["👤 Usuário no Navegador"] -->|GET /login/| B["Django URL Dispatcher"]
    B -->|Busca rota em contas/urls.py| C["ViewLogin CBV"]
    C -->|Renderiza template| D["templates/auth/login.html"]
    D -->|Exibe formulário| A
    
    A -->|POST login + senha| B
    B -->|Valida com Django Auth| C
    C -->|✅ Credenciais OK?| E{"Válido?"}
    E -->|Sim| F["Cria Sessão HTTP"]
    E -->|Não| G["Retorna 400 + erro"]
    F -->|Redirect 302| H["ViewDashboard"]
    H -->|@login_required| I{"Autenticado?"}
    I -->|Sim| J["Renderiza Dashboard"]
    I -->|Não| K["Redirect para /login/"]
    
    style A fill:#a855f7
    style B fill:#8b5cf6
    style C fill:#7c3aed
    style H fill:#6366f1
    style J fill:#06b6d4
```

## Arquitetura em Camadas

```mermaid
graph LR
    UI["🎨 Camada de Apresentação<br/>HTML + Tailwind CSS<br/>+ HTMX"]
    VIEWS["🔍 Camada de Views<br/>LoginView<br/>LogoutView<br/>DashboardView"]
    FORMS["📋 Camada de Forms<br/>LoginForm<br/>PasswordResetForm"]
    MODELS["📊 Camada de Modelos<br/>Usuario<br/>@property eh_gerente"]
    AUTH["🔐 Camada de Autenticação<br/>Django Auth<br/>+ Decoradores Custom"]
    DB["💾 Banco de Dados<br/>SQLite (dev)<br/>PostgreSQL (prod)"]
    
    UI <-->|Renderiza| VIEWS
    VIEWS -->|Instancia| FORMS
    FORMS -->|Valida| MODELS
    VIEWS <-->|@login_required| AUTH
    MODELS <-->|CRUD| DB
    
    style UI fill:#a855f7,color:#fff
    style VIEWS fill:#8b5cf6,color:#fff
    style FORMS fill:#7c3aed,color:#fff
    style MODELS fill:#6366f1,color:#fff
    style AUTH fill:#0891b2,color:#fff
    style DB fill:#059669,color:#fff
```

## Estrutura de Autorização (Role-Based Access Control)

```mermaid
graph TD
    USER["👤 Usuario"]
    USER -->|perfil=GERENTE| GERENTE["Gerente"]
    USER -->|perfil=VENDEDOR| VENDEDOR["Vendedor"]
    USER -->|perfil=ESTOQUISTA| ESTOQUISTA["Estoquista"]
    
    GERENTE -->|@requer_gerente| DASHBOARD["Dashboard Completo"]
    GERENTE -->|@requer_gerente| VENDAS["Relatório de Vendas"]
    GERENTE -->|@requer_gerente| FINANCEIRO["Gestão Financeira"]
    
    VENDEDOR -->|@requer_vendedor| PDV["PDV (Ponto de Venda)"]
    VENDEDOR -->|Acesso Negado| DASHBOARD
    
    ESTOQUISTA -->|@requer_estoquista| ESTOQUE["Controle de Estoque"]
    ESTOQUISTA -->|Acesso Negado| FINANCEIRO
    
    style GERENTE fill:#06b6d4
    style VENDEDOR fill:#f59e0b
    style ESTOQUISTA fill:#8b5cf6
    style DASHBOARD fill:#10b981
    style PDV fill:#10b981
    style ESTOQUE fill:#10b981
```

## Fluxo de Dados - Login

```mermaid
sequenceDiagram
    participant CLIENT as Cliente (Browser)
    participant DJANGO as Django App
    participant DB as Banco de Dados
    participant SESSION as Sessão HTTP

    CLIENT->>DJANGO: GET /login/
    DJANGO->>CLIENT: Retorna HTML do formulário
    
    CLIENT->>DJANGO: POST /login/<br/>(username, password)
    
    DJANGO->>DB: Consulta Usuario.objects.get(username)
    DB->>DJANGO: Retorna Usuario object
    
    DJANGO->>DJANGO: check_password(password)
    
    alt Credenciais válidas
        DJANGO->>SESSION: create_session(user_id)
        SESSION->>CLIENT: Set-Cookie: sessionid=...
        DJANGO->>CLIENT: Redirect 302 → /dashboard/
    else Credenciais inválidas
        DJANGO->>CLIENT: Retorna 400 + mensagem de erro
    end
    
    CLIENT->>DJANGO: GET /dashboard/
    CLIENT-->>DJANGO: Cookie: sessionid=...
    
    DJANGO->>DJANGO: @login_required decorator
    DJANGO->>DJANGO: Verifica sessão
    
    DJANGO->>DB: Busca Usuario por session
    DB->>DJANGO: Retorna Usuario autenticado
    
    DJANGO->>CLIENT: Retorna Dashboard HTML
```

## Mapa de URLs

```mermaid
graph TD
    ROOT["http://localhost:8000/"]
    
    ROOT -->|admin/| ADMIN["Django Admin"]
    ROOT -->|contas:| CONTAS["app contas"]
    
    CONTAS -->|login/| LOGIN["ViewLogin - GET/POST"]
    CONTAS -->|logout/| LOGOUT["ViewLogout - POST"]
    CONTAS -->|recuperar-senha/| RESET["ViewRecuperacaoSenha - GET/POST"]
    CONTAS -->|recuperar-senha/concluida/| RESET_DONE["ViewRecuperacaoSenhaConcluida - GET"]
    CONTAS -->|recuperar-senha/&lt;token&gt;/| RESET_CONFIRM["ViewConfirmarRecuperacaoSenha - GET/POST"]
    CONTAS -->|recuperar-senha/completa/| RESET_COMPLETE["ViewRecuperacaoSenhaCompleta - GET"]
    CONTAS -->|dashboard/| DASHBOARD["ViewDashboard - GET"]
    
    LOGIN -->|@login_required| DASH_REDIR["Redirect /dashboard/"]
    LOGIN -->|GET| FORM["Exibe Formulário"]
    LOGIN -->|POST válido| DASH_REDIR
    LOGIN -->|POST inválido| FORM
    
    LOGOUT -->|POST| SESSION_CLEAR["Limpa Sessão"]
    SESSION_CLEAR -->|Redirect| LOGIN
    
    style ROOT fill:#a855f7
    style CONTAS fill:#8b5cf6
    style LOGIN fill:#7c3aed
    style LOGOUT fill:#7c3aed
    style DASHBOARD fill:#06b6d4
    style RESET fill:#f59e0b
```

## Componentes de UI - Liquid Glass

```mermaid
graph TD
    BASE["base.html<br/>Template Master"]
    
    BASE -->|Inclui| SIDEBAR["Sidebar<br/>- Logo GC<br/>- Menu navegação<br/>- Perfil usuário<br/>- Botão Sair"]
    
    BASE -->|Inclui| TOPBAR["Topbar<br/>- Título página<br/>- Data/Hora<br/>- Notificações (futuro)"]
    
    BASE -->|Inclui| MAIN["Main Container<br/>{% block content %}"]
    
    MAIN -->|Estende| LOGIN_PAGE["login.html<br/>Formulário"]
    MAIN -->|Estende| DASHBOARD_PAGE["dashboard/index.html<br/>Cards + Métricas"]
    MAIN -->|Estende| PASSWORD_RESET["password_reset.html<br/>Formulário"]
    
    SIDEBAR -->|Styled com| CSS["Liquid Glass CSS<br/>- backdrop-filter: blur<br/>- rgba colors<br/>- bordas sutis<br/>- sombras suaves"]
    
    CSS -->|Tailwind| TAILWIND["@apply classes<br/>p-4, rounded-lg<br/>hover:scale-105"]
    
    style BASE fill:#a855f7,color:#fff
    style SIDEBAR fill:#8b5cf6,color:#fff
    style TOPBAR fill:#8b5cf6,color:#fff
    style MAIN fill:#7c3aed,color:#fff
    style CSS fill:#06b6d4,color:#fff
    style TAILWIND fill:#10b981,color:#fff
```

## Ciclo de Teste

```mermaid
graph TD
    CODE["📝 Código Escrito"]
    CODE -->|pytest| TEST["🧪 Testes Executados"]
    
    TEST -->|17 testes| PASS{"Todos Passam?"}
    
    PASS -->|Não| DEBUG["🐛 Debug + Fix"]
    DEBUG -->|Novo código| CODE
    
    PASS -->|Sim| LINT["🧹 Ruff Check"]
    
    LINT -->|Erros?| FIX["Corrigir Linter"]
    FIX -->|ruff check --fix| CODE
    
    LINT -->|All checks passed!| COMMIT["✅ Git Commit"]
    
    COMMIT -->|tipo(escopo): desc| PUSH["📤 Git Push"]
    PUSH -->|origin/branch| PR["🔄 Pull Request"]
    PR -->|base: develop| MERGE["✨ Merge"]
    
    style CODE fill:#a855f7,color:#fff
    style TEST fill:#8b5cf6,color:#fff
    style PASS fill:#06b6d4,color:#fff
    style LINT fill:#f59e0b,color:#fff
    style COMMIT fill:#10b981,color:#fff
    style PUSH fill:#06b6d4,color:#fff
    style PR fill:#8b5cf6,color:#fff
    style MERGE fill:#059669,color:#fff
```

## Stack de Produção (Vercel + Neon)

```mermaid
graph LR
    USER["👤 Usuário"]
    
    USER -->|HTTPS| VERCEL["🚀 Vercel<br/>(Serverless)"]
    
    VERCEL -->|Python 3.14| DJANGO["Django<br/>6.1.3"]
    
    DJANGO -->|TCP| NEON["🗄️ Neon<br/>(PostgreSQL 16)"]
    
    DJANGO -->|Templates| CDN["📦 CDN<br/>Tailwind CSS"]
    
    VERCEL -->|Auto-deploy| GIT["🔀 GitHub<br/>main branch"]
    
    style USER fill:#a855f7,color:#fff
    style VERCEL fill:#000000,color:#fff
    style DJANGO fill:#092e20,color:#fff
    style NEON fill:#0066ff,color:#fff
    style CDN fill:#06b6d4,color:#fff
    style GIT fill:#333333,color:#fff
```

---

## 📊 Resumo da Arquitetura

| Componente | Descrição | Status |
|-----------|-----------|--------|
| **Backend** | Django 6.1 (CBV + FBV) | ✅ Pronto |
| **Frontend** | HTML + Tailwind + HTMX | ✅ Pronto |
| **Design** | Liquid Glass (Glassmorphism) | ✅ Implementado |
| **Banco de Dados** | PostgreSQL (prod) / SQLite (dev) | ✅ Pronto |
| **Autenticação** | Django Auth + Decoradores Custom | ✅ Pronto |
| **Autorização** | RBAC (3 perfis: Gerente, Vendedor, Estoquista) | ✅ Pronto |
| **Testes** | 17 testes (100% passando) | ✅ Pronto |
| **Linting** | Ruff (All checks passed!) | ✅ Pronto |
| **Deployment** | Vercel Serverless | ✅ Configurado |

---

Gerado em 07/12/2026 | SPRINT 1 ✅ CONCLUÍDA
