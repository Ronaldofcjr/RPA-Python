import requests
from bs4 import BeautifulSoup

import sys
import io


base_url = "https://books.toscrap.com/catalogue/page-{}.html"

for pagina in range(1, 10):
    url = base_url.format(pagina)
    print(f'\n Pagina {pagina} - {url}')

    response = requests.get(url)
    soup = BeautifulSoup(response, 'html.parser')


    livros = soup.find_all('h3')

    for livro in livros:
        titulo = livro.find('a')['title']
        print("Titulo:", titulo)