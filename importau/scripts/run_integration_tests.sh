#!/bin/bash

# Script para executar testes de integração
echo "🧪 Executando Testes de Integração - Exchange Service"

# Navegar para o diretório de testes
cd /home/ubuntu/environment/aidev/openfinance/importau/testes_integracao

# Verificar se o Exchange Service está rodando
echo "🔍 Verificando se Exchange Service está executando..."
if curl -s http://localhost:8001/status > /dev/null; then
    echo "✅ Exchange Service está rodando"
else
    echo "❌ Exchange Service não está rodando. Execute primeiro:"
    echo "   ./run_exchange_service.sh"
    exit 1
fi

# Executar testes Maven
echo "🚀 Executando testes com Maven..."
mvn clean test

# Verificar resultado
if [ $? -eq 0 ]; then
    echo "✅ Todos os testes passaram!"
else
    echo "❌ Alguns testes falharam. Verifique os logs acima."
    exit 1
fi
