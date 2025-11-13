# 🚀 GitHub Actions CI/CD Setup

## 📋 Workflows Criados

### 1. **CI/CD Pipeline** (`.github/workflows/ci-cd.yml`)
- **Trigger**: Push para `main` ou `develop`
- **Jobs**: Test → Build → Deploy Test
- **Funcionalidades**:
  - Testes Python e Java
  - Build e push das imagens Docker
  - Deploy de teste automatizado

### 2. **Test Workflow** (`.github/workflows/test.yml`)
- **Trigger**: Pull Requests
- **Jobs**: Testes unitários e builds Docker
- **Funcionalidades**:
  - Validação de código
  - Testes de build Docker

## 🔑 Configurar Secrets no GitHub

Após criar o repositório, configure os secrets:

1. Acesse: `https://github.com/gabayarri/openfinance-microservices/settings/secrets/actions`

2. Adicione o secret:
   - **Nome**: `DOCKER_HUB_TOKEN`
   - **Valor**: Seu token do Docker Hub

### Como obter Docker Hub Token:
1. Acesse: https://hub.docker.com/settings/security
2. Clique em "New Access Token"
3. Nome: "GitHub Actions"
4. Permissions: "Read, Write, Delete"
5. Copie o token gerado

## 🧪 Testar Localmente

```bash
# Testar pipeline completo
./test_cicd_local.sh

# Testar apenas builds Docker
docker build -t test-exchange ./importau/backend/exchange-service
docker build -t test-saga ./importau/testes_integracao/saga-producer
```

## 🚀 Como Funciona

### Push para `main`:
1. **Test**: Executa testes Python e Java
2. **Build**: Constrói e publica imagens Docker
3. **Deploy Test**: Testa deployment com docker-compose

### Pull Request:
1. **Unit Tests**: Executa todos os testes
2. **Docker Build Test**: Valida builds Docker

## 📊 Status Badges

Adicione ao README.md:

```markdown
![CI/CD](https://github.com/gabayarri/openfinance-microservices/workflows/CI/CD%20Pipeline/badge.svg)
![Tests](https://github.com/gabayarri/openfinance-microservices/workflows/Tests/badge.svg)
```

## 🔧 Customização

Para modificar o pipeline, edite:
- `.github/workflows/ci-cd.yml` - Pipeline principal
- `.github/workflows/test.yml` - Testes de PR

## ✅ Checklist

- [ ] Repositório criado no GitHub
- [ ] Secret `DOCKER_HUB_TOKEN` configurado
- [ ] Pipeline testado localmente
- [ ] Push para `main` realizado
- [ ] Verificar Actions tab no GitHub
