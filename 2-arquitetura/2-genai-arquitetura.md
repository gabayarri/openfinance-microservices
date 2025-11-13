# Documentação de Arquitetura Técnica - Sistema IMPORTAÚ Open Finance

## Visão Geral dos Componentes

### Arquitetura Geral
O sistema IMPORTAÚ utiliza uma arquitetura de microsserviços baseada em Domain Driven Design (DDD) com padrões de Data Mesh para governança distribuída de dados. A solução implementa arquitetura hexagonal em cada microsserviço, garantindo baixo acoplamento e alta coesão.

```mermaid
graph TB
    subgraph "Frontend Layer"
        WEB[Web Dashboard]
        MOBILE[Mobile App]
    end
    
    subgraph "API Gateway Layer"
        GATEWAY[API Gateway<br/>Kong/Nginx]
    end
    
    subgraph "Core Domain"
        ORDERS[Orders Service]
        SUPPLIERS[Suppliers Service]
        PRODUCTS[Products Service]
        PAYMENTS[Payments Service]
        LOANS[Loans Service]
    end
    
    subgraph "Supporting Domain"
        EXCHANGE[Exchange Service]
        OPENFINANCE[Open Finance Service]
    end
    
    subgraph "Data Management"
        HUB[IMPORTAÚ Hub]
        ENRICHMENT[Data Enrichment]
        CORRELATION[Data Correlation]
    end
    
    subgraph "Analytics & Intelligence"
        ML[ML Prediction Service]
        DASHBOARD[Dashboard Service]
    end
    
    subgraph "Infrastructure"
        KAFKA[Apache Kafka]
        POSTGRES[(PostgreSQL)]
        REDIS[(Redis Cache)]
        MINIO[MinIO Storage]
    end
    
    subgraph "External Systems"
        BANKS[Banking APIs]
        SISBACEN[SISBACEN/PTAX]
    end
    
    WEB --> GATEWAY
    MOBILE --> GATEWAY
    GATEWAY --> ORDERS
    GATEWAY --> SUPPLIERS
    GATEWAY --> PRODUCTS
    GATEWAY --> PAYMENTS
    GATEWAY --> LOANS
    GATEWAY --> DASHBOARD
    
    ORDERS --> KAFKA
    SUPPLIERS --> KAFKA
    PRODUCTS --> KAFKA
    PAYMENTS --> KAFKA
    LOANS --> KAFKA
    
    KAFKA --> HUB
    HUB --> ENRICHMENT
    HUB --> CORRELATION
    CORRELATION --> ML
    
    OPENFINANCE --> BANKS
    EXCHANGE --> SISBACEN
    
    ORDERS --> POSTGRES
    SUPPLIERS --> POSTGRES
    PRODUCTS --> POSTGRES
    PAYMENTS --> POSTGRES
    LOANS --> POSTGRES
    
    ML --> MINIO
    HUB --> MINIO
```

### Fluxo de Dados Principal

```mermaid
sequenceDiagram
    participant U as User
    participant G as API Gateway
    participant O as Orders Service
    participant OF as Open Finance
    participant C as Correlation Service
    participant ML as ML Service
    participant D as Dashboard
    
    U->>G: Request order analysis
    G->>O: Get orders data
    O->>G: Orders response
    G->>OF: Get transactions
    OF->>G: Transactions response
    G->>C: Correlate data
    C->>ML: Send for prediction
    ML->>C: Prediction results
    C->>D: Enriched data
    D->>G: Dashboard data
    G->>U: Analysis results
```

## Componentes Frontend

```mermaid
graph LR
    subgraph "Web Application"
        REACT[React SPA]
        REDUX[Redux Store]
        ROUTER[React Router]
    end
    
    subgraph "Mobile Application"
        NATIVE[React Native]
        MOBSTORE[MobX Store]
    end
    
    subgraph "Shared Components"
        CHARTS[Chart.js Components]
        FORMS[Form Components]
        AUTH[Auth Components]
    end
    
    REACT --> REDUX
    REACT --> ROUTER
    REACT --> CHARTS
    REACT --> FORMS
    REACT --> AUTH
    
    NATIVE --> MOBSTORE
    NATIVE --> CHARTS
    NATIVE --> FORMS
    NATIVE --> AUTH
```

## Componentes Backend - Core Domain

