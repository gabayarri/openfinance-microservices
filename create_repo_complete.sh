#!/bin/bash

# Script completo para GitHub - substitua TOKEN_AQUI pelo token real
set -e

GITHUB_USERNAME="gabayarri"
REPO_NAME="openfinance-microservices"
GITHUB_TOKEN="TOKEN_AQUI"  # Substitua pelo token real

echo "🚀 Criando repositório $REPO_NAME no GitHub..."

# Criar repositório via API GitHub
curl -H "Authorization: token $GITHUB_TOKEN" \
     -H "Accept: application/vnd.github.v3+json" \
     -d "{
       \"name\":\"$REPO_NAME\",
       \"description\":\"🏦 OpenFinance Microservices Platform - Exchange Service, SAGA Producer, Integration Tests with Docker & CI/CD\",
       \"private\":false,
       \"has_issues\":true,
       \"has_projects\":true,
       \"has_wiki\":true
     }" \
     https://api.github.com/user/repos

echo "✅ Repositório criado!"

# Configurar remote e push
git remote remove origin 2>/dev/null || true
git remote add origin https://$GITHUB_TOKEN@github.com/$GITHUB_USERNAME/$REPO_NAME.git
git branch -M main
git push -u origin main

echo "🎉 Código publicado com sucesso!"
echo "🔗 Repositório: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
echo "🐳 Docker Images: https://hub.docker.com/u/$GITHUB_USERNAME"
