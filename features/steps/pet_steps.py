from behave import given, when, then
import requests

@given(u'que eu defina a URL base da Petstore API')
def step_impl(context):
    context.base_url = 'http://petstore.swagger.com/api/'

@when(u'eu enviar uma requisição GET para pesquisar pelo status {status}')
def step_impl(context, status):
    endpoint = f"{context.base_url}/pet/findByStatus"
    payload = {'status': status}

    context.response = requests.get(endpoint, params=payload)

@then(u'o código de resposta HTTP deve ser 200')
def step_impl(context, status_code):
    assert context.response.status_code == status_code,\
        f"Esperava {status_code}, mas obteve {context.response.status_code}"

@then('a lista retornada não deve estar vazia')
def step_impl(context):
    response_json = context.response.json()

    assert isinstance(response_json, list)
    assert len(response_json) > 0