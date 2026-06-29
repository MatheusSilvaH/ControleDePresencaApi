# API de Controle de Presença em Salas de Aula

API REST construída com **Django** + **Django REST Framework**, organizada em
camadas (controller / serviço / repositório / domínio) seguindo boas práticas.

## Entidades

- **Usuario** — alunos e professores
- **LeitorPresenca** — leitores NFC físicos
- **SalaAula** — sala criada por um usuário, vinculada a um leitor
- **Presenca** — registro de presença de um usuário em uma sala

## Arquitetura em camadas

```
apps/<entidade>/
├── models.py                # Domínio (ORM)
├── serializers.py           # Serialização / validação (DTO)
├── filters.py               # Filtros por campos da tabela
├── views.py                 # Controller (ViewSet REST)
├── urls.py                  # Rotas
├── repositories/            # Acesso a dados (ORM encapsulado)
└── services/                # Regras de negócio
apps/core/
├── enums.py                 # StatusSalaEnum, StatusPresencaEnum
├── base_repository.py       # CRUD genérico
└── base_service.py          # Serviço genérico
```

## Endpoints (por entidade)

| Método | Rota                         | Ação                              |
|--------|------------------------------|-----------------------------------|
| GET    | `/api/<entidade>/`           | Listar todos / filtrar por campos |
| GET    | `/api/<entidade>/{id}/`      | Obter por id                      |
| POST   | `/api/<entidade>/`           | Inserir                           |
| DELETE | `/api/<entidade>/{id}/`      | Deletar                           |

Entidades: `usuarios`, `leitores`, `salas`, `presencas`.

## Endpoints adicionais (regras de negócio)

Além do CRUD, a API expõe:

| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/api/usuarios/login/` | Autentica por email + senha; retorna o usuário (sem senha) ou 401 |
| POST | `/api/salas/registrar-leitura/` | Processa leitura NFC (`uid` + `codigo_leitor`); retorna `{"resultado": bool}` |

As senhas são armazenadas com hash (`pbkdf2`); nunca em texto puro.

## Documentação interativa (Swagger / OpenAPI)

A API expõe documentação OpenAPI 3 gerada com **drf-spectacular**:

| Rota | Descrição |
|------|-----------|
| `/api/docs/`   | Swagger UI (interativo — "Try it out") |
| `/api/redoc/`  | ReDoc (documentação de leitura)        |
| `/api/schema/` | Schema OpenAPI bruto (YAML/JSON)       |

Com o servidor rodando, acesse `http://localhost:8000/api/docs/` para
visualizar e interagir com todos os endpoints.

### Filtros
Os filtros são os próprios campos da tabela, passados via query string.
Campos texto usam busca parcial (`icontains`); demais usam igualdade.

```
GET /api/usuarios/?nome=ana&professor=true
GET /api/salas/?status=1&id_usuario=3
GET /api/presencas/?id_sala=5&status=0
```

## Como rodar

```bash
pip install -r requirements.txt
cp .env.example .env          # ajuste as credenciais do Postgres

# opção A: criar o schema via script SQL
psql -U postgres -d presenca_db -f sql/schema.sql

# opção B: criar o schema via migrations do Django
python manage.py migrate

python manage.py runserver
```
