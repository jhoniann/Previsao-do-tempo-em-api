import requests
import pprint

api_key = 'd43137c3230d4a60a2b30324252910'
api_link = 'http://api.weatherapi.com/v1/current.json'

parametro = {
    'key': api_key,
    'q': 'Fortaleza',
    'lang': 'pt'
}

respostas = requests.get(api_link,params=parametro)

if respostas.status_code == 200:
    dados_requisicao = respostas.json()
    pprint.pprint(dados_requisicao)