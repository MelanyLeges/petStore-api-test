# language: pt
Funcionalidade: Buscar Pets por Status
  Como um analista de testes
  Quero consultar os pets na API do Swagger Petstore
  Para garantir que a filtragem por status funciona corretamente

  Cenário: Buscar pets com status disponível com sucesso
    Dado acesso a api
    Quando pesquisar pelo status "available"
    Então a lista retornada não deve estar vazia