```mermaid
graph TB
    subgraph "Orders Service"
        OAPI[Orders API]
        OLOGIC[Orders Logic]
        OREPO[Orders Repository]
        ODB[(Orders DB)]
    end
    
    subgraph "Suppliers Service"
        SAPI[Suppliers API]
        SLOGIC[Suppliers Logic]
        SREPO[Suppliers Repository]
        SDB[(Suppliers DB)]
    end
    
    subgraph "Products Service"
        PAPI[Products API]
        PLOGIC[Products Logic]
        PREPO[Products Repository]
        PDB[(Products DB)]
    end
    
    subgraph "Payments Service"
        PAYAPI[Payments API]
        PAYLOGIC[Payments Logic]
        PAYREPO[Payments Repository]
        PAYDB[(Payments DB)]
    end
    
    OAPI --> OLOGIC --> OREPO --> ODB
    SAPI --> SLOGIC --> SREPO --> SDB
    PAPI --> PLOGIC --> PREPO --> PDB
    PAYAPI --> PAYLOGIC --> PAYREPO --> PAYDB
```

## Topologia com Arquitetura Hexagonal

```mermaid
graph TB
    subgraph "Microsserviço Orders - Arquitetura Hexagonal"
        subgraph "Adapters (Ports)"
            OREST[REST Controller]
            OKAFKA[Kafka Producer]
            OPSQL[PostgreSQL Adapter]
        end
        
        subgraph "Application Core"
            OAPP[Orders Application]
            ODOM[Orders Domain]
        end
        
        OREST --> OAPP
        OAPP --> ODOM
        OAPP --> OKAFKA
        OAPP --> OPSQL
    end
    
    subgraph "Microsserviço Open Finance - Arquitetura Hexagonal"
        subgraph "Adapters"
            OFREST[REST Controller]
            OFBANK[Banking API Adapter]
            OFKAFKA[Kafka Producer]
        end
        
        subgraph "Application Core"
            OFAPP[Open Finance App]
            OFDOM[Open Finance Domain]
        end
        
        OFREST --> OFAPP
        OFAPP --> OFDOM
        OFAPP --> OFBANK
        OFAPP --> OFKAFKA
    end
```

## Topologia de Implantação com Alta Disponibilidade

```mermaid
graph TB
    subgraph "Load Balancer Layer"
        LB[Load Balancer<br/>HAProxy/Nginx]
    end
    
    subgraph "Kubernetes Cluster"
        subgraph "Namespace: api-gateway"
            GW1[API Gateway Pod 1]
            GW2[API Gateway Pod 2]
            GW3[API Gateway Pod 3]
        end
        
        subgraph "Namespace: core-services"
            O1[Orders Pod 1]
            O2[Orders Pod 2]
            S1[Suppliers Pod 1]
            S2[Suppliers Pod 2]
            P1[Products Pod 1]
            P2[Products Pod 2]
        end
        
        subgraph "Namespace: data-services"
            H1[Hub Pod 1]
            H2[Hub Pod 2]
            C1[Correlation Pod 1]
            C2[Correlation Pod 2]
        end
        
        subgraph "Namespace: analytics"
            ML1[ML Pod 1]
            ML2[ML Pod 2]
            D1[Dashboard Pod 1]
            D2[Dashboard Pod 2]
        end
    end
    
    subgraph "Database Layer"
        PGMASTER[(PostgreSQL Master)]
        PGSLAVE1[(PostgreSQL Slave 1)]
        PGSLAVE2[(PostgreSQL Slave 2)]
    end
    
    subgraph "Message Broker"
        K1[Kafka Broker 1]
        K2[Kafka Broker 2]
        K3[Kafka Broker 3]
    end
    
    subgraph "Storage Layer"
        M1[MinIO Node 1]
        M2[MinIO Node 2]
        M3[MinIO Node 3]
    end
    
    LB --> GW1
    LB --> GW2
    LB --> GW3
    
    GW1 --> O1
    GW1 --> S1
    GW1 --> P1
    
    O1 --> PGMASTER
    O2 --> PGSLAVE1
    S1 --> PGMASTER
    S2 --> PGSLAVE2
    
    O1 --> K1
    S1 --> K2
    P1 --> K3
```

## Principais Microsserviços e Endpoints

### 1. Orders Service
**Base URL**: `/api/v1/orders`

```yaml
endpoints:
  - GET /api/v1/orders
    description: Listar pedidos com filtros
    parameters:
      - supplier_id: string
      - category: string
      - date_from: date
      - date_to: date
      - status: enum[pending, paid, cancelled]
    
  - POST /api/v1/orders
    description: Criar novo pedido
    body:
      supplier_id: string
      products: array
      total_amount: decimal
      currency: string
      expected_payment_date: date
    
  - GET /api/v1/orders/{id}
    description: Obter detalhes do pedido
    
  - PUT /api/v1/orders/{id}/status
    description: Atualizar status do pedido
    body:
      status: enum
      payment_reference: string
```

### 2. Open Finance Service
**Base URL**: `/api/v1/openfinance`

