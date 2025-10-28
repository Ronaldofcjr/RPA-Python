#A biblioteca python-docx permite adicionar títulos, parágrafos, listas, tabelas e até imagens em um documento Word de forma simples e organizada. Você pode, por exemplo, criar um relatório com diferentes seções, formatar textos em negrito, itálico ou sublinhado, e até definir o tamanho e o alinhamento das fontes.

#Um dos grandes benefícios dessa biblioteca é que ela elimina a necessidade de abrir o Word manualmente para criar ou editar documentos. Com algumas linhas de código, você pode gerar centenas de documentos personalizados com base em dados diferentes.

from docx import Document

doc = Document()

doc.add_healing('Relatorio Mensal', level=1)
doc.add_paragraph('Este relatorio foi gerado automaticamente com python-docx  ')

doc.save('relatorio.docx')

#Lendo um documento Word

#Além de criar arquivos do Word, a biblioteca python-docx também permite ler o conteúdo de documentos já existentes no formato .docx.

from docx import Document

doc = Document("relatorio.docx") #Abre o documento existente

for p in doc.paragraphs:# Percorre cada parágrafo do arquivo
    print(p.text) #Imprime o texto de cada parágrafo


# Adicionando Tabelas

#Com a biblioteca python-docx, também é possível criar tabelas dentro de documentos do Word de forma programada. 

table = doc.add_table(rows=2, cols=2) # Cria uma tabela com 2 linhas e 2 colunas
table.cell(0, 0).text = 'Produto' 	# Define o conteúdo da primeira célula

table.cell(0, 1).text = 'Quantidade' # Define o conteúdo da segunda célula

table.cell(1, 0).text = 'Caneta' # Define o conteúdo da terceira célula

table.cell(1, 1).text = '100' # Define o conteúdo da quarta célula

doc.save("relatorio_com_tabela.docx") # Salva o documento com a tabela inserida

