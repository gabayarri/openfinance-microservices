#!/bin/bash

# Script simplificado para GitHub
set -e

GITHUB_USERNAME="gabayarri"
REPO_NAME="openfinance-microservices"

echo "🚀 Preparando repositório para GitHub..."

# Configurar Git
git config --global user.name "$GITHUB_USERNAME"
git config --global user.email "$GITHUB_USERNAME@users.noreply.github.com"

# Inicializar repositório se não existir
if [ ! -d ".git" ]; then
    git init
fi

# Adicionar arquivos
git add .
git commit -m "feat: OpenFinance Microservices Platform

- Exchange Service (FastAPI + PostgreSQL)
- SAGA Producer (Flask + Kafka)
- Integration Tests (Java + Selenium)
- Docker images: gabayarri/openfinance-*:latest
- Complete CI/CD pipeline
- Production-ready deployment" || echo "Nada para commitar"

echo "✅ Repositório preparado!"
echo "📋 Para publicar no GitHub:"
echo "   1. Crie um token em: https://github.com/settings/tokens"
echo "   2. Execute: git remote add origin https://TOKEN@github.com/$GITHUB_USERNAME/$REPO_NAME.git"
echo "   3. Execute: git push -u origin main"
echo ""
echo "🔗 Repositório será: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