```yaml
endpoints:
  - GET /api/v1/openfinance/transactions
    description: Obter transações bancárias
    parameters:
      - bank_id: string
      - account_id: string
      - start_date: date
      - end_date: date
      - transaction_type: enum[debit, credit]
    
  - POST /api/v1/openfinance/sync
    description: Sincronizar dados bancários
    body:
      bank_id: string
      force_sync: boolean
    
  - GET /api/v1/openfinance/accounts
    description: Listar contas bancárias
    
  - GET /api/v1/openfinance/loans
    description: Obter informações de empréstimos
```

### 3. Correlation Service
**Base URL**: `/api/v1/correlation`

```yaml
endpoints:
  - POST /api/v1/correlation/match
    description: Correlacionar transação com pedido
    body:
      transaction_id: string
      order_id: string
      confidence_score: float
      manual_validation: boolean
    
  - GET /api/v1/correlation/suggestions
    description: Obter sugestões de correlação
    parameters:
      - limit: integer
      - min_confidence: float
    
  - GET /api/v1/correlation/history
    description: Histórico de correlações
```

### 4. ML Prediction Service
**Base URL**: `/api/v1/predictions`

```yaml
endpoints:
  - POST /api/v1/predictions/forecast
    description: Gerar previsões
    body:
      type: enum[volume, price, exchange, cashflow]
      period: enum[3months, 6months, 12months]
      filters: object
    
  - GET /api/v1/predictions/models
    description: Listar modelos disponíveis
    
  - POST /api/v1/predictions/retrain
    description: Retreinar modelo
    body:
      model_id: string
      data_range: object
```

### 5. Dashboard Service
**Base URL**: `/api/v1/dashboards`

```yaml
endpoints:
  - GET /api/v1/dashboards/financial
    description: Dashboard financeiro
    parameters:
      - period: string
      - filters: object
    
  - GET /api/v1/dashboards/marketing
    description: Dashboard de marketing
    
  - GET /api/v1/dashboards/executive
    description: Dashboard executivo
    
  - POST /api/v1/dashboards/export
    description: Exportar relatório
    body:
      dashboard_type: string
      format: enum[pdf, excel, csv]
      filters: object
```
## Modelos de Dados Simplificados

### 1. Orders Service
```json
{
  "orders": {
    "id": "uuid",
    "supplier_id": "uuid (FK)",
    "order_number": "string",
    "total_amount": "decimal",
    "currency": "string",
    "status": "enum[pending, paid, cancelled]",
    "expected_payment_date": "date",
    "created_at": "timestamp",
    "updated_at": "timestamp"
  },
  "order_items": {
    "id": "uuid",
    "order_id": "uuid (FK)",
    "product_id": "uuid (FK)",
    "quantity": "integer",
    "unit_price": "decimal",
    "total_price": "decimal"
  }
}
```

### 2. Suppliers Service
```json
{
  "suppliers": {
    "id": "uuid",
    "name": "string",
    "country": "string",
    "tax_id": "string",
    "contact_email": "string",
    "contact_phone": "string",
    "address": "text",
    "status": "enum[active, inactive]",
    "created_at": "timestamp"
  }
}
```

### 3. Products Service
```json
{
  "products": {
    "id": "uuid",
    "name": "string",
    "category": "string",
    "subcategory": "string",
    "hs_code": "string",
    "unit_of_measure": "string",
    "status": "enum[active, inactive]",
    "created_at": "timestamp"
  },
  "product_categories": {
    "id": "uuid",
    "name": "string",
    "parent_category_id": "uuid (FK)",
    "description": "text"
  }
}
```

### 4. Payments Service
```json
{
  "payments": {
    "id": "uuid",
    "order_id": "uuid (FK)",
    "transaction_id": "uuid (FK)",
    "amount": "decimal",
    "currency": "string",
    "payment_method": "enum[conta_corrente, emprestimo, cartao_credito]",
    "payment_date": "date",
    "status": "enum[pending, completed, failed]",
    "created_at": "timestamp"
  }
}
```

### 5. Open Finance Service
```json
{
  "transactions": {
    "id": "uuid",
    "bank_id": "string",
    "account_id": "string",
    "transaction_date": "date",
    "amount": "decimal",
    "currency": "string",
    "transaction_type": "enum[debit, credit]",
    "description": "text",
    "reference": "string",
    "balance_after": "decimal",
    "created_at": "timestamp"
  },
  "bank_accounts": {
    "id": "uuid",
    "bank_id": "string",
    "account_number": "string",
    "account_type": "enum[conta_corrente, poupanca]",
    "currency": "string",
    "status": "enum[active, inactive]"
  },
  "loans": {
    "id": "uuid",
    "bank_id": "string",
    "loan_type": "string",
    "principal_amount": "decimal",
    "interest_rate": "decimal",
    "start_date": "date",
    "end_date": "date",
    "monthly_payment": "decimal",
    "remaining_balance": "decimal",
    "status": "enum[active, paid, defaulted]"
  }
}
```

