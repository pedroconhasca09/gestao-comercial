# 🚀 COMO RODAR O PROJETO GESTÃO COMERCIAL

**Data:** 07 de Dezembro de 2026  
**Versão:** SPRINT 1 ✅  
**Ambiente:** Windows/PowerShell

---

## 📋 Pré-requisitos

✅ **Python 3.14** instalado  
✅ **Git** instalado  
✅ **PowerShell** (Windows)  
✅ Repositório clonado em `C:\Users\Pedro Conhasca\repositorios_pedro\gestao-comercial`

---

## 🛠️ SETUP INICIAL (Primeira Vez)

### Passo 1: Criar Virtual Environment

```powershell
cd C:\Users\Pedro Conhasca\repositorios_pedro\gestao-comercial
python -m venv .venv
```

### Passo 2: Ativar Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

**Resultado esperado:**
```
(.venv) PS C:\Users\...\gestao-comercial>
```

### Passo 3: Instalar Dependências

```powershell
pip install -r requirements.txt
```

**Tempo esperado:** 2-5 minutos

### Passo 4: Executar Migrações

```powershell
python manage.py migrate
```

**Resultado esperado:**
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, contas, sessions
Running migrations:
  Applying contas.0001_initial... OK
```

### Passo 5: Criar Usuário de Teste

```powershell
python manage.py createsuperuser
# Ou usar o script Python fornecido
python -c "
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()
from apps.contas.models import Usuario
Usuario.objects.get_or_create(
    username='gerente_demo',
    defaults={'email': 'gerente@demo.com', 'perfil': 'GERENTE'}
)
# Set password manualmente se necessário
user = Usuario.objects.get(username='gerente_demo')
user.set_password('senha123')
user.save()
print('Usuário gerente_demo criado com sucesso!')
"
```

**Resultado:** Usuário `gerente_demo` com senha `senha123` pronto para usar

---

## ▶️ RODAR O SERVIDOR (Desenvolvimento)

### Passo 1: Ativar Virtual Environment (se não estiver ativo)

```powershell
.\.venv\Scripts\Activate.ps1
```

### Passo 2: Iniciar Servidor Django

```powershell
python manage.py runserver
```

**Resultado esperado:**
```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
December 07, 2026 - 18:30:38
Django version 6.1.3, using settings 'config.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Passo 3: Acessar Aplicação

Abra o navegador em:
- 🏠 **Home/Dashboard:** `http://localhost:8000/dashboard/`
- 🔑 **Login:** `http://localhost:8000/login/`
- 🔓 **Admin Django:** `http://localhost:8000/admin/`

---

## 🧪 RODAR TESTES

### Executar Todos os Testes

```powershell
pytest
```

**Resultado esperado:**
```
======================== 17 PASSED ========================
```

### Executar Testes Específicos

```powershell
# Testes de login
pytest apps/contas/tests.py::TestViewLogin -v

# Testes de dashboard
pytest apps/contas/tests.py::TestViewDashboard -v

# Testes com output detalhado
pytest apps/contas/tests.py -v --tb=short
```

### Executar com Coverage

```powershell
pytest --cov=apps.contas --cov-report=html
```

---

## 🧹 LINTING E FORMATAÇÃO

### Executar Ruff Check

```powershell
ruff check .
```

**Resultado esperado:**
```
All checks passed!
```

### Corrigir Automaticamente

```powershell
ruff check --fix .
```

---

## 🌐 ACESSAR COM CREDENCIAIS

### Login - Usuário Gerente

```
URL: http://localhost:8000/login/
Username: gerente_demo
Senha: senha123
```

**Resultado:** Redirect para `/dashboard/` com dashboard carregado

### Logout

Clique em **🚪 Sair** na sidebar ou acesse:
```
POST http://localhost:8000/logout/
```

### Recuperar Senha

```
URL: http://localhost:8000/recuperar-senha/
Email: gerente@demo.com (ou qualquer email registrado)
```

**Resultado:** Email com link de redefinição (console em desenvolvimento)

---

## 🗄️ BANCO DE DADOS

### Ver Usuários Registrados

```powershell
python manage.py shell

# Dentro do shell
from apps.contas.models import Usuario
users = Usuario.objects.all()
for user in users:
    print(f"{user.username} - {user.perfil}")
```

### Resetar Banco de Dados (CUIDADO!)

```powershell
# Deletar db.sqlite3
rm db.sqlite3

# Recriar migrações
python manage.py migrate

# Criar novo usuário
python manage.py createsuperuser
```

---

## 🔒 VARIÁVEIS DE AMBIENTE

### Arquivo `.env` (Desenvolvimento)

```bash
# Database (SQLite para dev, PostgreSQL para prod)
DATABASE_URL=sqlite:///db.sqlite3

# Email (console para dev)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend

# Segurança
DEBUG=True
SECRET_KEY=your-secret-key-here-change-in-production
ALLOWED_HOSTS=localhost,127.0.0.1

# CSRF
CSRF_TRUSTED_ORIGINS=http://localhost:8000
```

