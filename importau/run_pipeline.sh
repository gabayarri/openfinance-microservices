#!/bin/bash

# Script para executar o pipeline localmente
# Baseado no pipeline.md

set -e

echo "🚀 Iniciando Pipeline Importau CI/CD"
echo "======================================"

# Verificar se estamos no diretório correto
if [ ! -f "backend/exchange-service/Dockerfile" ]; then
    echo "❌ Erro: Execute este script a partir do diretório raiz do projeto importau"
    exit 1
fi

# 1. Verificar Dockerfile
echo "📋 1. Verificando Dockerfile..."
if [ -f "backend/exchange-service/Dockerfile" ]; then
    echo "✅ Dockerfile encontrado em exchange-service"
else
    echo "❌ Dockerfile não encontrado"
    exit 1
fi

# 2. Build da imagem Docker
echo "🐳 2. Construindo imagem Docker..."
cd backend/exchange-service
docker build -t importau-exchange-service:latest .
echo "✅ Imagem Docker construída com sucesso"
cd ../..

# 3. Executar container
echo "🔄 3. Iniciando container..."
docker run -d -p 8001:8001 --name exchange-service-test importau-exchange-service:latest
echo "✅ Container iniciado"

# 4. Aguardar serviços ficarem prontos
echo "⏳ 4. Aguardando serviços ficarem prontos..."
sleep 15

# Verificar se o serviço está rodando
if curl -f http://localhost:8001/health 2>/dev/null; then
    echo "✅ Exchange service está saudável"
else
    echo "⚠️ Health check falhou, mas continuando..."
fi

# 5. Executar testes unitários
echo "🧪 5. Executando testes unitários..."
cd backend/exchange-service
pip install -r requirements.txt
python -m pytest test_main.py -v
echo "✅ Testes unitários concluídos"
cd ../..

# 6. Executar testes de integração
echo "🔗 6. Executando testes de integração com Cucumber..."
cd testes_integracao
if [ -f "./mvnw" ]; then
    ./mvnw clean test
else
    mvn clean test
fi
echo "✅ Testes de integração concluídos"
cd ..

# 7. Executar testes de UI (se disponível)
echo "🖥️ 7. Executando testes de UI com Selenium..."
cd testes_integracao

# Criar diretório de screenshots
TIMESTAMP=$(date +"%Y_%m_%d_%H_%M")
mkdir -p screenshots/$TIMESTAMP

# Executar testes de UI
if [ -f "./mvnw" ]; then
    ./mvnw clean test -Dtest=UITestRunner
else
    mvn clean test -Dtest=UITestRunner
fi
echo "✅ Testes de UI concluídos"
cd ..

# 8. Parar e limpar containers
echo "🧹 8. Limpando containers..."
docker stop exchange-service-test || true
docker rm exchange-service-test || true

echo ""
echo "🎉 Pipeline executado com sucesso!"
echo "======================================"
echo "✅ Build Docker: Concluído"
echo "✅ Testes unitários: Concluídos"
echo "✅ Testes de integração: Concluídos"
echo "✅ Testes de UI: Concluídos"
echo "📊 Verifique os relatórios em testes_integracao/target/"
echo "📸 Screenshots disponíveis em testes_integracao/screenshots/"