### 6. Correlation Service
```json
{
  "correlations": {
    "id": "uuid",
    "transaction_id": "uuid (FK)",
    "order_id": "uuid (FK)",
    "confidence_score": "float",
    "correlation_method": "enum[automatic, manual]",
    "validated_by": "uuid",
    "validation_date": "timestamp",
    "status": "enum[pending, approved, rejected]",
    "created_at": "timestamp"
  }
}
```

## Identificação de Foreign Keys Entre Microsserviços

### Relacionamentos Cross-Service
```yaml
cross_service_relationships:
  - source_service: "orders"
    target_service: "suppliers"
    relationship: "orders.supplier_id -> suppliers.id"
    
  - source_service: "order_items"
    target_service: "products"
    relationship: "order_items.product_id -> products.id"
    
  - source_service: "payments"
    target_service: "orders"
    relationship: "payments.order_id -> orders.id"
    
  - source_service: "payments"
    target_service: "openfinance"
    relationship: "payments.transaction_id -> transactions.id"
    
  - source_service: "correlations"
    target_service: "orders"
    relationship: "correlations.order_id -> orders.id"
    
  - source_service: "correlations"
    target_service: "openfinance"
    relationship: "correlations.transaction_id -> transactions.id"
```

## Padrão SAGA para Transações Distribuídas

### SAGA-001: Processo de Pagamento de Pedido
```yaml
saga_name: "ProcessOrderPayment"
steps:
  1. ValidateOrder:
      service: "orders"
      action: "validate_order_status"
      compensation: "revert_order_validation"
      
  2. ReservePayment:
      service: "payments"
      action: "create_payment_reservation"
      compensation: "cancel_payment_reservation"
      
  3. ProcessBankTransaction:
      service: "openfinance"
      action: "initiate_bank_transfer"
      compensation: "reverse_bank_transfer"
      
  4. CreateCorrelation:
      service: "correlation"
      action: "create_automatic_correlation"
      compensation: "remove_correlation"
      
  5. UpdateOrderStatus:
      service: "orders"
      action: "mark_order_as_paid"
      compensation: "revert_order_status"
      
  6. NotifyStakeholders:
      service: "notifications"
      action: "send_payment_confirmation"
      compensation: "send_payment_failure_notice"
```

### SAGA-002: Sincronização de Dados Bancários
```yaml
saga_name: "SyncBankingData"
steps:
  1. FetchBankTransactions:
      service: "openfinance"
      action: "fetch_transactions_from_bank"
      compensation: "mark_sync_as_failed"
      
  2. EnrichTransactionData:
      service: "enrichment"
      action: "enrich_transaction_metadata"
      compensation: "remove_enrichment_data"
      
  3. IdentifyCorrelationCandidates:
      service: "correlation"
      action: "find_correlation_candidates"
      compensation: "clear_correlation_candidates"
      
  4. UpdateAnalyticsData:
      service: "analytics"
      action: "refresh_analytics_cache"
      compensation: "revert_analytics_cache"
```
## Cenários de Teste BDD (Gherkin)

### Requisitos Funcionais

#### FUNC-01: Integração Open Finance
```gherkin
Funcionalidade: Integração com APIs Open Finance dos bancos

Cenário: Sincronização bem-sucedida de transações bancárias
  Dado que o sistema possui autorização Open Finance válida para o "Banco Itaú"
  E que existem transações não sincronizadas no período de "01/11/2025" a "06/11/2025"
  Quando o sistema executa a sincronização automática
  Então deve obter todas as transações do período
  E deve armazenar as transações no formato padronizado
  E deve registrar o timestamp da última sincronização
  E deve processar até 10.000 transações por hora

Cenário: Tratamento de erro de conectividade
  Dado que o sistema tenta sincronizar com o "Banco Itaú"
  Quando ocorre um erro de conectividade na API bancária
  Então deve registrar o erro no log
  E deve agendar nova tentativa em 15 minutos
  E deve notificar o administrador após 3 tentativas falhadas
  E deve manter os dados já sincronizados íntegros
```

#### FUNC-02: Correlação Dados Operacionais-Financeiros
```gherkin
Funcionalidade: Correlacionar transações financeiras com pedidos operacionais

Cenário: Correlação automática bem-sucedida
  Dado que existe um pedido "PED-001" no valor de R$ 50.000,00 com data prevista "05/11/2025"
  E que existe uma transação bancária de R$ 50.000,00 em "05/11/2025"
  E que a descrição da transação contém "Fornecedor XYZ"
  Quando o sistema executa o algoritmo de correlação
  Então deve identificar a correlação com confidence score > 0.8
  E deve criar uma sugestão de correlação
  E deve apresentar para validação manual
  E deve manter taxa de correlação automática > 80%

Cenário: Validação manual de correlação
  Dado que existe uma sugestão de correlação com confidence score 0.75
  Quando o analista aprova a correlação manualmente
  Então deve registrar a correlação como "aprovada"
  E deve atualizar o status do pedido para "correlacionado"
  E deve registrar o usuário que fez a validação
  E deve manter histórico da correlação
```

