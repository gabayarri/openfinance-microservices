#!/bin/bash

# Script para executar o Exchange Service
echo "🚀 Iniciando Exchange Service - IMPORTAÚ"

# Navegar para o diretório do docker-compose
cd /home/ubuntu/environment/aidev/openfinance/importau/infra/docker-compose/singlenode

# Parar containers existentes
echo "📦 Parando containers existentes..."
docker-compose down

# Construir e iniciar serviços
echo "🔨 Construindo e iniciando serviços..."
docker-compose up --build -d

# Aguardar serviços ficarem prontos
echo "⏳ Aguardando serviços ficarem prontos..."
sleep 30

# Verificar status dos containers
echo "📊 Status dos containers:"
docker-compose ps

# Obter IP público
PUBLIC_IP=$(curl -s checkip.amazonaws.com)

echo ""
echo "✅ Exchange Service iniciado com sucesso!"
echo "🌐 IP Público: $PUBLIC_IP"
echo "📚 Swagger UI: http://$PUBLIC_IP:8001/docs"
echo "🔍 Health Check: http://$PUBLIC_IP:8001/status"
echo ""
echo "📋 Endpoints disponíveis:"
echo "  - GET  /api/v1/exchange/rates - Listar cotações"
echo "  - GET  /api/v1/exchange/rates/latest - Cotações mais recentes"
echo "  - POST /api/v1/exchange/rates - Criar cotação"
echo "  - GET  /api/v1/exchange/currencies - Moedas disponíveis"
echo ""
