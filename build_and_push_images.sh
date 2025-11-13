#!/bin/bash

# Script para criar e publicar imagens Docker no Docker Hub
# Uso: ./build_and_push_images.sh <docker_hub_username>

set -e

# Verificar se o username foi fornecido
if [ -z "$1" ]; then
    echo "Uso: $0 <docker_hub_username>"
    echo "Exemplo: $0 meuusuario"
    exit 1
fi

DOCKER_HUB_USERNAME=$1
PROJECT_NAME="openfinance"

echo "🚀 Iniciando build e push das imagens Docker para $DOCKER_HUB_USERNAME..."

# Fazer login no Docker Hub
echo "📝 Fazendo login no Docker Hub..."
docker login

# Build e push do Exchange Service
echo "🔧 Construindo Exchange Service..."
cd importau/backend/exchange-service
docker build -t $DOCKER_HUB_USERNAME/$PROJECT_NAME-exchange-service:latest .
docker push $DOCKER_HUB_USERNAME/$PROJECT_NAME-exchange-service:latest
echo "✅ Exchange Service publicado!"
cd ../../..

# Build e push do SAGA Producer
echo "🔧 Construindo SAGA Producer..."
cd importau/testes_integracao/saga-producer
docker build -t $DOCKER_HUB_USERNAME/$PROJECT_NAME-saga-producer:latest .
docker push $DOCKER_HUB_USERNAME/$PROJECT_NAME-saga-producer:latest
echo "✅ SAGA Producer publicado!"
cd ../../..

# Build e push dos Testes de Integração
echo "🔧 Construindo Testes de Integração..."
cd importau/testes_integracao
docker build -t $DOCKER_HUB_USERNAME/$PROJECT_NAME-integration-tests:latest .
docker push $DOCKER_HUB_USERNAME/$PROJECT_NAME-integration-tests:latest
echo "✅ Testes de Integração publicados!"
cd ../..

echo "🎉 Todas as imagens foram construídas e publicadas com sucesso!"
echo ""
echo "📋 Imagens publicadas:"
echo "   - $DOCKER_HUB_USERNAME/$PROJECT_NAME-exchange-service:latest"
echo "   - $DOCKER_HUB_USERNAME/$PROJECT_NAME-saga-producer:latest"
echo "   - $DOCKER_HUB_USERNAME/$PROJECT_NAME-integration-tests:latest"
echo ""
echo "🔗 Para usar as imagens, atualize o docker-compose.yml substituindo:"
echo "   build: ./path/to/service"
echo "   por:"
echo "   image: $DOCKER_HUB_USERNAME/$PROJECT_NAME-service-name:latest"