#### FUNC-03: Análise por Categoria de Produtos
```gherkin
Funcionalidade: Agrupar e analisar volume de importação por categoria

Cenário: Relatório de categoria com múltiplas dimensões
  Dado que existem pedidos da categoria "Eletrônicos" de 3 fornecedores diferentes
  E que os pagamentos foram feitos via "Conta Corrente" e "Empréstimo"
  E que os fornecedores são do "Brasil", "China" e "Estados Unidos"
  Quando o usuário solicita relatório por categoria "Eletrônicos"
  Então deve agrupar todos os pedidos da categoria
  E deve mostrar volume total por país de origem
  E deve identificar origem do recurso para cada transação
  E deve calcular percentual por fornecedor
  E deve permitir exportação em PDF e Excel

Cenário: Filtros personalizados no relatório
  Dado que o usuário é "Gerente de Marketing"
  Quando acessa o dashboard de categorias
  Então deve poder filtrar por "categoria", "país", "fornecedor", "período"
  E deve poder filtrar por "preço mínimo" e "preço máximo"
  E deve poder filtrar por "tipo de câmbio"
  E deve atualizar os gráficos em tempo real
```

#### FUNC-04: Análise Preditiva
```gherkin
Funcionalidade: Gerar previsões usando Machine Learning

Cenário: Geração de previsão de volume de vendas
  Dado que existe histórico de 18 meses de dados de pedidos
  E que os modelos de ML foram treinados com precisão > 75%
  Quando o sistema gera previsão de volume para "6 meses"
  Então deve calcular previsão com intervalo de confiança
  E deve identificar tendências sazonais
  E deve fornecer precisão mínima de 75%
  E deve atualizar automaticamente a cada mês

Cenário: Previsão de câmbio e impacto no fluxo de caixa
  Dado que existem dados históricos de câmbio do SISBACEN
  E que existem pedidos futuros programados
  Quando o sistema calcula previsão de câmbio para "3 meses"
  Então deve prever variação do dólar
  E deve calcular impacto no fluxo de caixa
  E deve identificar necessidade de hedge cambial
  E deve gerar alertas para variações > 5%
```

#### FUNC-05: Dashboards Personalizados
```gherkin
Funcionalidade: Fornecer dashboards específicos por perfil de usuário

Cenário: Dashboard do Gerente Financeiro
  Dado que o usuário logado tem perfil "Gerente Financeiro"
  Quando acessa o dashboard principal
  Então deve exibir visão de fluxo de caixa
  E deve mostrar status de empréstimos ativos
  E deve exibir transações pendentes de correlação
  E deve permitir drill-down nos dados
  E deve atualizar dados em tempo real

Cenário: Dashboard do Gerente de Marketing
  Dado que o usuário logado tem perfil "Gerente de Marketing"
  Quando acessa o dashboard principal
  Então deve exibir análise por categoria de produtos
  E deve mostrar tendências de mercado
  E deve exibir ranking de fornecedores por país
  E deve permitir filtros por localização geográfica
  E deve exportar relatórios personalizados
```

#### FUNC-06: Gestão de Empréstimos
```gherkin
Funcionalidade: Controlar empréstimos e impacto no fluxo de caixa

Cenário: Consolidação de empréstimos de múltiplos bancos
  Dado que a empresa possui empréstimos em 3 bancos diferentes
  Quando o sistema sincroniza dados via Open Finance
  Então deve consolidar todos os empréstimos em uma visão única
  E deve calcular saldo devedor total
  E deve projetar impacto no fluxo de caixa dos próximos 12 meses
  E deve identificar vencimentos nos próximos 30 dias

Cenário: Identificação de oportunidade de empréstimo
  Dado que o fluxo de caixa projetado indica déficit em 60 dias
  E que existem pedidos confirmados para pagamento
  Quando o sistema analisa necessidade de capital de giro
  Então deve sugerir empréstimo de curto prazo
  E deve calcular valor necessário
  E deve comparar taxas entre bancos parceiros
  E deve gerar alerta para o Gerente Financeiro
```

### Requisitos Não Funcionais