### Arquivo `.env` (Produção - Vercel)

```bash
# Database (PostgreSQL - Neon)
DATABASE_URL=postgresql://user:pass@neon.host/database

# Email (SMTP)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=seu-email@gmail.com
EMAIL_HOST_PASSWORD=sua-senha-app

# Segurança
DEBUG=False
SECRET_KEY=seu-secret-key-seguro
ALLOWED_HOSTS=seu-dominio.vercel.app

# CSRF
CSRF_TRUSTED_ORIGINS=https://seu-dominio.vercel.app
```

---

## 🐳 RODAR COM DOCKER (Opcional)

### Dockerfile fornecido? Sim! ✅

```bash
# Construir imagem
docker build -t gestao-comercial .

# Rodar container
docker run -p 8000:8000 gestao-comercial
```

### Docker Compose com PostgreSQL

```bash
# Iniciar serviços (Django + PostgreSQL)
docker-compose up

# Url: http://localhost:8000
```

---

## 🚨 TROUBLESHOOTING

### Erro: "ModuleNotFoundError: No module named 'django'"

**Solução:**
```powershell
# Reativar venv
.\.venv\Scripts\Activate.ps1

# Reinstalar dependências
pip install -r requirements.txt
```

### Erro: "Port 8000 already in use"

**Solução:**
```powershell
# Usar porta diferente
python manage.py runserver 8001

# Ou matar processo anterior
Get-Process | Where-Object {$_.Name -eq "python"} | Stop-Process
```

### Erro: "django.db.utils.OperationalError"

**Solução:**
```powershell
# Executar migrações
python manage.py migrate

# Ou resetar banco
rm db.sqlite3
python manage.py migrate
```

### Erro: "No static files found"

**Solução:**
```powershell
# Coletar arquivos estáticos
python manage.py collectstatic --noinput

# Tailwind carrega via CDN, então não é crítico em dev
```

---

## 📊 ESTRUTURA DE TESTES

### Arquivo de Testes: `apps/contas/tests.py`

```python
# Executar teste específico
pytest apps/contas/tests.py::TestViewLogin::test_login_com_credenciais_validas -v

# Executar com print statements
pytest apps/contas/tests.py -s

# Executar com debugger
pytest apps/contas/tests.py --pdb
```

---

## 🔄 WORKFLOW GITFLOW

### Criar Feature Branch

```powershell
git checkout develop
git pull origin develop
git checkout -b feat/sua-feature
```

### Fazer Commits Atômicos

```powershell
# Adicionar arquivos
git add apps/contas/views.py

# Commit com mensagem semântica
git commit -m "feat(auth): implementa autenticacao"

# Push
git push -u origin feat/sua-feature
```

### Criar Pull Request

```
GitHub → Pull Requests → New Pull Request
Base: develop
Compare: feat/sua-feature
```

---

## 📚 DOCUMENTAÇÃO DO PROJETO

| Arquivo | Conteúdo |
|---------|----------|
| `SPRINT_1_RESUMO.md` | Resumo executivo |
| `SPRINT_1_CONCLUSAO.md` | Detalhes técnicos completos |
| `ANALISE_VISUAL.md` | Análise visual do design |
| `DIAGRAMA_ARQUITETURA.md` | Diagramas Mermaid |
| `VISUALIZACAO_COMPLETA.md` | Demonstração ao vivo |
| `COMO_RODAR_PROJETO.md` | Este arquivo |
| `README.md` | Documentação geral |

---

## 🎯 URLS IMPORTANTES

| URL | Descrição |
|-----|-----------|
| `http://localhost:8000/` | Redirect para dashboard |
| `http://localhost:8000/login/` | Tela de login |
| `http://localhost:8000/dashboard/` | Dashboard (protegido) |
| `http://localhost:8000/recuperar-senha/` | Recuperação de senha |
| `http://localhost:8000/logout/` | Logout (POST) |
| `http://localhost:8000/admin/` | Admin Django |

---

## ✅ CHECKLIST DE INICIALIZAÇÃO

```
□ Python 3.14 instalado
□ Repositório clonado
□ Virtual environment criado (.venv)
□ Dependências instaladas (requirements.txt)
□ Migrações executadas (python manage.py migrate)
□ Usuário de teste criado (gerente_demo / senha123)
□ Servidor iniciado (python manage.py runserver)
□ Testes passando (pytest - 17/17)
□ Ruff check passando (ruff check .)
□ Login funcionando (http://localhost:8000/login/)
□ Dashboard acessível (http://localhost:8000/dashboard/)
□ Recuperação de senha operacional
```

---

## 🎓 PRÓXIMOS PASSOS

1. ✅ Rodar o projeto localmente
2. 🧪 Executar testes
3. 🔍 Explorar código-fonte
4. 🚀 Começar SPRINT 2
5. 📝 Adicionar novas features

---

**Última atualização:** 07/12/2026  
**Versão:** SPRINT 1 ✅  
**Status:** 100% Funcional

**Dúvidas?** Consulte a documentação em `docs/` ou abra uma issue no GitHub! 🚀
