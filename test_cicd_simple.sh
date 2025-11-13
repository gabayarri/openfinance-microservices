#!/bin/bash

set -e

echo "🧪 Testando Pipeline CI/CD (Versão Simplificada)..."

echo "📋 1. Testando Docker Builds..."
docker build -t test-exchange ./importau/backend/exchange-service
docker build -t test-saga ./importau/testes_integracao/saga-producer
docker build -t test-integration ./importau/testes_integracao

echo "📋 2. Testando SAGA Producer..."
docker run --rm -d --name test-saga-run -p 5001:5001 test-saga
sleep 5
curl -f http://localhost:5001/health && echo " ✅ SAGA Producer OK"
docker stop test-saga-run

echo "📋 3. Testando com Docker Hub Images..."
echo "DOCKER_HUB_USERNAME=gabayarri" > .env.test
docker-compose -f docker-compose.hub.yml --env-file .env.test up -d saga_producer

sleep 10
curl -f http://localhost:5001/health && echo " ✅ Docker Hub SAGA OK"

docker-compose -f docker-compose.hub.yml down

echo "🎉 Pipeline CI/CD testado com sucesso!"
echo "✅ Builds Docker funcionando"
echo "✅ SAGA Producer funcionando"
echo "✅ Imagens do Docker Hub funcionando"
