# language: pt
Funcionalidade: Buscar Pets por Status
  Como um analista de testes
  Quero consultar os pets na API do Swagger Petstore
  Para garantir que a filtragem por status funciona corretamente

  Cenário: Buscar pets com status disponível com sucesso
    Dado que eu defina a URL base da Petstore API
    Quando eu enviar uma requisição GET para pesquisar pelo status "available"
    Então o código de resposta HTTP deve ser 200
    E a lista retornada não deve estar vazia
