# Desafio MBA Engenharia de Software com IA - Full Cycle

Este projeto implementa um fluxo de RAG (Retrieval-Augmented Generation) com:

- ingestao de PDF em banco vetorial (pgvector)
- busca semantica com contexto
- chat em CLI sem memoria
- chat em CLI com memoria de conversa

## Estrutura do projeto

```text
mba-ia-desafio-ingestao-busca-mauricio
├── .env.example
├── requirements.txt
├── environment/
│   ├── docker-compose.yml
│   ├── Dockerfile
│   ├── db/
│   │   └── init.sql
│   ├── dev.sh
│   ├── stop.sh
│   └── destroy.sh
├── src/
│   ├── common.py
│   ├── ingest.py
│   ├── search.py
│   ├── search_with_memory.py
│   ├── chat.py
│   └── chat_with_memory.py
└── data/
    └── document.pdf
```

- `src/ingest.py`: le PDF, quebra em chunks e salva embeddings no pgvector
- `src/search.py`: busca contexto e gera resposta com LLM
- `src/chat.py`: chat CLI sem memoria
- `src/search_with_memory.py`: busca + memoria de conversa
- `src/chat_with_memory.py`: chat CLI com memoria
- `environment/db/init.sql`: cria extensao `vector`

## Pre-requisitos

- Docker
- Docker Compose
- chave de API da OpenAI

## Configuracao de ambiente

1. Copie o arquivo de exemplo:

```bash
cp .env.example .env
```

2. Edite o `.env` com seus valores.

Variaveis obrigatorias para o fluxo principal:

- `OPENAI_API_KEY`
- `OPENAI_MODEL` (exemplo: `text-embedding-3-small`)
- `PGVECTOR_URL`
- `PGVECTOR_COLLECTION`
- `PDF_PATH`

Exemplo de `.env` para executar dentro do container `app`:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=text-embedding-3-small

PGVECTOR_URL=postgresql+psycopg://postgres:postgres@postgres:5432/rag
PGVECTOR_COLLECTION=gpt5_collection

PDF_PATH=/app/data/document.pdf
```

## Como executar

O que muda e so a primeira parte (como entrar no ambiente). Depois disso, os scripts sao iguais.

### Parte 1: Entrar no ambiente (escolha uma opcao)

Opcao A - comandos Docker:

```bash
docker compose -f environment/docker-compose.yml up --build -d
docker compose -f environment/docker-compose.yml exec app bash
```

Opcao B - helper `dev.sh`:

```bash
./environment/dev.sh
```

Para parar o container `app`:

```bash
./environment/stop.sh
```

Para destruir todo o ambiente (containers, rede e volumes do compose):

```bash
./environment/destroy.sh
```

Se aparecer `permission denied`, use:

```bash
bash environment/dev.sh
```

Ou execute com `bash` para qualquer helper:

```bash
bash environment/dev.sh
bash environment/stop.sh
bash environment/destroy.sh
```

Ou de permissao de execucao:

```bash
chmod +x environment/dev.sh
chmod +x environment/stop.sh
chmod +x environment/destroy.sh
./environment/dev.sh
```

### Parte 2: Executar os scripts (igual para qualquer opcao)

Depois de entrar no container `app`, execute:

```bash
python src/ingest.py
python src/chat.py
python src/chat_with_memory.py
```

Se tudo estiver correto, os chunks do PDF serao salvos na colecao definida em `PGVECTOR_COLLECTION`.
Digite `sair` para encerrar o chat.

## Verificacao rapida de ambiente

Para validar variaveis carregadas e dependencias:

```bash
python main.py
```

## Banco de dados

- Banco: PostgreSQL com extensao pgvector
- Inicializacao: `environment/db/init.sql`
- Servico no `docker-compose`: `postgres` (arquivo `environment/docker-compose.yml`)

## Fluxo recomendado

1. Subir containers
2. Configurar `.env`
3. Rodar `python src/ingest.py`
4. Conversar com `python src/chat.py` ou `python src/chat_with_memory.py`