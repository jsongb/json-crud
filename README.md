# Cache API

Uma API simples de cache persistente usando Flask com autenticação Basic HTTP.

## Configuração

### Variável de Ambiente
Configure a variável `API_KEY` para definir a senha de autenticação:

```bash
# Windows
set API_KEY=sua-chave-secreta-aqui

# Linux/Mac
export API_KEY=sua-chave-secreta-aqui
```

### Instalação
```bash
pip install flask
```

## Execução
```bash
python flask_app.py
```

A aplicação será iniciada em `http://localhost:5000`

## Endpoints

### 1. Health Check
**GET** `/health`
- Verifica se a aplicação está funcionando
- Não requer autenticação

### 2. Salvar Dados
**POST** `/cache`
- Salva dados no cache
- Requer autenticação Basic HTTP

**Body (JSON):**
```json
{
  "key": "minha-chave",
  "value": "meu-valor"
}
```

### 3. Consultar Dados
**GET** `/cache/<key>`
- Consulta dados por chave
- Requer autenticação Basic HTTP

### 4. Listar Chaves
**GET** `/cache`
- Lista todas as chaves disponíveis
- Requer autenticação Basic HTTP

### 5. Deletar Dados
**DELETE** `/cache/<key>`
- Remove dados por chave
- Requer autenticação Basic HTTP

## Autenticação

Todos os endpoints (exceto `/health`) requerem autenticação Basic HTTP:

```
Authorization: Basic <base64(username:API_KEY)>
```

### Exemplo de uso com curl:

```bash
# Salvar dados
curl -X POST http://localhost:5000/cache \
  -H "Content-Type: application/json" \
  -H "Authorization: Basic $(echo -n 'user:sua-chave-secreta-aqui' | base64)" \
  -d '{"key": "teste", "value": "valor-teste"}'

# Consultar dados
curl -X GET http://localhost:5000/cache/teste \
  -H "Authorization: Basic $(echo -n 'user:sua-chave-secreta-aqui' | base64)"

# Listar chaves
curl -X GET http://localhost:5000/cache \
  -H "Authorization: Basic $(echo -n 'user:sua-chave-secreta-aqui' | base64)"

# Deletar dados
curl -X DELETE http://localhost:5000/cache/teste \
  -H "Authorization: Basic $(echo -n 'user:sua-chave-secreta-aqui' | base64)"
```

## Persistência

Os dados são salvos no arquivo `cache_data.json` no diretório da aplicação. O arquivo é criado automaticamente na primeira execução.

## Estrutura do Projeto

```
odds-analyst/
├── flask_app.py      # Aplicação principal
├── cache_data.json   # Arquivo de persistência (criado automaticamente)
└── README.md         # Este arquivo
``` 