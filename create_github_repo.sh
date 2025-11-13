#!/bin/bash

# Script para criar repositório no GitHub e publicar código
# Uso: ./create_github_repo.sh <github_username> <repo_name> <github_token>

set -e

if [ $# -ne 3 ]; then
    echo "Uso: $0 <github_username> <repo_name> <github_token>"
    echo "Exemplo: $0 gabayarri openfinance-microservices ghp_xxxxxxxxxxxx"
    exit 1
fi

GITHUB_USERNAME=$1
REPO_NAME=$2
GITHUB_TOKEN=$3

echo "🚀 Criando repositório $REPO_NAME no GitHub..."

# Criar repositório no GitHub via API
curl -H "Authorization: token $GITHUB_TOKEN" \
     -H "Accept: application/vnd.github.v3+json" \
     -d "{\"name\":\"$REPO_NAME\",\"description\":\"OpenFinance Microservices - Exchange Service, SAGA Producer e Integration Tests\",\"private\":false}" \
     https://api.github.com/user/repos

echo "✅ Repositório criado!"

# Configurar Git
git config --global user.name "$GITHUB_USERNAME"
git config --global user.email "$GITHUB_USERNAME@users.noreply.github.com"

# Inicializar repositório local se não existir
if [ ! -d ".git" ]; then
    git init
fi

# Adicionar arquivos
git add .
git commit -m "Initial commit: OpenFinance Microservices

- Exchange Service (FastAPI + PostgreSQL)
- SAGA Producer (Flask + Kafka)  
- Integration Tests (Java + Selenium)
- Docker images published to Docker Hub
- Complete documentation and deployment scripts"

# Configurar remote
git remote remove origin 2>/dev/null || true
git remote add origin https://$GITHUB_TOKEN@github.com/$GITHUB_USERNAME/$REPO_NAME.git

# Push para GitHub
git branch -M main
git push -u origin main

echo "🎉 Código publicado com sucesso!"
echo "📋 Repositório: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
