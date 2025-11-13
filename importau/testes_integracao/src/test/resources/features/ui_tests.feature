# language: pt
@ui
Funcionalidade: Testes de Interface do Usuário com Selenium
  Como um usuário do sistema Importau
  Eu quero validar a interface do usuário
  Para garantir que todas as funcionalidades estão funcionando corretamente

  @ui
  Cenário: Acessar página inicial do Swagger UI
    Dado que o serviço de exchange está rodando
    Quando eu acesso a página do Swagger UI
    Então eu devo ver a documentação da API
    E devo conseguir capturar screenshot da página

  @ui
  Cenário: Testar endpoint de health através da UI
    Dado que estou na página do Swagger UI
    Quando eu clico no endpoint de health
    E executo a requisição
    Então devo ver uma resposta de sucesso
    E devo capturar screenshot do resultado

  @ui
  Cenário: Validar estrutura da documentação da API
    Dado que estou na página do Swagger UI
    Quando eu verifico os endpoints disponíveis
    Então devo ver pelo menos um endpoint documentado
    E devo capturar screenshot da documentação completa