#### NAO-FUNC-01: Performance
```gherkin
Funcionalidade: Sistema deve atender requisitos de performance

Cenário: Tempo de resposta para consultas simples
  Dado que o sistema está operando em condições normais
  E que existem 50 usuários simultâneos
  Quando um usuário faz uma consulta de pedidos com filtros básicos
  Então a resposta deve ser retornada em menos de 3 segundos
  E o sistema deve manter CPU < 70%
  E deve manter memória < 80%

Cenário: Processamento de relatórios complexos
  Dado que um usuário solicita relatório de análise preditiva
  E que o relatório envolve dados de 24 meses
  Quando o sistema processa o relatório
  Então deve retornar resultado em menos de 10 segundos
  E deve processar até 10.000 transações por hora
  E deve manter responsividade para outros usuários
```

#### NAO-FUNC-02: Segurança
```gherkin
Funcionalidade: Proteção de dados financeiros sensíveis

Cenário: Criptografia de dados em repouso
  Dado que dados financeiros são armazenados no banco
  Quando os dados são persistidos
  Então devem ser criptografados com AES-256
  E as chaves devem ser gerenciadas pelo HSM
  E deve haver rotação automática de chaves a cada 90 dias

Cenário: Autenticação multifator obrigatória
  Dado que um usuário tenta acessar o sistema
  Quando fornece credenciais válidas
  Então deve ser solicitado segundo fator de autenticação
  E deve aceitar SMS, app authenticator ou token físico
  E deve bloquear conta após 3 tentativas falhadas
  E deve registrar todas as tentativas de acesso

Cenário: Auditoria completa de operações
  Dado que um usuário executa qualquer operação no sistema
  Quando a operação é processada
  Então deve registrar timestamp, usuário, IP e ação
  E deve manter logs por no mínimo 7 anos
  E deve permitir consulta de auditoria por administradores
  E deve alertar sobre atividades suspeitas
```

#### NAO-FUNC-03: Disponibilidade
```gherkin
Funcionalidade: Sistema deve ter alta disponibilidade

Cenário: Disponibilidade de 99.5%
  Dado que o sistema está em produção
  Quando medido em um período de 30 dias
  Então deve ter no máximo 3.6 horas de indisponibilidade
  E deve ter monitoramento 24/7 ativo
  E deve enviar alertas automáticos em caso de falha

Cenário: Recuperação de desastres
  Dado que ocorre uma falha crítica no datacenter principal
  Quando o sistema de DR é ativado
  Então deve restaurar operações em até 4 horas
  E deve ter perda máxima de 1 hora de dados (RPO)
  E deve manter integridade dos dados
  E deve notificar usuários sobre a recuperação
```

#### NAO-FUNC-04: Escalabilidade
```gherkin
Funcionalidade: Sistema deve escalar conforme crescimento

Cenário: Auto-scaling de microsserviços
  Dado que a carga do sistema aumenta 200%
  Quando o uso de CPU ultrapassa 70%
  Então deve criar novas instâncias automaticamente
  E deve distribuir carga entre instâncias
  E deve manter tempo de resposta < 3 segundos
  E deve reduzir instâncias quando carga diminuir

Cenário: Adição de novos bancos
  Dado que a empresa contrata um novo banco
  Quando configura integração Open Finance
  Então deve adicionar sem impacto na arquitetura existente
  E deve manter compatibilidade com bancos atuais
  E deve processar dados do novo banco normalmente
```

#### NAO-FUNC-05: Usabilidade
```gherkin
Funcionalidade: Interface intuitiva e responsiva

Cenário: Responsividade em dispositivos móveis
  Dado que um usuário acessa via smartphone
  Quando navega pelos dashboards
  Então a interface deve se adaptar ao tamanho da tela
  E deve manter funcionalidades principais acessíveis
  E deve carregar em menos de 5 segundos
  E deve funcionar offline para consultas básicas

Cenário: Acessibilidade WCAG 2.1
  Dado que um usuário com deficiência visual usa leitor de tela
  Quando navega pelo sistema
  Então todos os elementos devem ter labels apropriados
  E deve suportar navegação por teclado
  E deve ter contraste mínimo de 4.5:1
  E deve permitir zoom até 200% sem perda de funcionalidade

Cenário: Tempo de aprendizado
  Dado que um novo usuário acessa o sistema pela primeira vez
  Quando completa o tutorial interativo
  Então deve conseguir executar tarefas básicas em menos de 2 horas
  E deve ter acesso a help contextual
  E deve ter documentação em português, inglês e espanhol
```

#### NAO-FUNC-06: Integração
```gherkin
Funcionalidade: Capacidade de integração com sistemas externos

Cenário: APIs RESTful documentadas
  Dado que um sistema externo precisa integrar
  Quando acessa a documentação OpenAPI 3.0
  Então deve encontrar todos os endpoints documentados
  E deve ter exemplos de request/response
  E deve ter códigos de erro explicados
  E deve ter rate limiting configurado (1000 req/min)

Cenário: Webhooks para notificações
  Dado que um sistema externo se registra para webhooks
  Quando ocorre um evento relevante (novo pedido, pagamento)
  Então deve enviar notificação HTTP POST
  E deve incluir assinatura digital para validação
  E deve tentar reenvio em caso de falha (3 tentativas)
  E deve manter log de entregas de webhooks
```
## Domain Storytelling

