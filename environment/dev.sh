#!/bin/bash

set -e

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"
COMPOSE_FILE="$SCRIPT_DIR/docker-compose.yml"
APP_SERVICE="app"

echo "Verificando container..."

# verifica se o servico app existe
if docker compose -f "$COMPOSE_FILE" ps -a "$APP_SERVICE" | grep -q "$APP_SERVICE"; then

    echo "Container encontrado."

    # verifica se está rodando
    if docker compose -f "$COMPOSE_FILE" ps "$APP_SERVICE" | grep -q "Up"; then
        echo "Container já está rodando."
    else
        echo "Iniciando container..."
        docker compose -f "$COMPOSE_FILE" up -d
    fi

else
    echo "Container não existe. Fazendo build..."
    docker compose -f "$COMPOSE_FILE" up --build -d
fi

echo "Entrando no container..."

docker compose -f "$COMPOSE_FILE" exec "$APP_SERVICE" bash