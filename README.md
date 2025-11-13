# OpenFinance - IMPORTAÚ

## 📋 Visão Geral

Solução baseada em **Open Finance** que gerencia operações e dados analíticos de todos os Bancos, visando apoiar a empresa na tomada de decisões para eficiência operacional e expansão de mercados.

### 🎯 Objetivo Estratégico

Fornecer insights detalhados sobre:
- Tendências de importação
- Demandas de mercado  
- Pagamentos efetuados
- Câmbios e preços praticados
- Empréstimos de curto prazo para fluxo de caixa
- Análise de fluxo financeiro
- Redução de riscos e otimização de decisões

## 🏗️ Arquitetura

### Componentes Principais

#### 🔄 **Exchange Service** (Microsserviço de Câmbio)
- **Porta**: 8001
- **Tecnologia**: FastAPI + PostgreSQL
- **Função**: Integração SISBACEN/PTAX para cotações de moedas
- **Endpoints**: `/docs`, `/api/v1/exchange/*`

#### 📊 **Apache NiFi** (Processamento de Dados)
- **Porta**: 8090
- **Função**: ETL e processamento de fluxos de dados
- **Interface**: Web UI para design de pipelines

#### 📨 **Apache Kafka** (Message Broker)
- **Porta**: 9092
- **UI**: 8080 (Kowl)
- **Função**: Streaming de eventos e mensageria

#### 🗄️ **PostgreSQL** (Banco de Dados)
- **Porta**: 5432
- **Função**: Armazenamento de dados do Exchange Service

#### 🔄 **SAGA Producer** (Orquestração)
- **Porta**: 5001
- **Função**: Coordenação de transações distribuídas

## 🚀 Como Executar

### Pré-requisitos
- Docker e Docker Compose
- Python 3.10+
- Git

### 1. Clone o Repositório
```bash
git clone <repository-url>
cd openfinance
```

### 2. Executar com Docker Compose
```bash
# Subir todos os serviços
docker-compose up -d

# Verificar status
docker-compose ps

# Ver logs
docker-compose logs -f exchange_service
```

### 3. Executar Apenas Exchange Service
```bash
cd importau/infra/docker-compose/singlenode
docker-compose up -d
```

## 🔗 Acesso aos Serviços

| Serviço | URL Local | URL Pública |
|---------|-----------|-------------|
| Exchange Service API | http://localhost:8001 | http://54.90.185.197:8001 |
| Swagger UI | http://localhost:8001/docs | http://54.90.185.197:8001/docs |
| Apache NiFi | http://localhost:8090 | - |
| Kafka UI (Kowl) | http://localhost:8080 | - |
| SAGA Producer | http://localhost:5001 | - |

## 🧪 Testes

### Pipeline Completo de Testes
```bash
python run_full_pipeline.py
```

### Testes Individuais
```bash
# Teste de funcionalidades básicas
python test_swagger_simple.py

# Teste com screenshots
python test_swagger_screenshots.py

# Testes unitários do Exchange Service
cd importau/backend/exchange-service
python -m pytest test_main.py -v
```

### Resultados dos Testes
- **Screenshots**: Salvos em `./screenshots/`
- **Relatórios**: Console output com status detalhado

## 📁 Estrutura do Projeto

```
openfinance/
├── docker-compose.yml              # Orquestração principal
├── README.md                       # Este arquivo
├── run_full_pipeline.py           # Pipeline de testes
├── test_swagger_*.py              # Testes automatizados
├── screenshots/                   # Screenshots dos testes
├── importau/                      # Módulo principal
│   ├── backend/
│   │   └── exchange-service/      # Microsserviço de câmbio
│   ├── infra/
│   │   └── docker-compose/        # Infraestrutura
│   └── testes_integracao/         # Testes de integração
├── 1-requisitos/                  # Documentação de requisitos
├── 2-arquitetura/                 # Documentação de arquitetura
├── 3-implementacao/               # Documentação de implementação
└── 4-pipeline/                    # Documentação de pipeline
```

## 🔧 Desenvolvimento

### Exchange Service
```bash
cd importau/backend/exchange-service

# Instalar dependências
pip install -r requirements.txt

# Executar localmente
uvicorn main:app --host 0.0.0.0 --port 8001 --reload
```

### Variáveis de Ambiente
```bash
# Exchange Service
DATABASE_URL=postgresql://exchange_user:exchange_pass@localhost:5432/exchange_db
SERVICE_NAME=exchange-service
SERVICE_PORT=8001
LOG_LEVEL=INFO
```

## 📊 Monitoramento

### Health Checks
- **Exchange Service**: `GET /status`
- **Database**: Verificação automática via Docker
- **Kafka**: UI disponível na porta 8080

### Logs
```bash
# Todos os serviços
docker-compose logs -f

# Serviço específico
docker-compose logs -f exchange_service
```

## 🔄 CI/CD

### GitHub Actions
- Pipeline automatizado em `.github/workflows/`
- Testes executados em cada push
- Deploy automático em ambiente de staging

### Scripts de Automação
- `run_pipeline.sh`: Pipeline completo
- `run_full_pipeline.py`: Testes Python

## 📈 Métricas e Observabilidade

### Endpoints de Monitoramento
- `/status`: Health check do Exchange Service
- `/metrics`: Métricas Prometheus (futuro)
- Logs estruturados em JSON

## 🛡️ Segurança

### Configurações
- Senhas via variáveis de ambiente
- Network isolation via Docker
- CORS configurado no FastAPI

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## 📄 Documentação Adicional

- [Arquitetura IMPORTAÚ](./importau/IMPORTAU_architecture.md)
- [Stack Open Source](./importau/IMPORTAU_open_source_stack.md)
- [Domain Story Telling](./OpenFinance_p3.svg)
- [Diagrama de Arquitetura](./IMPORTAU_ARQUITETURA_MICROSERVICES.png)

## 📞 Suporte

Para dúvidas e suporte:
- Abra uma issue no GitHub
- Consulte a documentação em `/docs`
- Verifique os logs dos serviços

---

**Projeto desenvolvido como exemplo prático de Project Based Learning**
