import requests
from requests import request

url = f"https://servicodados.ibge.gov.br/api/v1/paises"

response = requests.get(url)

list_response = response.json()

dicio = {}

for i, valor in enumerate(list_response):
    dicio[i] = valor

for chave, valor in dicio.items():
    print("\n")
    print(chave, valor)
    print("\n")

