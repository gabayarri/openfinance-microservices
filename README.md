# 🏦 OpenFinance - Microservices Platform

Sistema completo de microserviços para operações financeiras com arquitetura baseada em eventos, Docker e CI/CD.

## 🐳 Docker Hub Images

As imagens estão publicadas e prontas para uso:

- **Exchange Service**: `gabayarri/openfinance-exchange-service:latest`
- **SAGA Producer**: `gabayarri/openfinance-saga-producer:latest`  
- **Integration Tests**: `gabayarri/openfinance-integration-tests:latest`

## 🚀 Quick Start

```bash
# Usar imagens do Docker Hub
docker-compose -f docker-compose.hub.yml up -d

# Ou build local
docker-compose up -d

# Verificar status
docker-compose ps

# Acessar documentação da API
open http://localhost:8001/docs
```

## 🏗️ Arquitetura

- **Exchange Service**: API REST para operações de câmbio (FastAPI + PostgreSQL)
- **SAGA Producer**: Orquestrador de transações distribuídas (Flask + Kafka)
- **Integration Tests**: Testes automatizados (Java + Selenium + Cucumber)

## 📋 Endpoints dos Serviços

### Exchange Service (Porta 8001)
- **Swagger UI**: http://localhost:8001/docs
- **Health Check**: http://localhost:8001/status
- **OpenAPI JSON**: http://localhost:8001/openapi.json

### SAGA Producer (Porta 5001)
- **Health Check**: http://localhost:5001/health
- **Status**: http://localhost:5001/status

### Infraestrutura
- **Kafka UI**: http://localhost:8080
- **NiFi**: http://localhost:8090
- **PostgreSQL**: localhost:5432

## 🐳 Docker Deployment

### Usar Imagens Publicadas
```bash
# Configurar usuário do Docker Hub
cp .env.dockerhub .env
# Editar .env com seu username

# Executar com imagens do Hub
docker-compose -f docker-compose.hub.yml --env-file .env up -d
```

### Build e Push Próprias Imagens
```bash
# Build e push para Docker Hub
./build_and_push_images.sh seu_usuario

# Testar localmente
./test_images_locally.sh seu_usuario
```

## 🐙 GitHub Setup

```bash
# Criar repositório e publicar código
./setup_github.sh

# Ou diretamente
./create_github_repo.sh gabayarri openfinance-microservices SEU_TOKEN
```

Ver [GITHUB_SETUP.md](GITHUB_SETUP.md) para instruções detalhadas.

## 🧪 Testes

```bash
# Executar testes de integração
docker-compose --profile testing up integration_tests

# Testes locais
cd importau/testes_integracao
./mvnw test
```

## 📁 Estrutura do Projeto

```
openfinance/
├── importau/
│   ├── backend/exchange-service/     # Serviço de Câmbio (FastAPI)
│   ├── testes_integracao/           # Testes (Java + Selenium)
│   │   └── saga-producer/           # SAGA Producer (Flask)
│   └── scripts/                     # Scripts de deploy
├── docker-compose.yml               # Build local
├── docker-compose.hub.yml           # Imagens do Docker Hub
├── build_and_push_images.sh         # Script de publicação
├── setup_github.sh                  # Setup do GitHub
└── README.md                        # Este arquivo
```

## 🔧 Desenvolvimento Local

### Pré-requisitos
- Docker & Docker Compose
- Java 17+ (para testes)
- Python 3.11+ (para desenvolvimento)

### Configuração
```bash
# Clonar repositório
git clone https://github.com/gabayarri/openfinance-microservices.git
cd openfinance-microservices

# Configurar ambiente
cp .env.example .env

# Subir dependências
docker-compose up -d exchange_db kafka zookeeper

# Executar Exchange Service
cd importau/backend/exchange-service
pip install -r requirements.txt
uvicorn main:app --reload --port 8001
```

## 📊 Monitoramento

- **Logs**: `docker-compose logs -f <service_name>`
- **Health Checks**: Endpoints `/health` e `/status`
- **Métricas**: Integração com Prometheus/Grafana (planejado)

## 🚀 Deploy Options

### 1. Docker Compose (Recomendado)
```bash
docker-compose -f docker-compose.hub.yml up -d
```

### 2. Docker Run Individual
```bash
docker run -p 8001:8001 gabayarri/openfinance-exchange-service:latest
docker run -p 5001:5001 gabayarri/openfinance-saga-producer:latest
```

### 3. Kubernetes (Planejado)
```bash
kubectl apply -f k8s/
```

## 📚 Documentação

- [Docker Deployment](DOCKER_DEPLOYMENT.md) - Guia completo de Docker
- [Quick Start Docker](QUICK_START_DOCKER.md) - Comandos rápidos
- [GitHub Setup](GITHUB_SETUP.md) - Configuração do repositório

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para detalhes.

## 🔗 Links

- **GitHub**: https://github.com/gabayarri/openfinance-microservices
- **Docker Hub**: https://hub.docker.com/u/gabayarri
- **Documentação**: Ver arquivos `.md` no repositório
# Test CI/CD
# CI/CD Pipeline Test - Thu Nov 13 16:03:03 UTC 2025
