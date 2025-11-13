#!/bin/bash

echo "🔧 Corrigindo problema de permissão do workflow..."

# Mover workflows temporariamente
mkdir -p .github_temp
mv .github/workflows .github_temp/ 2>/dev/null || true

echo "📤 Fazendo push sem workflows..."
git add .
git commit -m "feat: add CI/CD scripts and documentation (workflows will be added manually)" || echo "Nada para commitar"
git push origin main

echo "✅ Push realizado com sucesso!"
echo ""
echo "🔧 Para adicionar os workflows:"
echo "1. Acesse: https://github.com/gabayarri/openfinance-microservices"
echo "2. Crie pasta: .github/workflows/"
echo "3. Adicione os arquivos:"
echo "   - ci-cd.yml"
echo "   - test.yml"
echo ""
echo "📋 Ou atualize seu token com scope 'workflow':"
echo "   https://github.com/settings/tokens"
