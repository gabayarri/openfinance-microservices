# 🐙 Configuração do GitHub

## 📋 Pré-requisitos

1. **Conta no GitHub** (https://github.com)
2. **Personal Access Token** com permissões de repositório

## 🔑 Como obter o GitHub Token

1. Acesse: https://github.com/settings/tokens
2. Clique em **"Generate new token (classic)"**
3. Defina um nome para o token (ex: "OpenFinance Deploy")
4. Selecione os escopos:
   - ✅ **repo** (acesso completo a repositórios)
   - ✅ **workflow** (para GitHub Actions)
5. Clique em **"Generate token"**
6. **COPIE O TOKEN** (você só verá uma vez!)

## 🚀 Executar o Script

```bash
# Método 1: Script interativo
./setup_github.sh

# Método 2: Script direto
./create_github_repo.sh gabayarri openfinance-microservices SEU_TOKEN_AQUI
```

## 📝 Exemplo de Execução

```bash
# Substituir SEU_TOKEN_AQUI pelo token real
./create_github_repo.sh gabayarri openfinance-microservices ghp_xxxxxxxxxxxxxxxxxxxx
```

## ✅ Resultado Esperado

Após executar com sucesso:

- ✅ Repositório criado no GitHub
- ✅ Código enviado para o repositório
- ✅ Link do repositório exibido
- ✅ Pronto para colaboração

## 🔗 Links Úteis

- **Repositório será criado em**: https://github.com/gabayarri/openfinance-microservices
- **Docker Hub Images**: 
  - `gabayarri/openfinance-exchange-service:latest`
  - `gabayarri/openfinance-saga-producer:latest`
  - `gabayarri/openfinance-integration-tests:latest`

## 🛠️ Troubleshooting

**Erro "Bad credentials"**: Token inválido ou expirado
**Erro "Repository exists"**: Repositório já existe, delete ou use outro nome
**Erro de Git**: Configure `git config --global user.name` e `user.email`
