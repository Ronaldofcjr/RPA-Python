##https://restcountries.com/
##https://restcountries.com/v3.1/name/{name}

import requests
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

pais = "brazil"

url = f"https://restcountries.com/v3.1/name/{pais}"

resposta = requests.get(url)

dados = resposta.json()
info = dados[0]

print(f"Nome: {info['name']['common']}")
print(f"Capital: {info['capital'][0]}")