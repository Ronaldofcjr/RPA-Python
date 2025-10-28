##Manipulação de Arquivos Excel com pandas e openpyxl
import pandas as pd

# Em seguida, usamos a função read_excel() para carregar o conteúdo do arquivo Excel. Veja o exemplo:

df = pd.read_excel('dados.xlsx')

#Neste caso, o arquivo chamado dados.xlsx será lido e armazenado em uma variável chamada df, que é um DataFrame, ou seja, uma estrutura de dados que representa uma tabela com linhas e colunas, como no Excel.

print(df.head())

#O método head() mostra, por padrão, as cinco primeiras linhas do arquivo. Isso é muito útil para conferir rapidamente se os dados foram carregados corretamente e como eles estão organizados.

#Depois de manipular ou criar dados em Python usando a biblioteca pandas, é possível salvar essas informações em um arquivo Excel de forma bem simples. Para isso, usamos o método to_excel().

df.to_excel('dados_modificados.xlsx', index=False)

#Neste comando, os dados contidos no DataFrame df serão salvos em um novo arquivo chamado dados_modificados.xlsx. O argumento index=False é muito importante, pois ele evita que o índice (números automáticos gerados para cada linha) seja incluído como uma coluna extra no arquivo Excel.


