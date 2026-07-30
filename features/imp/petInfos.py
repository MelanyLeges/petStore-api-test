import json

import requests


class TudoSobrePets:

    def __init__(self,base_url):
        self.base_url = base_url

    def buscarPorStatus(self,status):
        endpoint = f"{self.base_url}/pet/findByStatus"
        payload = {'status': status}

        return requests.get(endpoint, params=payload)

    def validarListaNaoVazia(self,response):
        assert response.status_code == 200, \
            f"Esperava 200, mas obteve {response.status_code}"

        response_json = response.json()

        assert isinstance(response_json, list),"A resposta do servidor não é uma lista"
        assert len(response_json) > 0,"A lista de pets retornada está vazia"