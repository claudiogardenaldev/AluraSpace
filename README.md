# 🚀 AluraSpace - Django Project

Um projeto **Django** desenvolvido durante o curso da Alura para explorar os principais conceitos do framework web mais popular do Python.

## ✨ Sobre Django

**Django** é um framework web Python de alto nível que incentiva desenvolvimento rápido e design limpo. Neste projeto você encontrará exemplos práticos de:

- 📦 Models e ORM do Django
- 🎨 Templates HTML com Django Template Language
- 🔐 Autenticação e Permissões
- 🗂️ Migrations e Gerenciamento de Banco de Dados
- 📡 Views e URL Routing
- 🛡️ Segurança integrada (CSRF, XSS protection)

---

## 📋 Pré-requisitos

Antes de começar, certifique-se de ter instalado em seu computador:

- **Python 3.8+** - [Download aqui](https://www.python.org/downloads/)
- **Git** - [Download aqui](https://git-scm.com/)
- Um editor de código (VS Code, PyCharm, etc.)

## 🚀 Como Executar este Projeto Django

### 1. Clone o repositório

```bash
git clone https://github.com/claudiogardenaldev/AluraSpace.git
cd AluraSpace
```

### 2. Crie e ative o ambiente virtual Python

**No Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**No macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências do Django

```bash
pip install -r requirements.txt
```

> 💡 O arquivo `requirements.txt` contém o Django e todas as dependências necessárias para o projeto.

### 4. Execute as migrações do Django

```bash
python manage.py migrate
```

Isso prepara o banco de dados SQLite com as tabelas do Django.

### 5. Crie um superusuário (Admin Django)

```bash
python manage.py createsuperuser
```

Siga as instruções para criar sua conta de administrador Django.

### 6. Inicie o servidor de desenvolvimento Django

```bash
python manage.py runserver
```

Acesse em: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

**Painel Admin Django:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## 📁 Estrutura do Projeto Django

```
AluraSpace/
├── venv/                    # Ambiente virtual Python
├── manage.py               # Interface de linha de comando Django ⭐
├── db.sqlite3             # Banco de dados SQLite (criado após migrate)
├── requirements.txt       # Dependências Django do projeto
├── README.md             # Este arquivo
└── ...
```

### Estrutura típica de um app Django:

```
seu_app/
├── migrations/            # Migrations do banco de dados
├── __init__.py
├── admin.py              # Registrar models no Admin Django
├── apps.py               # Configuração do app
├── models.py             # Models (ORM do Django)
├── tests.py              # Testes
├── urls.py               # Roteamento de URLs
├── views.py              # Views (lógica da aplicação)
└── templates/            # Templates HTML
```

---

## 📝 Comandos Django Essenciais

**Criar um novo app Django:**
```bash
python manage.py startapp nome_do_app
```

**Criar migrações após alterar models:**
```bash
python manage.py makemigrations
```

**Aplicar migrações ao banco de dados:**
```bash
python manage.py migrate
```

**Executar testes Django:**
```bash
python manage.py test
```

**Abrir console interativo Django:**
```bash
python manage.py shell
```

**Desativar o ambiente virtual:**
```bash
deactivate
```

**Atualizar dependências:**
```bash
pip install -r requirements.txt --upgrade
```

---

## 🔐 Recursos Django Utilizados

- ✅ **Django ORM** - Abstração de banco de dados
- ✅ **Django Admin** - Painel administrativo automático
- ✅ **Django Templates** - Sistema de templates
- ✅ **Django Forms** - Criação de formulários
- ✅ **Django Authentication** - Sistema de autenticação integrado
- ✅ **Django Middleware** - Processamento de requisições
- ✅ **Django Signals** - Sistema de sinais
- ✅ **Django Migrations** - Versionamento do banco de dados

---

## ⚠️ Troubleshooting

**Erro: "ModuleNotFoundError: No module named 'django'"**
- Certifique-se que a venv está ativada
- Reinstale: `pip install -r requirements.txt`

**Erro: "No migrations to apply"**
- Execute: `python manage.py makemigrations`
- Depois: `python manage.py migrate`

**Erro: "ALLOWED_HOSTS" na produção**
- Adicione seu domínio em `settings.py` na variável `ALLOWED_HOSTS`

**Database locked no Windows**
- Delete `db.sqlite3` e execute novamente as migrações

**Porta 8000 já está em uso**
```bash
python manage.py runserver 8001
```

---

## 🔗 Recursos Django Úteis

- 📚 [Documentação Oficial Django](https://docs.djangoproject.com/)
- 🎓 [Curso Django na Alura](https://www.alura.com.br/)
- 🐍 [Documentação Python](https://docs.python.org/3/)
- 📖 [Django REST Framework](https://www.django-rest-framework.org/)

---

## 📄 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.

---

**Desenvolvido com ❤️ usando Django - Claudio Gardena Dev**