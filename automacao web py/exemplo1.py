import requests #Requisição web


url = 'https://www.google.com'
resposta = requests.get(url)


print(resposta.text)