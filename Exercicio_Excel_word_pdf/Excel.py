#Criar os dados 
import pandas as pd

# Criar os dados
dados = {
      "Produto": ["Caneta", "Caderno", "Borracha"],

    "Quantidade": [100, 50, 80],

    "Preço Unitário": [2.5, 15.0, 1.0]
}

#Criar um DataFrame

df = pd.DataFrame(dados)

# Calcular o valor total por produto
df["Valor Total"] = df["Quantidade"] * df["Preço Unitário"]


df.to_excel("relatorio_vendas.xlsx", index=False)

print("Relatório gerado com sucesso!")