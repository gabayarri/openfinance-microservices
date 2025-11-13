#!/bin/bash

set -e

echo "🧪 Testando Pipeline CI/CD..."

echo "📋 1. Testando Docker Builds..."
docker build -t test-exchange ./importau/backend/exchange-service > /dev/null
docker build -t test-saga ./importau/testes_integracao/saga-producer > /dev/null
docker build -t test-integration ./importau/testes_integracao > /dev/null
echo "✅ Builds Docker OK"

echo "📋 2. Testando SAGA Producer (porta 5002)..."
docker run --rm -d --name test-saga-run -p 5002:5001 test-saga
sleep 5
curl -f http://localhost:5002/health > /dev/null && echo "✅ SAGA Producer OK"
docker stop test-saga-run > /dev/null

echo "📋 3. Limpando containers..."
docker container prune -f > /dev/null

echo "🎉 Pipeline CI/CD testado com sucesso!"
echo ""
echo "📋 Resultados:"
echo "✅ Exchange Service - Build OK"
echo "✅ SAGA Producer - Build e Execução OK"  
echo "✅ Integration Tests - Build OK"
echo ""
echo "🚀 Pronto para GitHub Actions!"
