#!/bin/bash

# Script para testar as imagens Docker localmente antes de publicar
# Uso: ./test_images_locally.sh <docker_hub_username>

set -e

if [ -z "$1" ]; then
    echo "Uso: $0 <docker_hub_username>"
    exit 1
fi

DOCKER_HUB_USERNAME=$1
PROJECT_NAME="openfinance"

echo "🧪 Testando imagens Docker localmente..."

# Função para testar um serviço
test_service() {
    local service_name=$1
    local port=$2
    local endpoint=$3
    
    echo "🔍 Testando $service_name..."
    
    # Executar container em background
    docker run -d --name test_$service_name -p $port:$port $DOCKER_HUB_USERNAME/$PROJECT_NAME-$service_name:latest
    
    # Aguardar alguns segundos para o serviço iniciar
    sleep 10
    
    # Testar endpoint
    if curl -f http://localhost:$port$endpoint > /dev/null 2>&1; then
        echo "✅ $service_name está funcionando!"
    else
        echo "❌ $service_name falhou no teste!"
    fi
    
    # Parar e remover container
    docker stop test_$service_name
    docker rm test_$service_name
}

# Construir imagens localmente primeiro
echo "🔧 Construindo imagens localmente..."

# Exchange Service
cd importau/backend/exchange-service
docker build -t $DOCKER_HUB_USERNAME/$PROJECT_NAME-exchange-service:latest .
cd ../../..

# SAGA Producer
cd importau/testes_integracao/saga-producer
docker build -t $DOCKER_HUB_USERNAME/$PROJECT_NAME-saga-producer:latest .
cd ../../..

# Integration Tests
cd importau/testes_integracao
docker build -t $DOCKER_HUB_USERNAME/$PROJECT_NAME-integration-tests:latest .
cd ../..

echo "🧪 Executando testes..."

# Testar SAGA Producer (mais simples, sem dependências)
test_service "saga-producer" "5001" "/health"

# Nota: Exchange Service precisa do PostgreSQL, então não testamos aqui
echo "ℹ️  Exchange Service precisa do PostgreSQL - teste com docker-compose"

echo "🎉 Testes locais concluídos!"
echo "💡 Para testar completamente, use: docker-compose up -d"
