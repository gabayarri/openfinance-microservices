# 🐳 Docker Deployment - OpenFinance Microservices

Este guia explica como criar e publicar as imagens Docker dos microsserviços no Docker Hub.

## 📋 Pré-requisitos

1. **Docker instalado** e funcionando
2. **Conta no Docker Hub** (https://hub.docker.com)
3. **Docker CLI logado** na sua conta

## 🚀 Microsserviços Disponíveis

### 1. Exchange Service (Serviço de Câmbio)
- **Porta**: 8001
- **Tecnologia**: FastAPI + Python
- **Banco**: PostgreSQL
- **Funcionalidade**: API REST para operações de câmbio

### 2. SAGA Producer (Orquestrador de Transações)
- **Porta**: 5001
- **Tecnologia**: Flask + Python
- **Funcionalidade**: Coordenação de transações distribuídas

### 3. Integration Tests (Testes de Integração)
- **Tecnologia**: Java + Maven + Selenium
- **Funcionalidade**: Testes automatizados da API

## 🔧 Como Construir e Publicar as Imagens

### Passo 1: Preparar o Ambiente

```bash
# Clone o repositório (se ainda não fez)
git clone <seu-repositorio>
cd openfinance

# Faça login no Docker Hub
docker login
```

### Passo 2: Executar o Script de Build

```bash
# Dar permissão de execução ao script
chmod +x build_and_push_images.sh

# Executar o script (substitua 'seuusuario' pelo seu username do Docker Hub)
./build_and_push_images.sh seuusuario
```

### Passo 3: Configurar Variáveis de Ambiente

```bash
# Copiar o template de configuração
cp .env.dockerhub .env

# Editar o arquivo .env e substituir 'seuusuario' pelo seu username
nano .env
```

### Passo 4: Executar com Docker Compose

```bash
# Usar o docker-compose que puxa imagens do Docker Hub
docker-compose -f docker-compose.hub.yml --env-file .env up -d
```

## 📦 Imagens Publicadas

Após executar o script, as seguintes imagens estarão disponíveis no Docker Hub:

- `seuusuario/openfinance-exchange-service:latest`
- `seuusuario/openfinance-saga-producer:latest`
- `seuusuario/openfinance-integration-tests:latest`

## 🔍 Verificação das Imagens

### Listar imagens locais:
```bash
docker images | grep openfinance
```

### Verificar no Docker Hub:
1. Acesse https://hub.docker.com
2. Faça login na sua conta
3. Vá em "Repositories"
4. Verifique se as imagens foram publicadas

## 🌐 Endpoints dos Serviços

Após subir os containers:

- **Exchange Service**: http://localhost:8001
  - Swagger UI: http://localhost:8001/docs
  - Health Check: http://localhost:8001/status

- **SAGA Producer**: http://localhost:5001
  - Health Check: http://localhost:5001/health

- **Kafka UI**: http://localhost:8080
- **NiFi**: http://localhost:8090

## 🧪 Executar Testes de Integração

```bash
# Executar apenas os testes (usando profile 'testing')
docker-compose -f docker-compose.hub.yml --env-file .env --profile testing up integration_tests
```

## 🛠️ Build Manual (Alternativo)

Se preferir fazer o build manual de cada serviço:

### Exchange Service:
```bash
cd importau/backend/exchange-service
docker build -t seuusuario/openfinance-exchange-service:latest .
docker push seuusuario/openfinance-exchange-service:latest
```

### SAGA Producer:
```bash
cd importau/testes_integracao/saga-producer
docker build -t seuusuario/openfinance-saga-producer:latest .
docker push seuusuario/openfinance-saga-producer:latest
```

### Integration Tests:
```bash
cd importau/testes_integracao
docker build -t seuusuario/openfinance-integration-tests:latest .
docker push seuusuario/openfinance-integration-tests:latest
```

## 🔧 Troubleshooting

### Erro de Login no Docker Hub:
```bash
docker logout
docker login
```

### Erro de Permissão:
```bash
sudo chmod +x build_and_push_images.sh
```

### Verificar logs dos containers:
```bash
docker-compose -f docker-compose.hub.yml logs exchange_service
docker-compose -f docker-compose.hub.yml logs saga_producer
```

### Limpar imagens antigas:
```bash
docker system prune -a
```

## 📝 Notas Importantes

1. **Substitua 'seuusuario'** pelo seu username real do Docker Hub em todos os comandos
2. **Mantenha as credenciais seguras** - não commite arquivos .env com credenciais
3. **Use tags específicas** em produção ao invés de 'latest'
4. **Monitore o uso de recursos** - as imagens podem ser grandes

## 🎯 Próximos Passos

1. Configurar CI/CD para build automático
2. Implementar health checks mais robustos
3. Adicionar monitoramento com Prometheus/Grafana
4. Configurar logs centralizados
5. Implementar secrets management
