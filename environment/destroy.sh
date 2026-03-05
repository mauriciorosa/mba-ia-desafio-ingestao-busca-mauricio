#!/bin/bash

set -e

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"
COMPOSE_FILE="$SCRIPT_DIR/docker-compose.yml"

echo "Verificando recursos do docker compose..."

if docker compose -f "$COMPOSE_FILE" ps -a --services | grep -q .; then
    echo "Destruindo containers, rede e volumes do compose..."
    docker compose -f "$COMPOSE_FILE" down -v --remove-orphans
    echo "Ambiente destruido com sucesso."
else
    echo "Nenhum recurso encontrado. Nada para destruir."
fi
