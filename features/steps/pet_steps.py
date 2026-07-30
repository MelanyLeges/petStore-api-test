from behave import given, when, then
import requests

from features.imp.petInfos import TudoSobrePets


@given(u'acesso a api')
def step_impl(context):
    context.petInfos = TudoSobrePets(context.base_url)

@when(u'pesquisar pelo status "{status}"')
def step_impl(context, status):
    context.response = context.petInfos.buscarPorStatus(status)

@then(u'a lista retornada não deve estar vazia')
def step_impl(context):
    context.petInfos.validarListaNaoVazia(context.response)

