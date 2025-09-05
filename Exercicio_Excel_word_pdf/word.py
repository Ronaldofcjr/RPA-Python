from docx import Document


# Criar um novo documento

doc = Document()


# Adicionar título

doc.add_heading('Resumo de Vendas', level=1)


# Adicionar parágrafo

doc.add_paragraph('Relatório de vendas gerado automaticamente.')


# Adicionar mais informações

doc.add_paragraph('Produtos vendidos: Caneta, Caderno e Borracha.')

doc.add_paragraph('Relatório salvo em Excel para consulta detalhada.')


# Salvar o documento

doc.save("resumo_vendas.docx")

print("Documento gerado com sucesso!")