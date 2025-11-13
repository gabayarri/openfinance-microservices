#!/bin/bash

# Script para testar o pipeline CI/CD localmente
set -e

echo "🧪 Testando Pipeline CI/CD Localmente..."

echo "📋 1. Testando Exchange Service..."
cd importau/backend/exchange-service
pip install -r requirements.txt > /dev/null 2>&1
python -m pytest test_main.py -v
cd ../../..

echo "📋 2. Testando Integration Tests (Java)..."
cd importau/testes_integracao
./mvnw clean test -q
cd ../..

echo "📋 3. Testando Docker Builds..."
docker build -t test-exchange ./importau/backend/exchange-service > /dev/null
docker build -t test-saga ./importau/testes_integracao/saga-producer > /dev/null
docker build -t test-integration ./importau/testes_integracao > /dev/null

echo "📋 4. Testando Docker Compose..."
echo "DOCKER_HUB_USERNAME=gabayarri" > .env.test
docker-compose -f docker-compose.hub.yml --env-file .env.test up -d --wait

sleep 20

echo "📋 5. Testando Endpoints..."
curl -f http://localhost:8001/status && echo " ✅ Exchange Service OK"
curl -f http://localhost:5001/health && echo " ✅ SAGA Producer OK"

docker-compose -f docker-compose.hub.yml down > /dev/null

echo "🎉 Pipeline CI/CD testado com sucesso!"
echo "✅ Todos os testes passaram"
echo "✅ Builds Docker funcionando"
echo "✅ Deploy local funcionando"
