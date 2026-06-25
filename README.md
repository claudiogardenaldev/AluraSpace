## AluraSpace — Desenvolvimento Web com Django

## 💡 Sobre o projeto

O **AluraSpace** é uma aplicação web desenvolvida com **Django**, com foco na construção de uma galeria de imagens/fotografias. O projeto foi criado durante estudos de desenvolvimento web e aprimorado para demonstrar conhecimentos em back-end, organização de templates, rotas, views, autenticação de usuários e manipulação de dados com o framework Django.

A aplicação permite visualizar imagens cadastradas, acessar páginas específicas de conteúdo, realizar buscas e trabalhar com estrutura de autenticação para login e cadastro de usuários.

---

## 🎯 Objetivo

O objetivo deste projeto é praticar e demonstrar habilidades em desenvolvimento web utilizando Django, aplicando conceitos fundamentais como:

* Estruturação de projetos Django;
* Criação de apps;
* Configuração de rotas;
* Desenvolvimento de views;
* Renderização de templates HTML;
* Organização de arquivos estáticos;
* Autenticação de usuários;
* Busca de registros no banco de dados;
* Integração entre models, views e templates.

---

## 🧩 Funcionalidades

* Página inicial com exibição de cards de fotografias;
* Página de detalhes para cada imagem;
* Sistema de busca por nome da fotografia;
* Página de imagens populares;
* Página de notícias;
* Estrutura para geração/exibição de conteúdos;
* Telas de login e cadastro de usuários;
* Organização de templates reutilizáveis;
* Uso de arquivos estáticos para estilização;
* Integração com banco de dados por meio do ORM do Django.

---

## 🛠️ Tecnologias utilizadas

* Python
* Django
* HTML5
* CSS3
* SQLite
* Django Templates
* ORM do Django
* Git e GitHub

---

## 📁 Estrutura do projeto

```text
AluraSpace-Desenvolvimento-Web-com-Django/
│
├── setup/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── galeria/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── templates/
│       └── galeria/
│           ├── base.html
│           ├── index.html
│           ├── imagem.html
│           ├── buscar.html
│           ├── populares.html
│           └── noticias.html
│
├── usuarios/
│   ├── views.py
│   ├── urls.py
│   └── templates/
│       └── usuarios/
│           ├── login.html
│           └── cadastro.html
│
├── static/
│   ├── styles/
│   └── assets/
│
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🔎 Principais rotas

| Rota            | Descrição                              |
| --------------- | -------------------------------------- |
| `/`             | Página inicial da galeria              |
| `/imagem/<id>/` | Página de detalhes da imagem           |
| `/buscar/`      | Busca de fotografias                   |
| `/populares/`   | Página de imagens populares            |
| `/noticias/`    | Página de notícias                     |
| `/gerar/`       | Página de geração/exibição de conteúdo |
| `/login/`       | Página de login                        |
| `/cadastro/`    | Página de cadastro                     |
| `/admin/`       | Painel administrativo do Django        |

---

## 🧠 Exemplo de busca implementada

Uma das funcionalidades desenvolvidas no projeto é a busca de fotografias pelo nome. A lógica utiliza filtros do ORM do Django para retornar apenas registros publicados e compatíveis com o termo pesquisado.

```python
def buscar(request):
    fotografias = Fotografia.objects.order_by("data_fotografia").filter(publicada=True)

    if "buscar" in request.GET:
        nome_a_buscar = request.GET["buscar"]
        if nome_a_buscar:
            fotografias = fotografias.filter(nome__icontains=nome_a_buscar)

    return render(request, "galeria/buscar.html", {"cards": fotografias})
```

---

## 🚀 Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/claudiogardenaldev/AluraSpace-Desenvolvimento-Web-com-Django.git
```

### 2. Acesse a pasta do projeto

```bash
cd AluraSpace-Desenvolvimento-Web-com-Django
```

### 3. Crie um ambiente virtual

```bash
python -m venv venv
```

### 4. Ative o ambiente virtual

No Windows:

```bash
venv\Scripts\activate
```

No Linux/Mac:

```bash
source venv/bin/activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

Caso o arquivo `requirements.txt` ainda não exista, instale o Django manualmente:

```bash
pip install django
```

Se o projeto utilizar upload de imagens com `ImageField`, instale também:

```bash
pip install Pillow
```

### 6. Execute as migrações

```bash
python manage.py migrate
```

### 7. Crie um superusuário

```bash
python manage.py createsuperuser
```

### 8. Inicie o servidor

```bash
python manage.py runserver
```

Depois acesse no navegador:

```text
http://127.0.0.1:8000/
```

---

## 📚 Aprendizados

Durante o desenvolvimento deste projeto, foram praticados conceitos importantes de desenvolvimento web com Django, como:

* Criação e organização de apps;
* Configuração de URLs;
* Uso de views baseadas em funções;
* Renderização de páginas HTML com Django Templates;
* Uso de herança de templates com `base.html`;
* Criação de models;
* Consulta e filtragem de dados com ORM;
* Organização de arquivos estáticos;
* Criação de páginas de login e cadastro;
* Boas práticas de estruturação de projetos Django.

---

## 🧩 Possíveis melhorias futuras

* Implementar autenticação completa com login, logout e cadastro funcional;
* Adicionar sistema de upload de imagens;
* Criar painel para cadastro e edição de fotografias;
* Implementar paginação na galeria;
* Adicionar mensagens de feedback para o usuário;
* Melhorar a responsividade das páginas;
* Criar filtros por categoria;
* Implementar testes automatizados;
* Fazer deploy da aplicação em uma plataforma como Render, Railway ou PythonAnywhere.

---

## 🏷️ Tags

`Python` `Django` `Desenvolvimento Web` `HTML` `CSS` `SQLite` `Back-end` `Templates` `ORM` `Portfólio`


## 📄 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.

---

