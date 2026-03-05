#!/bin/bash

set -e

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"
COMPOSE_FILE="$SCRIPT_DIR/docker-compose.yml"
APP_SERVICE="app"

echo "Verificando container..."

# verifica se o servico app existe
if docker compose -f "$COMPOSE_FILE" ps -a "$APP_SERVICE" | grep -q "$APP_SERVICE"; then

    # verifica se esta rodando
    if docker compose -f "$COMPOSE_FILE" ps "$APP_SERVICE" | grep -q "Up"; then
        echo "Parando container..."
        docker compose -f "$COMPOSE_FILE" stop "$APP_SERVICE"
        echo "Container parado com sucesso."
    else
        echo "Container ja esta parado."
    fi

else
    echo "Container nao existe. Nada para parar."
fi
