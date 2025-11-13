#!/bin/bash

set -e

GITHUB_USERNAME="gabayarri"
REPO_NAME="openfinance-microservices"

echo "🚀 Publicando no GitHub..."
echo "Cole seu token GitHub (não será exibido):"
read -s GITHUB_TOKEN

echo "📝 Criando repositório..."
curl -s -H "Authorization: token $GITHUB_TOKEN" \
     -H "Accept: application/vnd.github.v3+json" \
     -d "{\"name\":\"$REPO_NAME\",\"description\":\"🏦 OpenFinance Microservices Platform\",\"private\":false}" \
     https://api.github.com/user/repos

echo "📤 Enviando código..."
git remote remove origin 2>/dev/null || true
git remote add origin https://$GITHUB_TOKEN@github.com/$GITHUB_USERNAME/$REPO_NAME.git
git branch -M main
git push -u origin main

echo "🎉 Publicado com sucesso!"
echo "🔗 https://github.com/$GITHUB_USERNAME/$REPO_NAME"
