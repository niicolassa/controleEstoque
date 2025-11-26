# Controle de Estoque

Aplicação simples de controle de estoque para empresas, construída com Flask e SQLite.

**Descrição**: API e front-end estático (em `static/index.html`) para listar, criar, atualizar e deletar produtos.

**Pré-requisitos**:
- Python 3.8+
- pip
- git

**Instalação e execução local**:

1. Crie e ative um ambiente virtual:

```cmd
python -m venv venv
venv\Scripts\activate
```

2. Instale dependências:

```cmd
pip install -r requirements.txt
```

3. Rode a aplicação:

```cmd
python app.py
```

A aplicação cria automaticamente o arquivo de banco de dados `estoque.db` na primeira execução.

**Endpoints**:
- `GET /produtos` — lista todos os produtos
- `POST /produtos` — cria um produto (JSON com `nome` e `quantidade`)
- `PUT /produtos/<id>` — atualiza produto (JSON com `nome` e `quantidade`)
- `DELETE /produtos/<id>` — deleta produto

Exemplo `curl` (Windows cmd):

```cmd
curl -X POST http://127.0.0.1:5000/produtos -H "Content-Type: application/json" -d "{\"nome\": \"Caneta\", \"quantidade\": 10}"
curl http://127.0.0.1:5000/produtos
```

**Licença**
Este repositório inclui uma licença MIT por padrão no arquivo `LICENSE`. Substitua o nome do autor conforme necessário.

---
