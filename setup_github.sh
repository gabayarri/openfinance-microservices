#!/bin/bash

# Script interativo para configurar GitHub
set -e

echo "🐙 Configuração do GitHub para OpenFinance"
echo "=========================================="

# Solicitar informações
read -p "GitHub Username: " GITHUB_USERNAME
read -p "Nome do Repositório [openfinance-microservices]: " REPO_NAME
REPO_NAME=${REPO_NAME:-openfinance-microservices}

echo ""
echo "📝 Para criar o repositório, você precisa de um Personal Access Token"
echo "   1. Acesse: https://github.com/settings/tokens"
echo "   2. Clique em 'Generate new token (classic)'"
echo "   3. Marque 'repo' scope"
echo "   4. Copie o token gerado"
echo ""
read -s -p "GitHub Token: " GITHUB_TOKEN
echo ""

# Executar script principal
./create_github_repo.sh "$GITHUB_USERNAME" "$REPO_NAME" "$GITHUB_TOKEN"
