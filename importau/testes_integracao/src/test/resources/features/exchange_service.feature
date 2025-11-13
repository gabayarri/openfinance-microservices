# language: pt
Funcionalidade: Microsserviço de Câmbio - Integração SISBACEN/PTAX

  Como um sistema de comércio exterior
  Eu quero acessar dados de câmbio atualizados
  Para calcular custos de importação e exportação

  Contexto:
    Dado que o Exchange Service está executando
    E que existem dados de câmbio carregados

  Cenário: Verificar saúde do serviço
    Quando eu faço uma requisição GET para "/status"
    Então o status da resposta deve ser 200
    E a resposta deve conter "status": "healthy"
    E a resposta deve conter "service": "exchange-service"

  Cenário: Obter cotações mais recentes
    Quando eu faço uma requisição GET para "/api/v1/exchange/rates/latest"
    Então o status da resposta deve ser 200
    E a resposta deve ser uma lista
    E cada item deve conter os campos obrigatórios de cotação

  Esquema do Cenário: Obter cotação por moeda específica
    Quando eu faço uma requisição GET para "/api/v1/exchange/rates/latest?moeda=<moeda>"
    Então o status da resposta deve ser 200
    E a resposta deve conter cotações apenas da moeda "<moeda>"

    Exemplos:
      | moeda |
      | USD   |
      | EUR   |
      | GBP   |

  Cenário: Listar moedas disponíveis
    Quando eu faço uma requisição GET para "/api/v1/exchange/currencies"
    Então o status da resposta deve ser 200
    E a resposta deve conter "currencies"
    E a lista de moedas deve incluir "USD", "EUR"

  Cenário: Obter cotações com filtro de período
    Quando eu faço uma requisição GET para "/api/v1/exchange/rates?data_inicio=2024-10-15&data_fim=2024-10-20"
    Então o status da resposta deve ser 200
    E todas as cotações devem estar no período especificado

  Cenário: Criar nova cotação via API
    Dado que eu tenho os dados de uma nova cotação:
      | campo                    | valor      |
      | data_cotacao            | 2024-11-06 |
      | moeda                   | CAD        |
      | taxa_compra             | 3.85       |
      | taxa_venda              | 3.90       |
      | taxa_ptax               | 3.875      |
      | variacao_dia_percentual | 0.25       |
    Quando eu faço uma requisição POST para "/api/v1/exchange/rates"
    Então o status da resposta deve ser 200
    E a cotação deve ser criada com sucesso

  Cenário: Erro ao criar cotação duplicada
    Dado que já existe uma cotação para "USD" na data "2024-10-15"
    Quando eu tento criar outra cotação para "USD" na mesma data
    Então o status da resposta deve ser 400
    E a mensagem deve indicar que a cotação já existe

  Cenário: Paginação de resultados
    Quando eu faço uma requisição GET para "/api/v1/exchange/rates?limit=5&offset=0"
    Então o status da resposta deve ser 200
    E a resposta deve conter no máximo 5 registros

  Cenário: Buscar cotação por moeda e data específica
    Quando eu faço uma requisição GET para "/api/v1/exchange/rates/USD/2024-10-15"
    Então o status da resposta deve ser 200
    E a resposta deve conter a cotação do USD para 15/10/2024

  Cenário: Erro ao buscar cotação inexistente
    Quando eu faço uma requisição GET para "/api/v1/exchange/rates/XYZ/2024-01-01"
    Então o status da resposta deve ser 404
    E a mensagem deve indicar que a cotação não foi encontrada
