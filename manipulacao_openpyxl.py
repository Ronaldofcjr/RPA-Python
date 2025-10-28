#A biblioteca openpyxl permite editar arquivos do Excel diretamente pelo Python, oferecendo muito mais controle sobre a planilha do que apenas inserir dados. No exemplo abaixo, vamos aprender como abrir um arquivo Excel existente, modificar o conteúdo de uma célula e salvar as alterações em um novo arquivo.

from openpyxl import load_workbook

# Carrega o arquivo
wb = load_workbook('saida.xlsx') ## Carrega o arquivo Excel existente

ws = wb.active  # Seleciona a planilha ativa (geralmente a primeira)

ws["A1"] = "Novo Valor" # Altera o valor da célula A1

wb.save("saida_alterada.xlsx") #Salva o arquivo com um novo nome

#Aqui, usamos a função load_workbook() para carregar o arquivo saida.xlsx. Em seguida, acessamos a planilha ativa com wb.active. A célula A1, que pode conter qualquer tipo de informação, é então modificada com um novo valor: "Nome atualizado".

#Por fim, usamos o método save() para gravar as alterações em um novo arquivo chamado saida_atualizada.xlsx. Isso garante que o arquivo original seja preservado.

#Esse processo é muito útil quando queremos automatizar a atualização de planilhas, como por exemplo corrigir títulos, preencher dados ou aplicar alterações frequentes de forma programada.