### História Principal: Análise Integrada de Dados Financeiros

**Protagonista**: Analista de Dados da IMPORTAÚ  
**Objetivo**: Correlacionar dados operacionais com transações financeiras para gerar insights estratégicos

**Narrativa**:
O Analista de Dados inicia seu dia verificando as sincronizações automáticas dos bancos via Open Finance. O sistema já coletou durante a madrugada todas as transações dos 3 bancos parceiros (Itaú, Banco do Brasil e Santander). 

Simultaneamente, os microsserviços internos forneceram dados atualizados: o serviço de Pedidos trouxe 47 novos pedidos de importação, o serviço de Fornecedores atualizou informações de 12 fornecedores chineses, e o serviço de Produtos categorizou 23 novos itens eletrônicos.

O Hub IMPORTAÚ recebe todos esses dados via eventos Kafka e inicia o processo de enriquecimento. O serviço de Correlação identifica automaticamente 38 das 45 transações bancárias, correlacionando-as com pedidos existentes com confidence score superior a 0.85.

As 7 transações restantes são apresentadas ao Analista para validação manual. Ele identifica que 5 são pagamentos de pedidos antigos e 2 são empréstimos de capital de giro. Após a validação, o sistema atualiza os modelos de Machine Learning.

O Gerente Financeiro acessa seu dashboard e visualiza que o fluxo de caixa dos próximos 60 dias indica necessidade de R$ 2.3 milhões para cobrir pagamentos programados. O sistema sugere automaticamente um empréstimo de curto prazo com base nas taxas atuais dos bancos parceiros.

Paralelamente, o Gerente de Marketing analisa que a categoria "Eletrônicos" teve crescimento de 23% no último trimestre, principalmente de fornecedores chineses, e o sistema prevê continuidade dessa tendência pelos próximos 6 meses.

## Justificativas Técnicas

### 1. Arquitetura de Microsserviços com DDD
**Justificativa**: Separação clara de responsabilidades por domínio de negócio
**Benefícios**:
- Escalabilidade independente por contexto
- Tecnologias específicas por necessidade (Java para transações, Python para ML)
- Deploy independente reduz riscos
- Equipes especializadas por domínio

**Custo vs Benefício**:
- **Custo**: Complexidade de orquestração, latência de rede, overhead de infraestrutura
- **Benefício**: Flexibilidade, manutenibilidade, escalabilidade, resiliência
- **Decisão**: Benefícios superam custos devido à complexidade do domínio

### 2. Padrão Arquitetura Hexagonal
**Justificativa**: Isolamento da lógica de negócio das dependências externas
**Benefícios**:
- Testabilidade melhorada
- Flexibilidade para trocar adaptadores
- Baixo acoplamento com sistemas externos
- Facilita mocking em testes

**Implementação**:
```yaml
layers:
  - domain: "Regras de negócio puras"
  - application: "Casos de uso e orquestração"
  - adapters: "Interfaces com mundo externo"
```

### 3. Event-Driven Architecture com Apache Kafka
**Justificativa**: Necessidade de processamento assíncrono e desacoplamento temporal
**Benefícios**:
- Processamento em tempo real
- Resiliência a falhas temporárias
- Escalabilidade horizontal
- Auditoria completa de eventos

**Configuração Recomendada**:
```yaml
kafka_config:
  partitions: 12
  replication_factor: 3
  retention_hours: 168  # 7 dias
  compression_type: "snappy"
```

### 4. Data Mesh para Governança Distribuída
**Justificativa**: Volume e variedade de dados requer governança descentralizada
**Benefícios**:
- Ownership de dados por domínio
- Redução de gargalos centralizados
- Qualidade de dados melhorada
- Escalabilidade de equipes

**Princípios Implementados**:
- Domain-oriented decentralized data ownership
- Data as a product
- Self-serve data infrastructure
- Federated computational governance

### 5. Machine Learning com MLOps
**Justificativa**: Necessidade de previsões automatizadas e retreinamento contínuo
**Tecnologias Escolhidas**:
- **Scikit-learn**: Modelos tradicionais (regressão, classificação)
- **TensorFlow**: Deep learning para séries temporais
- **MLflow**: Versionamento e deploy de modelos
- **Apache Airflow**: Orquestração de pipelines ML

**Pipeline ML**:
```yaml
ml_pipeline:
  data_ingestion: "Coleta dados históricos"
  feature_engineering: "Criação de features"
  model_training: "Treinamento com validação cruzada"
  model_validation: "Testes A/B com modelos anteriores"
  model_deployment: "Deploy automatizado"
  monitoring: "Monitoramento de drift"
```

### 6. Padrão SAGA para Transações Distribuídas
**Justificativa**: Necessidade de consistência eventual em operações cross-service
**Implementação**: Choreography-based SAGA
**Benefícios**:
- Não requer coordenador central
- Melhor performance
- Maior resiliência

**Exemplo de Compensação**:
```yaml
compensation_actions:
  - service: "payments"
    action: "reverse_payment"
    timeout: "30s"
  - service: "orders"
    action: "revert_status"
    timeout: "10s"
```

## Decisões Arquiteturais

### DA-001: Escolha de Tecnologias por Microsserviço
```yaml
technology_stack:
  api_gateway: "Kong (open source)"
  core_services: "Spring Boot + Java 17"
  ml_services: "FastAPI + Python 3.11"
  frontend: "React 18 + TypeScript"
  databases: "PostgreSQL 15"
  cache: "Redis 7"
  message_broker: "Apache Kafka 3.5"
  storage: "MinIO (S3 compatible)"
  monitoring: "Prometheus + Grafana"
  logging: "ELK Stack"
  container_orchestration: "Kubernetes"
```

**Justificativa por Escolha**:
- **Kong**: API Gateway open source com plugins extensivos
- **Spring Boot**: Maturidade para serviços transacionais
- **FastAPI**: Performance superior para APIs ML
- **PostgreSQL**: ACID compliance para dados financeiros
- **Kafka**: Throughput superior para eventos

### DA-002: Estratégia de Deployment
```yaml
deployment_strategy:
  pattern: "Blue-Green Deployment"
  rollback_time: "< 5 minutes"
  health_checks: "Kubernetes liveness/readiness probes"
  canary_percentage: "10%"
  monitoring_window: "15 minutes"
```

### DA-003: Estratégia de Segurança
```yaml
security_layers:
  network: "Service Mesh com mTLS (Istio)"
  application: "OAuth 2.0 + JWT"
  data: "Encryption at rest (AES-256)"
  secrets: "Kubernetes Secrets + External Secrets Operator"
  compliance: "LGPD + PCI DSS Level 1"
```

### DA-004: Estratégia de Monitoramento
```yaml
observability:
  metrics: "Prometheus + custom business metrics"
  logging: "Structured logging com correlation IDs"
  tracing: "Jaeger para distributed tracing"
  alerting: "AlertManager + PagerDuty"
  dashboards: "Grafana + business dashboards"
```

### DA-005: Estratégia de Backup e DR
```yaml
backup_strategy:
  databases: "Continuous WAL shipping + daily snapshots"
  object_storage: "Cross-region replication"
  rpo: "1 hour"
  rto: "4 hours"
  testing: "Monthly DR drills"
```

## Ferramentas Open Source Recomendadas

### Infraestrutura
- **Kubernetes**: Orquestração de containers
- **Helm**: Gerenciamento de packages K8s
- **Istio**: Service mesh para segurança e observabilidade
- **Cert-Manager**: Gerenciamento automático de certificados TLS

### Dados e Analytics
- **Apache Kafka**: Message streaming
- **Apache Airflow**: Orquestração de workflows
- **Apache Superset**: Business Intelligence
- **Elasticsearch**: Search e analytics

### Monitoramento e Observabilidade
- **Prometheus**: Coleta de métricas
- **Grafana**: Visualização e dashboards
- **Jaeger**: Distributed tracing
- **Fluentd**: Log aggregation

### Desenvolvimento
- **GitLab CE**: CI/CD e source control
- **SonarQube**: Code quality
- **OWASP ZAP**: Security testing
- **K6**: Load testing

## Próximos Passos

### Fase 1: MVP (3 meses)
- Implementar microsserviços core (Orders, Suppliers, Products)
- Integração básica Open Finance (1 banco)
- Dashboard básico para Gerente Financeiro
- Correlação manual de transações

### Fase 2: Expansão (3 meses)
- Adicionar 2 bancos restantes
- Implementar correlação automática
- Dashboard para Gerente de Marketing
- Análise básica por categorias

### Fase 3: Intelligence (4 meses)
- Implementar modelos de Machine Learning
- Análise preditiva completa
- Otimização de performance
- Monitoramento avançado

### Fase 4: Otimização (2 meses)
- Refinamento de modelos ML
- Implementação completa de DR
- Testes de carga e stress
- Documentação final

---

**Documento gerado por**: Arquiteto de Software Experiente  
**Data**: 2025-11-06  
**Versão**: 1.0  
**Status**: Aprovado para Implementação
